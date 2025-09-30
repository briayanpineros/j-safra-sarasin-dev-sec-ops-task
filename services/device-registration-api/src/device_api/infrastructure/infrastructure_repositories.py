from device_api.application.application_ports import DeviceRepositoryPort
from device_api.domain.domain_entities import DeviceEntity
from device_api.infrastructure.infrastructure_database_pool import (
    get_connection,
    put_connection,
)


class PostgresDeviceRepository(DeviceRepositoryPort):
    def add(self, user_key: str, device_type: str) -> DeviceEntity:
        connection = get_connection()
        try:
            with connection, connection.cursor() as handler:
                handler.execute(
                    "INSERT INTO devices (user_key, device_type) VALUES (%s, %s) RETURNING id",
                    (user_key, device_type),
                )
                new_id = handler.fetchone()[0]
                return DeviceEntity(
                    id=new_id, user_key=user_key, device_type=device_type
                )
        finally:
            put_connection(connection)
