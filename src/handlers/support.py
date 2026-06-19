from aiogram import Router, types
from aiogram.filters import Command

from src.config import Settings
from src.keyboards.inline import back_to_main

router = Router()


@router.message(Command("help"))
async def cmd_help(message: types.Message) -> None:
    text = (
        "ℹ️ Доступные команды:\n\n"
        "/start — главное меню\n"
        "/help — это сообщение\n"
        "/support — связь с поддержкой\n\n"
        "Для получения ключа нажми «🔑 Получить ключ» в меню."
    )
    await message.answer(text, reply_markup=back_to_main())


@router.message(Command("support"))
async def cmd_support(message: types.Message, settings: Settings) -> None:
    support = settings.SUPPORT_USERNAME
    if support:
        text = f"💬 Напиши поддержке: @{support}"
    else:
        text = "💬 Поддержка пока недоступна."
    await message.answer(text, reply_markup=back_to_main())


@router.callback_query(lambda c: c.data == "menu:support")
async def support_callback(callback: types.CallbackQuery, settings: Settings) -> None:
    support = settings.SUPPORT_USERNAME
    if support:
        text = f"💬 Напиши поддержке: @{support}"
    else:
        text = "💬 Поддержка пока недоступна."
    await callback.message.edit_text(text, reply_markup=back_to_main())
    await callback.answer()
