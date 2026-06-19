import asyncio


async def expiry_checker(bot, queries, threexui, wgeasy, logger, admin_ids: set[int], interval_sec: int = 3600):
    while True:
        try:
            expired_users = await queries.get_expired_subscriptions()
            for user in expired_users:
                tg_id = user["telegram_id"]
                if tg_id in admin_ids:
                    continue
                keys = await queries.get_active_keys(tg_id)
                for key in keys:
                    try:
                        if key["protocol"] == "vless":
                            await threexui.del_client(key["inbound_id"], key["client_id"])
                        elif key["protocol"] == "wireguard":
                            if wgeasy:
                                await wgeasy.delete_client(key["client_id"])
                        await queries.revoke_key(key["id"])
                    except Exception:
                        logger.exception("Failed to revoke key %s on expiry", key["id"])
                await queries.expire_subscription(tg_id)
                try:
                    from src.keyboards.inline import subscription_menu
                    await bot.send_message(
                        tg_id,
                        "\u23f3 Твоя подписка закончилась, ключи отключены.\n"
                        "Продли подписку, чтобы продолжить:",
                        reply_markup=subscription_menu(),
                    )
                except Exception:
                    pass
        except Exception:
            logger.exception("expiry_checker iteration failed")
        await asyncio.sleep(interval_sec)
