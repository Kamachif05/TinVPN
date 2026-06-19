import asyncio
import logging

import httpx

logger = logging.getLogger(__name__)


class WGEasyClient:
    def __init__(self, base_url: str, password: str):
        self._base = base_url.rstrip("/")
        self._password = password
        self._client = httpx.AsyncClient(base_url=self._base, timeout=10.0, cookies=httpx.Cookies())
        self._lock = asyncio.Lock()

    async def _login(self) -> None:
        resp = await self._client.post("/api/session", json={"password": self._password})
        resp.raise_for_status()
        # Cookies are automatically stored in httpx.Cookies()
        logger.info("wg-easy session established")

    async def _request(self, method: str, path: str, **kwargs) -> httpx.Response:
        async with self._lock:
            resp = await self._client.request(method, path, **kwargs)
            if resp.status_code == 401:
                logger.warning("wg-easy 401, re-logging in")
                await self._login()
                resp = await self._client.request(method, path, **kwargs)
            if resp.status_code >= 500:
                resp.raise_for_status()
            return resp

    async def list_clients(self) -> list[dict]:
        resp = await self._request("GET", "/api/wireguard/client")
        resp.raise_for_status()
        return resp.json()

    async def create_client(self, name: str) -> dict:
        resp = await self._request("POST", "/api/wireguard/client", json={"name": name})
        resp.raise_for_status()
        body = resp.json()
        logger.info("wg-easy client created: %s", name)
        return body

    async def get_client_config(self, client_id: str) -> str:
        resp = await self._request("GET", f"/api/wireguard/client/{client_id}/configuration")
        resp.raise_for_status()
        return resp.text

    async def delete_client(self, client_id: str) -> bool:
        resp = await self._request("DELETE", f"/api/wireguard/client/{client_id}")
        if resp.status_code == 204 or resp.status_code == 200:
            logger.info("wg-easy client removed: %s", client_id)
            return True
        logger.error("wg-easy remove failed: %s %s", resp.status_code, resp.text)
        return False

    async def close(self) -> None:
        await self._client.aclose()
