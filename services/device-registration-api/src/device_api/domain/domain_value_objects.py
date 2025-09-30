from pydantic import BaseModel, Field

class DeviceRegistrationInput(BaseModel):
    userKey: str = Field(min_length=1)
    deviceType: str = Field(min_length=1)
