import logging

from aiogram import F, Router, types
from aiogram.types import BufferedInputFile

from src.config import Settings
from src.db.queries import add_key, count_user_keys
from src.keyboards.inline import back_to_main, protocol_choice
from src.services.threexui import ThreeXUIClient
from src.services.wgeasy import WGEasyClient
from src.utils.messages import format_vless_message, format_wg_message
from src.utils.qr import generate_qr

router = Router()
logger = logging.getLogger(__name__)


@router.callback_query(lambda c: c.data == "menu:get_key")
async def choose_protocol(callback: types.CallbackQuery) -> None:
    await callback.message.edit_text("Выбери протокол:", reply_markup=protocol_choice())
    await callback.answer()


@router.callback_query(lambda c: c.data == "proto:wireguard")
async def create_wg_key(callback: types.CallbackQuery, settings: Settings, wg: WGEasyClient) -> None:
    telegram_id = callback.from_user.id
    db_path = settings.DB_PATH
    count = await count_user_keys(db_path, telegram_id, "wireguard")
    name = f"tg{telegram_id}-{count + 1}"

    await callback.message.edit_text("Генерирую ключ…")

    try:
        client = await wg.create_client(name)
        client_id = client.get("id")
        config_text = await wg.get_client_config(client_id)
    except Exception as e:
        logger.error("wg create failed for %s: %s", telegram_id, e)
        await callback.message.edit_text(
            "Не получилось. Попробуй через минуту.", reply_markup=back_to_main()
        )
        return

    qr = generate_qr(config_text)
    text, photo, doc = format_wg_message(config_text, qr)

    await add_key(
        db_path,
        telegram_id,
        "wireguard",
        name,
        client_id,
        None,
        config_text,
    )

    await callback.message.answer_document(doc)
    await callback.message.answer_photo(photo)
    await callback.message.answer(text, reply_markup=back_to_main())
    await callback.answer()


@router.callback_query(lambda c: c.data == "proto:vless")
async def create_vless_key(callback: types.CallbackQuery, settings: Settings, three: ThreeXUIClient) -> None:
    telegram_id = callback.from_user.id
    db_path = settings.DB_PATH
    inbound_id = settings.VLESS_INBOUND_ID
    count = await count_user_keys(db_path, telegram_id, "vless")
    email = f"tg{telegram_id}-{count + 1}"

    await callback.message.edit_text("Генерирую ключ…")

    try:
        result = await three.add_client_to_inbound(inbound_id, email)
    except Exception as e:
        logger.error("vless create failed for %s: %s", telegram_id, e)
        await callback.message.edit_text(
            "Не получилось. Попробуй через минуту.", reply_markup=back_to_main()
        )
        return

    link = result["link"]
    qr = generate_qr(link)
    text, photo = format_vless_message(link, qr)

    await add_key(
        db_path,
        telegram_id,
        "vless",
        email,
        result["uuid"],
        inbound_id,
        link,
    )

    await callback.message.answer(text, disable_web_page_preview=True, reply_markup=back_to_main())
    await callback.message.answer_photo(photo)
    await callback.answer()
