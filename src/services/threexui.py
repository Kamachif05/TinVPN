import asyncio
import json
import logging
import uuid
from typing import Optional

import httpx

logger = logging.getLogger(__name__)


class ThreeXUIClient:
    def __init__(self, base_url: str, username: str, password: str, web_path: str):
        self._base = base_url.rstrip("/")
        self._username = username
        self._password = password
        self._path = web_path.strip("/")
        self._client = httpx.AsyncClient(timeout=15.0, verify=True)
        self._lock = asyncio.Lock()

    @property
    def _api_base(self) -> str:
        return f"{self._base}/{self._path}/panel/api"

    async def _login(self) -> None:
        url = f"{self._base}/{self._path}/login"
        data = {"username": self._username, "password": self._password}
        resp = await self._client.post(url, data=data)
        resp.raise_for_status()
        body = resp.json()
        if not body.get("success"):
            raise RuntimeError(f"3x-ui login failed: {body}")
        logger.info("3x-ui session established")

    async def _request(self, method: str, path: str, **kwargs) -> httpx.Response:
        async with self._lock:
            url = f"{self._api_base}/{path}"
            resp = await self._client.request(method, url, **kwargs)
            if resp.status_code == 401:
                logger.warning("3x-ui 401, re-logging in")
                await self._login()
                resp = await self._client.request(method, url, **kwargs)
            if resp.status_code >= 500:
                resp.raise_for_status()
            return resp

    async def list_inbounds(self) -> list[dict]:
        resp = await self._request("GET", "inbounds/list")
        body = resp.json()
        if not body.get("success"):
            raise RuntimeError(f"list_inbounds failed: {body}")
        return body.get("obj", [])

    async def get_inbound(self, inbound_id: int) -> dict:
        resp = await self._request("GET", f"inbounds/get/{inbound_id}")
        body = resp.json()
        if not body.get("success"):
            raise RuntimeError(f"get_inbound failed: {body}")
        return body.get("obj", {})

    async def add_client_to_inbound(self, inbound_id: int, email: str) -> dict:
        client_uuid = str(uuid.uuid4())
        sub_id = uuid.uuid4().hex[:12]
        client = {
            "id": client_uuid,
            "flow": "xtls-rprx-vision",
            "email": email,
            "limitIp": 0,
            "totalGB": 0,
            "expiryTime": 0,
            "enable": True,
            "tgId": "",
            "subId": sub_id,
            "reset": 0,
        }
        settings = {"clients": [client]}
        payload = {
            "id": inbound_id,
            "settings": json.dumps(settings),
        }
        resp = await self._request("POST", "inbounds/addClient", json=payload)
        body = resp.json()
        if not body.get("success"):
            raise RuntimeError(f"add_client failed: {body}")
        logger.info("3x-ui client created: %s / %s", email, client_uuid)
        inbound = await self.get_inbound(inbound_id)
        link = await self.build_vless_link(inbound, client_uuid, email)
        return {
            "uuid": client_uuid,
            "email": email,
            "subId": sub_id,
            "link": link,
        }

    async def remove_client_from_inbound(self, inbound_id: int, client_uuid: str) -> bool:
        resp = await self._request("POST", f"inbounds/{inbound_id}/delClient/{client_uuid}")
        body = resp.json()
        if not body.get("success"):
            logger.error("remove_client failed: %s", body)
            return False
        logger.info("3x-ui client removed: %s", client_uuid)
        return True

    async def build_vless_link(self, inbound: dict, client_uuid: str, email: str) -> str:
        settings_raw = inbound.get("settings", "{}")
        ss_raw = inbound.get("streamSettings", "{}")
        if isinstance(settings_raw, str):
            settings = json.loads(settings_raw)
        else:
            settings = settings_raw
        if isinstance(ss_raw, str):
            ss = json.loads(ss_raw)
        else:
            ss = ss_raw

        port = inbound.get("port", 443)
        reality = ss.get("realitySettings", {}).get("settings", {})
        pbk = reality.get("publicKey", "")
        short_ids = reality.get("shortIds", [""])
        sid = short_ids[0] if short_ids else ""
        sni_list = reality.get("serverNames", [""])
        sni = sni_list[0] if sni_list else ""
        host = inbound.get("listen", "") or inbound.get("host", "")
        if not host:
            from src.config import Settings
            host = Settings().VLESS_HOST

        params = {
            "type": "tcp",
            "security": "reality",
            "pbk": pbk,
            "fp": "chrome",
            "sni": sni,
            "sid": sid,
            "spx": "/",
            "flow": "xtls-rprx-vision",
        }
        qs = "&".join(f"{k}={v}" for k, v in params.items())
        return f"vless://{client_uuid}@{host}:{port}?{qs}#TinVPN-{email}"

    async def close(self) -> None:
        await self._client.aclose()
