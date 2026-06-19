import logging

from aiogram import Router, types
from aiogram.types import BufferedInputFile

from src.config import Settings
from src.db.queries import get_active_keys, get_key_by_id, revoke_key
from src.keyboards.inline import back_to_main, confirm_revoke, key_actions, main_menu
from src.services.threexui import ThreeXUIClient
from src.services.wgeasy import WGEasyClient
from src.utils.messages import format_vless_message, format_wg_message
from src.utils.qr import generate_qr

router = Router()
logger = logging.getLogger(__name__)


@router.callback_query(lambda c: c.data == "menu:my_keys")
async def my_keys_list(callback: types.CallbackQuery, settings: Settings) -> None:
    keys = await get_active_keys(settings.DB_PATH, callback.from_user.id)
    if not keys:
        await callback.message.edit_text(
            "У тебя пока нет активных ключей.", reply_markup=main_menu()
        )
        await callback.answer()
        return

    lines = ["📋 Твои ключи:\n"]
    for k in keys:
        proto_icon = "⚡" if k["protocol"] == "wireguard" else "🛡"
        lines.append(f"{proto_icon} {k['client_name']}")
    text = "\n".join(lines)

    kb = types.InlineKeyboardMarkup(
        inline_keyboard=[
            [
                types.InlineKeyboardButton(
                    text=f"{('⚡' if k['protocol'] == 'wireguard' else '🛡')} {k['client_name']}",
                    callback_data=f"key:show:{k['id']}",
                )
            ]
            for k in keys
        ] + [[types.InlineKeyboardButton(text="« В меню", callback_data="menu:back")]]
    )

    await callback.message.edit_text(text, reply_markup=kb)
    await callback.answer()


@router.callback_query(lambda c: c.data.startswith("key:show:"))
async def show_key(callback: types.CallbackQuery, settings: Settings, wg: WGEasyClient, three: ThreeXUIClient) -> None:
    key_id = int(callback.data.split(":")[2])
    key = await get_key_by_id(settings.DB_PATH, key_id)
    if not key or key["telegram_id"] != callback.from_user.id or not key["is_active"]:
        await callback.answer("Ключ не найден.", show_alert=True)
        return

    if key["protocol"] == "wireguard":
        config_text = key["config"]
        if not config_text:
            try:
                config_text = await wg.get_client_config(key["client_id"])
            except Exception as e:
                logger.error("wg config fetch failed: %s", e)
                await callback.message.edit_text(
                    "Не удалось получить конфиг. Попробуй позже.", reply_markup=back_to_main()
                )
                await callback.answer()
                return
        qr = generate_qr(config_text)
        text, photo, doc = format_wg_message(config_text, qr)
        await callback.message.answer_document(doc)
        await callback.message.answer_photo(photo)
        await callback.message.answer(text, reply_markup=key_actions(key_id, key["protocol"]))
    else:
        link = key["config"]
        if not link:
            try:
                inbound = await three.get_inbound(key["inbound_id"])
                link = await three.build_vless_link(inbound, key["client_id"], key["client_name"])
            except Exception as e:
                logger.error("vless link rebuild failed: %s", e)
                await callback.message.edit_text(
                    "Не удалось получить ссылку. Попробуй позже.", reply_markup=back_to_main()
                )
                await callback.answer()
                return
        qr = generate_qr(link)
        text, photo = format_vless_message(link, qr)
        await callback.message.answer(text, disable_web_page_preview=True, reply_markup=key_actions(key_id, key["protocol"]))
        await callback.message.answer_photo(photo)

    await callback.answer()


@router.callback_query(lambda c: c.data.startswith("key:revoke:"))
async def revoke_prompt(callback: types.CallbackQuery) -> None:
    key_id = int(callback.data.split(":")[2])
    await callback.message.edit_text(
        "Точно отозвать ключ? Подключение прервётся.",
        reply_markup=confirm_revoke(key_id),
    )
    await callback.answer()


@router.callback_query(lambda c: c.data.startswith("revoke:confirm:"))
async def revoke_confirmed(callback: types.CallbackQuery, settings: Settings, wg: WGEasyClient, three: ThreeXUIClient) -> None:
    key_id = int(callback.data.split(":")[2])
    key = await get_key_by_id(settings.DB_PATH, key_id)
    if not key or key["telegram_id"] != callback.from_user.id:
        await callback.answer("Ключ не найден.", show_alert=True)
        return

    ok = False
    try:
        if key["protocol"] == "wireguard":
            ok = await wg.delete_client(key["client_id"])
        else:
            ok = await three.remove_client_from_inbound(key["inbound_id"], key["client_id"])
    except Exception as e:
        logger.error("revoke failed for key %s: %s", key_id, e)

    if ok:
        await revoke_key(settings.DB_PATH, key_id)
        await callback.message.edit_text("Ключ отозван.", reply_markup=back_to_main())
    else:
        await callback.message.edit_text(
            "Не получилось отозвать. Попробуй позже.", reply_markup=back_to_main()
        )
    await callback.answer()
