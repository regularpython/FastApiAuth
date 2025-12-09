# src/db/models/user.py

from sqlalchemy import Column, Integer, String, Boolean
from src.db.database import Base, SessionLocal
from sqlalchemy.orm import Session


class User(Base):
    __tablename__ = "users"
    __table_args__ = {"schema": "users_auth"}
    id = Column(Integer, primary_key=True, index=True)
    first_name = Column(String(100))
    last_name = Column(String(100))
    email = Column(String(255), unique=True, index=True)
    password_hash = Column(String(255))
    phone = Column(String(20))
    is_active = Column(Boolean, default=True)


if __name__ == "__main__":




    db: Session = SessionLocal()
    users = db.query(User).all()
    for user in users:
        print(
            f"id={user.id}, "
            f"first_name={user.first_name}, "
            f"last_name={user.last_name}, "
            f"email={user.email}, "
            f"is_active={user.is_active}"
        )
    db.close()