from pydantic import BaseModel

class DeviceCount(BaseModel):
    deviceType: str
    count: int
