# Лабораторная работа 5

К проекту ЛР 4 добавлены слои:

- `app/schemas/models.py` — схемы входа и выхода (Pydantic)
- `app/services/trip_service.py` — бизнес-логика и правила рейса
- `app/routers/api.py` — контроллеры REST API
- `app/main.py` — точка входа FastAPI

Проверка: запустить `uvicorn app.main:app --reload --port 8000` и открыть `/docs` или Postman.
