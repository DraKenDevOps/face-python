TAG ?= latest
build:
	docker build -t facepython:$(TAG) .
up:
	docker compose up -d
down:
	docker compose down
logs:
	docker compose logs -f
restart: down up
bash:
	docker compose exec facepython bash
shell:
	docker compose exec facepython sh
