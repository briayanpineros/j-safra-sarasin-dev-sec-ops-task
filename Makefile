REGISTRY = briayanpineros
IMAGE_TAG ?= latest

.PHONY: up down build push release logs ps smoke curl-register curl-log-auth curl-stats

build:
	@echo "*** Building images with tag $(IMAGE_TAG)"
	@IMAGE_TAG=$(IMAGE_TAG) docker-compose build

push:
	@echo "*** Pushing images to Docker Hub: $(REGISTRY)"
	@IMAGE_TAG=$(IMAGE_TAG) docker-compose push

release: build push
	@echo "*** Release completed: $(REGISTRY)/*:$(IMAGE_TAG)"

up:
	@echo "*** Starting stack"
	@IMAGE_TAG=$(IMAGE_TAG) docker-compose up -d

down:
	@echo "*** Stopping stack"
	@docker-compose down -v

logs:
	@docker-compose logs -f --tail=200

ps:
	@docker-compose ps

smoke:
	@echo "*** Health device-registration-api:" ; curl -sS http://localhost:8001/healthz ; echo
	@echo "*** Health statistics-api:" ; curl -sS http://localhost:8002/healthz ; echo
	@$(MAKE) curl-register
	@sleep 1
	@$(MAKE) curl-log-auth
	@sleep 1
	@$(MAKE) curl-stats

curl-register:
	@echo "*** POST /Device/register"
	@curl -sS -X POST http://localhost:8001/Device/register \
	  -H "Content-Type: application/json" \
	  -d '{"userKey":"mk-user","deviceType":"Android"}' ; echo

curl-log-auth:
	@echo "*** POST /Log/auth"
	@curl -sS -X POST http://localhost:8002/Log/auth \
	  -H "Content-Type: application/json" \
	  -d '{"userKey":"mk-user","deviceType":"Android"}' ; echo

curl-stats:
	@echo "*** GET /Log/auth/statistics?deviceType=Android"
	@curl -sS "http://localhost:8002/Log/auth/statistics?deviceType=Android" ; echo