from fastapi import FastAPI, HTTPException, Query, status
import requests
from typing import Annotated
from requests.exceptions import RequestException
from statistics_api.config.application_settings import settings
from statistics_api.domain.domain_value_objects import LoginEvent
from statistics_api.infrastructure.infrastructure_repositories import StatsRepository

app = FastAPI(title="StatisticsAPI", version="1.0.0")


@app.get("/healthz")
def healthz() -> dict[str, str]:
    return {"status": "ok"}


@app.get("/readyz")
def readyz() -> dict[str, str]:
    return {"status": "ready"}


@app.post("/Log/auth", status_code=status.HTTP_200_OK)
def log_auth(event: LoginEvent) -> dict[str, int | str]:
    try:
        url = f"{settings.device_reg_api_url}/Device/register"
        r = requests.post(url, json=event.model_dump(), timeout=5)
        if r.status_code == 200:
            return {"statusCode": 200, "message": "success"}
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail="BAD REQUEST"
        )
    except RequestException:
        raise HTTPException(
            status_code=status.HTTP_502_BAD_GATEWAY,
            detail="DEVICE REGISTRATION API UNREACHABLE",
        )
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail=str(e)
        )


@app.get("/Log/auth/statistics")
def stats(
    device_type: Annotated[str, Query(..., min_length=1, alias="deviceType")],
) -> dict[str, int | str]:
    try:
        count = StatsRepository().count_by_type(device_type)
        return {"deviceType": device_type, "count": count}
    except Exception as e:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST, detail=str(e)
        )