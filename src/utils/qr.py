import io
import logging
from typing import Optional

from aiogram.types import BufferedInputFile

from src.utils.messages import format_vless_message, format_wg_message

logger = logging.getLogger(__name__)


def generate_qr(text: str) -> io.BytesIO:
    import qrcode
    qr = qrcode.QRCode(
        version=1,
        error_correction=qrcode.constants.ERROR_CORRECT_M,
        box_size=10,
        border=2,
    )
    qr.add_data(text)
    qr.make(fit=True)
    img = qr.make_image(fill_color="black", back_color="white")
    buf = io.BytesIO()
    img.save(buf, format="PNG")
    buf.seek(0)
    return buf


def format_wg_message(config_text: str, qr_bytes: io.BytesIO) -> tuple[str, BufferedInputFile, BufferedInputFile]:
    client_name = "wg"
    lines = config_text.splitlines()
    for line in lines:
        if line.strip().startswith("#"):
            client_name = line.strip().lstrip("#").strip() or client_name
            break
    safe_name = "".join(c for c in client_name if c.isalnum() or c in "-_").lower() or "client"
    doc = BufferedInputFile(config_text.encode("utf-8"), filename=f"tinvpn-wg-{safe_name}.conf")
    photo = BufferedInputFile(qr_bytes.getvalue(), filename="qr.png")
    text = (
        "⚡ <b>WireGuard-ключ готов</b>\n\n"
        "📱 <b>Импорт в приложении:</b>\n"
        "1. Открой WireGuard\n"
        '2. «+» → «Сканировать QR-код» или «Импорт из файла»\n\n'
        "💡 <b>Скачать клиент:</b>\n"
        '- iOS: <a href="https://apps.apple.com/app/wireguard/id1441195209">WireGuard</a>\n'
        '- Android: <a href="https://play.google.com/store/apps/details?id=com.wireguard.android">WireGuard</a>\n'
        '- Windows / Linux / macOS: <a href="https://www.wireguard.com/install/">wireguard.com/install</a>'
    )
    return text, photo, doc


def format_vless_message(vless_link: str, qr_bytes: io.BytesIO) -> tuple[str, BufferedInputFile]:
    photo = BufferedInputFile(qr_bytes.getvalue(), filename="qr.png")
    text = (
        "🛡 <b>VLESS Reality ключ готов</b>\n\n"
        "📱 <b>Открыть в приложении</b> (одним тапом):\n"
        f'👉 <a href="{vless_link}">Импортировать в клиент</a>\n\n'
        "📋 <b>Или скопируй вручную:</b>\n"
        f"<code>{vless_link}</code>\n\n"
        "💡 <b>Рекомендуемые клиенты:</b>\n"
        '- iOS: <a href="https://apps.apple.com/app/happ-proxy-utility/id6504287215">Happ</a> '
        '· <a href="https://apps.apple.com/app/streisand/id6450534064">Streisand</a>\n'
        '- Android: <a href="https://play.google.com/store/search?q=happ%20proxy">Happ</a> '
        '· <a href="https://play.google.com/store/apps/details?id=com.v2ray.ang">v2rayNG</a>\n'
        '- Windows / macOS / Linux: <a href="https://hiddify.com/">Hiddify</a>'
    )
    return text, photo
