from fastapi import FastAPI, HTTPException, status
from device_api.domain.domain_value_objects import DeviceRegistrationInput
from device_api.domain.domain_exceptions import InvalidDeviceTypeError
from device_api.infrastructure.infrastructure_repositories import (
    PostgresDeviceRepository,
)
from device_api.application.register_device_use_case import RegisterDeviceUseCase

app = FastAPI(title="DeviceRegistrationAPI", version="1.0.0")


@app.get("/healthz")
def healthz() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/readyz")
def readyz() -> dict[str, str]:
    return {"status": "ready"}


@app.post("/Device/register", status_code=status.HTTP_200_OK)
def register_device(payload: DeviceRegistrationInput) -> dict[str, int]:
    repo = PostgresDeviceRepository()
    use_case = RegisterDeviceUseCase(repo)
    try:
        use_case.execute(payload)
        return {"statusCode": 200}
    except InvalidDeviceTypeError as ie:
        raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail=str(ie))
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail=str(e)
        )