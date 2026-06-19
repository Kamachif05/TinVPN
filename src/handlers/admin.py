import logging

from aiogram import Bot, F, Router, types
from aiogram.filters import Command
from aiogram.fsm.context import FSMContext
from aiogram.fsm.state import State, StatesGroup

from src.config import Settings
from src.db.queries import (
    ban_user,
    get_all_telegram_ids,
    get_total_keys,
    get_total_users,
    get_users_paginated,
    revoke_all_user_keys,
    unban_user,
)
from src.keyboards.inline import admin_users_pagination, back_to_main, broadcast_confirm, main_menu
from src.services.threexui import ThreeXUIClient
from src.services.wgeasy import WGEasyClient

router = Router()
logger = logging.getLogger(__name__)


class BroadcastState(StatesGroup):
    text = State()
    preview = State()


def is_admin(user_id: int, settings: Settings) -> bool:
    return user_id in settings.admin_ids


@router.message(Command("stats"))
async def cmd_stats(message: types.Message, settings: Settings) -> None:
    if not is_admin(message.from_user.id, settings):
        return
    total_users = await get_total_users(settings.DB_PATH)
    total_keys = await get_total_keys(settings.DB_PATH)
    wg_keys = await get_total_keys(settings.DB_PATH, "wireguard")
    vless_keys = await get_total_keys(settings.DB_PATH, "vless")
    text = (
        f"📊 Статистика\n\n"
        f"Всего юзеров: {total_users}\n"
        f"Активных ключей: {total_keys}\n"
        f"  WireGuard: {wg_keys}\n"
        f"  VLESS: {vless_keys}"
    )
    await message.answer(text, reply_markup=back_to_main())


@router.message(Command("users"))
async def cmd_users(message: types.Message, settings: Settings) -> None:
    if not is_admin(message.from_user.id, settings):
        return
    await _show_users(message, settings, 0)


async def _show_users(event: types.Message | types.CallbackQuery, settings: Settings, offset: int) -> None:
    users = await get_users_paginated(settings.DB_PATH, 20, offset)
    if not users:
        text = "Юзеров пока нет."
    else:
        lines = [f"Юзеры (offset {offset}):\n"]
        for u in users:
            ban = " [BANNED]" if u["is_banned"] else ""
            lines.append(f"{u['telegram_id']}{ban} — @{u['username']} — {u['first_name']}")
        text = "\n".join(lines)
    kb = admin_users_pagination(offset) if users else back_to_main()
    if isinstance(event, types.CallbackQuery):
        await event.message.edit_text(text, reply_markup=kb)
        await event.answer()
    else:
        await event.answer(text, reply_markup=kb)


@router.callback_query(lambda c: c.data.startswith("admin:users:"))
async def users_pagination(callback: types.CallbackQuery, settings: Settings) -> None:
    offset = int(callback.data.split(":")[2])
    await _show_users(callback, settings, offset)


@router.message(Command("ban"))
async def cmd_ban(message: types.Message, settings: Settings, wg: WGEasyClient, three: ThreeXUIClient) -> None:
    if not is_admin(message.from_user.id, settings):
        return
    args = message.text.split(maxsplit=1)
    if len(args) < 2 or not args[1].strip().isdigit():
        await message.answer("Использование: /ban <tg_id>")
        return
    tg_id = int(args[1].strip())
    keys = await revoke_all_user_keys(settings.DB_PATH, tg_id)
    revoked = 0
    for k in keys:
        try:
            if k["protocol"] == "wireguard":
                if await wg.delete_client(k["client_id"]):
                    revoked += 1
            else:
                if await three.remove_client_from_inbound(k["inbound_id"], k["client_id"]):
                    revoked += 1
        except Exception as e:
            logger.error("ban revoke failed for key %s: %s", k["id"], e)
    await ban_user(settings.DB_PATH, tg_id)
    await message.answer(
        f"Пользователь {tg_id} забанен. Отозвано ключей: {revoked}/{len(keys)}.",
        reply_markup=back_to_main(),
    )


@router.message(Command("unban"))
async def cmd_unban(message: types.Message, settings: Settings) -> None:
    if not is_admin(message.from_user.id, settings):
        return
    args = message.text.split(maxsplit=1)
    if len(args) < 2 or not args[1].strip().isdigit():
        await message.answer("Использование: /unban <tg_id>")
        return
    tg_id = int(args[1].strip())
    await unban_user(settings.DB_PATH, tg_id)
    await message.answer(f"Пользователь {tg_id} разбанен.", reply_markup=back_to_main())


@router.message(Command("broadcast"))
async def cmd_broadcast(message: types.Message, state: FSMState) -> None:
    await state.set_state(BroadcastState.text)
    await message.answer("Введи текст рассылки (или /cancel для отмены):")


@router.message(Command("cancel"))
async def cancel_broadcast(message: types.Message, state: FSMState) -> None:
    await state.clear()
    await message.answer("Отменено.", reply_markup=main_menu())


@router.message(BroadcastState.text)
async def broadcast_text(message: types.Message, state: FSMContext) -> None:
    if not message.text:
        await message.answer("Нужен текст. Попробуй ещё раз.")
        return
    await state.update_data(text=message.text)
    await state.set_state(BroadcastState.preview)
    await message.answer(
        f"Превью:\n\n{message.text}",
        reply_markup=broadcast_confirm(),
    )


@router.callback_query(lambda c: c.data == "broadcast:send", BroadcastState.preview)
async def broadcast_send(callback: types.CallbackQuery, state: FSMContext, bot: Bot, settings: Settings) -> None:
    data = await state.get_data()
    text = data.get("text", "")
    await state.clear()
    await callback.answer("Начинаю рассылку…")

    ids = await get_all_telegram_ids(settings.DB_PATH)
    sent = 0
    progress = await callback.message.answer("Рассылка: 0/…")
    for idx, tg_id in enumerate(ids, start=1):
        try:
            await bot.send_message(tg_id, text)
            sent += 1
        except Exception as e:
            logger.error("broadcast to %s failed: %s", tg_id, e)
        if idx % 10 == 0 or idx == len(ids):
            await progress.edit_text(f"Рассылка: {idx}/{len(ids)}")
    await progress.edit_text(f"Готово. Отправлено: {sent}/{len(ids)}.")
