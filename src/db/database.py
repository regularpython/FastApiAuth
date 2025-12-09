from sqlalchemy import create_engine, text
from sqlalchemy.orm import sessionmaker, declarative_base

from src.common.config import DATABASE_URL


engine = create_engine(DATABASE_URL)
SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()


if __name__ == "__main__":
    pass
    # def get_all_users():
    #     with engine.connect() as connection:
    #         query = text("SELECT * FROM users_auth.users;")
    #         result = connection.execute(query)
    #         rows = result.fetchall()
    #         return [dict(row._mapping) for row in rows]
    #
    #
    # users = get_all_users()
    # for user in users:
    #     print(user)
