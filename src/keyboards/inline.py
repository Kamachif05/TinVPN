from aiogram.types import InlineKeyboardButton, InlineKeyboardMarkup


def main_menu() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="🔑 Получить ключ", callback_data="menu:get_key"),
            ],
            [
                InlineKeyboardButton(text="📋 Мои ключи", callback_data="menu:my_keys"),
            ],
            [
                InlineKeyboardButton(text="ℹ️ Как подключиться", callback_data="menu:help"),
                InlineKeyboardButton(text="💬 Поддержка", callback_data="menu:support"),
            ],
        ]
    )


def protocol_choice() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="⚡ WireGuard", callback_data="proto:wireguard"),
                InlineKeyboardButton(text="🛡 VLESS Reality", callback_data="proto:vless"),
            ],
            [
                InlineKeyboardButton(text="« Назад", callback_data="menu:back"),
            ],
        ]
    )


def key_actions(key_id: int, protocol: str) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="👁 Показать снова", callback_data=f"key:show:{key_id}"),
            ],
            [
                InlineKeyboardButton(text="🗑 Отозвать", callback_data=f"key:revoke:{key_id}"),
            ],
            [
                InlineKeyboardButton(text="« Назад", callback_data="menu:my_keys"),
            ],
        ]
    )


def confirm_revoke(key_id: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="Да, отозвать", callback_data=f"revoke:confirm:{key_id}"),
                InlineKeyboardButton(text="Отмена", callback_data=f"key:show:{key_id}"),
            ],
        ]
    )


def back_to_main() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="« В меню", callback_data="menu:back"),
            ],
        ]
    )


def admin_users_pagination(offset: int) -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="« Назад", callback_data=f"admin:users:{max(offset - 20, 0)}"),
                InlineKeyboardButton(text="Вперед »", callback_data=f"admin:users:{offset + 20}"),
            ],
            [
                InlineKeyboardButton(text="« В меню", callback_data="menu:back"),
            ],
        ]
    )


def broadcast_confirm() -> InlineKeyboardMarkup:
    return InlineKeyboardMarkup(
        inline_keyboard=[
            [
                InlineKeyboardButton(text="✅ Разослать", callback_data="broadcast:send"),
                InlineKeyboardButton(text="Отмена", callback_data="menu:back"),
            ],
        ]
    )
