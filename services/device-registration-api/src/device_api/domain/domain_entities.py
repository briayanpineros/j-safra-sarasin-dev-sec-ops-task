from pydantic import BaseModel

class DeviceEntity(BaseModel):
    id: int | None = None
    user_key: str
    device_type: str
