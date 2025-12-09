# src/core/config.py

DB_USER = "postgres"
DB_PASSWORD = "Admin123"
DB_HOST = "localhost"
DB_PORT = 5433
DB_NAME = "fastapi_db"

DATABASE_URL = (
    f"postgresql+psycopg2://{DB_USER}:{DB_PASSWORD}"
    f"@{DB_HOST}:{DB_PORT}/{DB_NAME}"
)
