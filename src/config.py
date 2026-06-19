from pydantic_settings import BaseSettings


class Settings(BaseSettings):
    BOT_TOKEN: str
    ADMIN_IDS: str
    SUPPORT_USERNAME: str = ""

    THREEXUI_URL: str
    THREEXUI_USERNAME: str
    THREEXUI_PASSWORD: str
    THREEXUI_WEBPATH: str
    VLESS_INBOUND_ID: int = 1
    VLESS_HOST: str = "panel.tinvpn.ru"

    WGEASY_URL: str
    WGEASY_PASSWORD: str

    DB_PATH: str = "/app/data/tinvpn.db"
    LOG_LEVEL: str = "INFO"

    @property
    def admin_ids(self) -> list[int]:
        return [int(x.strip()) for x in self.ADMIN_IDS.split(",") if x.strip()]

    class Config:
        env_file = ".env"
        env_file_encoding = "utf-8"
