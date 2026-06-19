from aiogram import Router, types
from aiogram.filters import CommandStart

from src.keyboards.inline import main_menu

router = Router()

START_TEXT = (
    "Привет. Это TinVPN.\n\n"
    "Выбери, что нужно:"
)


@router.message(CommandStart())
async def cmd_start(message: types.Message) -> None:
    await message.answer(START_TEXT, reply_markup=main_menu())


@router.callback_query(lambda c: c.data == "menu:back")
async def back_to_menu(callback: types.CallbackQuery) -> None:
    await callback.message.edit_text(START_TEXT, reply_markup=main_menu())
    await callback.answer()


@router.callback_query(lambda c: c.data == "menu:help")
async def show_help(callback: types.CallbackQuery) -> None:
    text = (
        "ℹ️ <b>Как подключиться</b>\n\n"
        "<b>WireGuard</b>:\n"
        "1. Установи приложение WireGuard\n"
        "2. Нажми «+» → «Сканировать QR-код» или «Импорт из файла»\n\n"
        "<b>VLESS Reality</b>:\n"
        "1. Установи Happ / Streisand / v2rayNG / Hiddify\n"
        "2. Нажми на ссылку vless:// в боте — ОС предложит открыть в клиенте\n"
        "3. Или отсканируй QR-код"
    )
    from src.keyboards.inline import back_to_main
    await callback.message.edit_text(text, reply_markup=back_to_main())
    await callback.answer()
