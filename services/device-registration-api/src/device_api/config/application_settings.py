import os

class Settings:
    db_name: str = os.getenv("DB_NAME", "devices")
    db_host: str = os.getenv("DB_HOST", "localhost")
    db_port: int = int(os.getenv("DB_PORT", "5432"))
    db_user: str = os.getenv("DB_USER", "devices_rw")
    db_ssl_mode: str = os.getenv("DB_SSL_MODE", "disable")
    db_password: str = os.getenv("DB_PASSWORD", "nopass")
    allowed_device_types: list[str] = [
        x.strip()
        for x in os.getenv("ALLOWED_DEVICE_TYPES", "iOS,Android,Watch,TV").split(",")
    ]
    log_level: str = os.getenv("LOG_LEVEL", "INFO")

settings = Settings()
