from typing import Any, Awaitable, Callable, Dict

from aiogram import BaseMiddleware
from aiogram.types import TelegramObject, User

from src.db.queries import is_user_banned, register_user


class UserMiddleware(BaseMiddleware):
    def __init__(self, db_path: str):
        super().__init__()
        self.db_path = db_path

    async def __call__(
        self,
        handler: Callable[[TelegramObject, Dict[str, Any]], Awaitable[Any]],
        event: TelegramObject,
        data: Dict[str, Any],
    ) -> Any:
        user: User | None = data.get("event_from_user")
        if user is None:
            return await handler(event, data)

        await register_user(
            self.db_path,
            user.id,
            user.username,
            user.first_name,
        )

        if await is_user_banned(self.db_path, user.id):
            from aiogram.types import Message, CallbackQuery
            if isinstance(event, Message):
                await event.answer("Ты забанен.")
            elif isinstance(event, CallbackQuery):
                await event.answer("Ты забанен.", show_alert=True)
            return None

        return await handler(event, data)
