import time
from psycopg2.extensions import connection as PgConnection
from psycopg2.pool import SimpleConnectionPool
from psycopg2 import OperationalError
from statistics_api.config.application_settings import settings


_pool: SimpleConnectionPool | None = None


def _dsn() -> str:
    opts = "-c statement_timeout=5000"
    return (
        f"dbname={settings.db_name} user={settings.db_user} "
        f"password={settings.db_password} host={settings.db_host} "
        f"port={settings.db_port} sslmode={settings.db_ssl_mode} "
        f"options='{opts}'"
    )


def get_pool() -> SimpleConnectionPool:
    global _pool
    if _pool:
        return _pool
    delay = 0.5
    for _ in range(10):
        try:
            _pool = SimpleConnectionPool(minconn=1, maxconn=10, dsn=_dsn())
            _init_schema()
            return _pool
        except OperationalError:
            time.sleep(delay)
            delay = min(delay * 2, 5.0)
    _pool = SimpleConnectionPool(minconn=1, maxconn=10, dsn=_dsn())
    _init_schema()
    return _pool


def _init_schema() -> None:
    connection = get_pool().getconn()
    try:
        with connection.cursor() as handler:
            handler.execute(
                """
            CREATE TABLE IF NOT EXISTS login_events(
              id SERIAL PRIMARY KEY,
              user_key VARCHAR(255) NOT NULL,
              device_type VARCHAR(50) NOT NULL,
              created_at TIMESTAMPTZ NOT NULL DEFAULT NOW()
            );
            CREATE INDEX IF NOT EXISTS idx_login_events_type ON login_events(device_type);
            """
            )
        connection.commit()
    finally:
        get_pool().putconn(connection)


def get_connection() -> PgConnection:
    return get_pool().getconn()


def put_connection(connection: PgConnection) -> None:
    get_pool().putconn(connection)
