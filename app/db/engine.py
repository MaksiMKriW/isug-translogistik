from sqlalchemy import create_engine

# Файл базы лежит рядом с проектом. Менять ничего не нужно.
DATABASE_URL = "sqlite:///translogistik.db"

engine = create_engine(
    DATABASE_URL,
    connect_args={"check_same_thread": False},
)
