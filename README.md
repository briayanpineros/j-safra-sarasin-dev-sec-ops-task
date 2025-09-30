# Device Registration & Statistics APIs

This project is composed of **two microservices** built with [FastAPI](https://fastapi.tiangolo.com/), designed following **Clean Architecture principles** to ensure scalability, maintainability, and clear separation of concerns.  

## Overview

- **Device Registration API**  
  - Endpoint: `POST /Device/register`  
  - Registers devices (Android, iOS, Watch, TV, etc.) into a **PostgreSQL** database.  

- **Statistics API**  
  - Endpoint: `POST /Log/auth` → Stores user login events.  
  - Endpoint: `GET /Log/auth/statistics?deviceType=Android` → Retrieves the number of devices registered by type.  

Both services run behind **Gunicorn + Uvicorn workers**, persist data in **PostgreSQL**, and are orchestrated with **Docker Compose**.  


## Tech Stack

- Python 3.12
- FastAPI
- Pydantic
- Gunicorn + Uvicorn
- PostgreSQL
- Docker & Docker Compose
- Clean Architecture

## Makefile
# 1) Release images (uses IMAGE_TAG)
make release IMAGE_TAG=1.0.1

# 2) Start the stack in the background
make up IMAGE_TAG=1.0.1

# 3) Run health checks + minimal API flow
make smoke

# 4) Follow logs
make logs

# 5) Stop and remove stack + volumes (DB data will be deleted)
make down