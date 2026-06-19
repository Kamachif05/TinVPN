import asyncio
import logging
import os
import sys

from aiogram import Bot, Dispatcher
from aiogram.enums import ParseMode

from src.config import Settings
from src.db.migrations import init_db
from src.handlers import admin, keys, my_keys, start, support
from src.middlewares.user import UserMiddleware
from src.services.threexui import ThreeXUIClient
from src.services.wgeasy import WGEasyClient
from src.services.scheduler import expiry_checker
from src.utils.logger import setup_logging

settings = Settings()


class Queries:
    """Simple DB queries helper"""
    def __init__(self, db_path: str):
        self.db_path = db_path
    
    async def get_expired_subscriptions(self):
        import aiosqlite
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute(
                "SELECT telegram_id FROM subscriptions WHERE expires_at < ?",
                (int(__import__('time').time()),)
            ) as cursor:
                return [dict(row) for row in await cursor.fetchall()]
    
    async def get_active_keys(self, telegram_id: int):
        import aiosqlite
        async with aiosqlite.connect(self.db_path) as db:
            db.row_factory = aiosqlite.Row
            async with db.execute(
                "SELECT * FROM keys WHERE telegram_id = ? AND revoked = 0",
                (telegram_id,)
            ) as cursor:
                return [dict(row) for row in await cursor.fetchall()]
    
    async def revoke_key(self, key_id: int):
        import aiosqlite
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute("UPDATE keys SET revoked = 1 WHERE id = ?", (key_id,))
            await db.commit()
    
    async def expire_subscription(self, telegram_id: int):
        import aiosqlite
        async with aiosqlite.connect(self.db_path) as db:
            await db.execute(
                "UPDATE subscriptions SET active = 0 WHERE telegram_id = ?",
                (telegram_id,)
            )
            await db.commit()


async def health_check() -> tuple[ThreeXUIClient, WGEasyClient]:
    logger = logging.getLogger(__name__)
    db_path = os.path.dirname(settings.DB_PATH)
    if db_path and not os.path.exists(db_path):
        os.makedirs(db_path, exist_ok=True)
    await init_db(settings.DB_PATH)
    logger.info("Database initialized")

    three = ThreeXUIClient(
        base_url=settings.THREEXUI_URL,
        username=settings.THREEXUI_USERNAME,
        password=settings.THREEXUI_PASSWORD,
        web_path=settings.THREEXUI_WEBPATH,
    )
    for attempt, delay in enumerate([2, 4, 8, 16, 32], start=1):
        try:
            await three._login()
            logger.info("3x-ui login succeeded")
            break
        except Exception as e:
            logger.error("3x-ui login attempt %d failed: %s", attempt, e)
            if attempt == 5:
                logger.critical("3x-ui not available after 5 attempts")
                sys.exit(1)
            await asyncio.sleep(delay)

    wg = WGEasyClient(
        base_url=settings.WGEASY_URL,
        password=settings.WGEASY_PASSWORD,
    )
    for attempt, delay in enumerate([2, 4, 8, 16, 32], start=1):
        try:
            await wg._login()
            logger.info("wg-easy login succeeded")
            break
        except Exception as e:
            logger.error("wg-easy login attempt %d failed: %s", attempt, e)
            if attempt == 5:
                logger.critical("wg-easy not available after 5 attempts")
                sys.exit(1)
            await asyncio.sleep(delay)

    for attempt, delay in enumerate([2, 4, 8, 16, 32], start=1):
        try:
            inbound = await three.get_inbound(settings.VLESS_INBOUND_ID)
            if not inbound:
                raise RuntimeError("Inbound not found")
            ss = inbound.get("obj", {}).get("streamSettings", "{}")
            if isinstance(ss, str):
                import json
                ss = json.loads(ss)
            if not ss.get("realitySettings"):
                raise RuntimeError("Inbound missing realitySettings")
            logger.info("VLESS inbound verified")
            break
        except Exception as e:
            logger.error("Inbound check attempt %d failed: %s", attempt, e)
            if attempt == 5:
                logger.critical("VLESS inbound not available after 5 attempts")
                sys.exit(1)
            await asyncio.sleep(delay)

    return three, wg


async def main() -> None:
    setup_logging(settings.LOG_LEVEL)
    logger = logging.getLogger(__name__)
    logger.info("Starting TinVPN bot")

    three, wg = await health_check()

    # Initialize queries helper
    queries = Queries(settings.DB_PATH)

    bot = Bot(token=settings.BOT_TOKEN, parse_mode=ParseMode.HTML)
    dp = Dispatcher()
    dp["settings"] = settings
    dp["three"] = three
    dp["wg"] = wg
    dp["queries"] = queries

    dp.message.middleware(UserMiddleware(settings.DB_PATH))
    dp.callback_query.middleware(UserMiddleware(settings.DB_PATH))

    dp.include_router(start.router)
    dp.include_router(keys.router)
    dp.include_router(my_keys.router)
    dp.include_router(support.router)
    dp.include_router(admin.router)

    # Start expiry checker in background
    asyncio.create_task(
        expiry_checker(
            bot, 
            queries,
            three, 
            wg, 
            logger, 
            admin_ids=set(settings.ADMIN_IDS.split(",") if settings.ADMIN_IDS else []),
            interval_sec=3600
        )
    )

    try:
        await dp.start_polling(bot)
    finally:
        await three.close()
        await wg.close()
        await bot.session.close()


if __name__ == "__main__":
    asyncio.run(main())
