import aiosqlite

MIGRATIONS = [
    """
    CREATE TABLE IF NOT EXISTS users (
        telegram_id INTEGER PRIMARY KEY,
        username TEXT,
        first_name TEXT,
        is_banned INTEGER DEFAULT 0,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP
    );
    """,
    """
    CREATE TABLE IF NOT EXISTS keys (
        id INTEGER PRIMARY KEY AUTOINCREMENT,
        telegram_id INTEGER NOT NULL,
        protocol TEXT NOT NULL CHECK(protocol IN ('wireguard', 'vless')),
        client_name TEXT NOT NULL,
        client_id TEXT,
        inbound_id INTEGER,
        config TEXT,
        is_active INTEGER DEFAULT 1,
        expires_at TIMESTAMP,
        created_at TIMESTAMP DEFAULT CURRENT_TIMESTAMP,
        revoked_at TIMESTAMP,
        FOREIGN KEY (telegram_id) REFERENCES users(telegram_id)
    );
    """,
    """
    CREATE INDEX IF NOT EXISTS idx_keys_user ON keys(telegram_id);
    """,
    """
    CREATE INDEX IF NOT EXISTS idx_keys_active ON keys(is_active);
    """,
]


async def init_db(db_path: str) -> None:
    async with aiosqlite.connect(db_path) as db:
        for sql in MIGRATIONS:
            await db.execute(sql)
        await db.commit()
