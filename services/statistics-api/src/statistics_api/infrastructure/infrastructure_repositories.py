from statistics_api.infrastructure.infrastructure_database_pool import (
    get_connection,
    put_connection,
)


class StatsRepository:
    def count_by_type(self, device_type: str) -> int:
        connection = get_connection()
        try:
            with connection, connection.cursor() as handler:
                handler.execute(
                    "SELECT COUNT(*) FROM devices WHERE device_type = %s",
                    (device_type,),
                )
                return int(handler.fetchone()[0])
        finally:
            put_connection(connection)
