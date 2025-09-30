import os


class Settings:
    db_host: str = os.getenv("DB_HOST", "localhost")
    db_port: int = int(os.getenv("DB_PORT", "5432"))
    db_name: str = os.getenv("DB_NAME", "devices")
    db_user: str = os.getenv("DB_USER", "devices_rw")
    db_ssl_mode: str = os.getenv("DB_SSL_MODE", "disable")
    db_password: str = os.getenv("DB_PASSWORD", "nopass")
    device_reg_api_url: str = os.getenv("DEVICE_REG_API_URL", "http://localhost:8001")
    log_level: str = os.getenv("LOG_LEVEL", "INFO")


settings = Settings()
