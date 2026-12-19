# ИСУГ «ТрансЛогистик»

Информационная система управления грузоперевозками для малого логистического бизнеса (ООО «ТрансЛогистик»).

Автор: Криворотов М.В., группа ПИ-123.

## Как запустить

1. Установите Python 3.11+ с галочкой Add to PATH.
2. Скачайте репозиторий ZIP или `git clone https://github.com/MaksiMKriW/isug-translogistik.git`
3. В папке проекта:

```bash
python -m venv .venv
.venv\Scripts\activate
pip install -r requirements.txt
alembic upgrade head
python -m examples.test_repository
uvicorn app.main:app --reload --port 8000
```

4. Откройте http://127.0.0.1:8000/docs — там можно проверять запросы.
5. Для Postman импортируйте `postman/ISUG.postman_collection.json`.

## Что сдаётся

- ЛР 4: модели, репозиторий, миграции, SQLite.
- ЛР 5: API со слоями schema / service / controller.
