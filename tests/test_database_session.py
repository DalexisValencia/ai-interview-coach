from sqlalchemy import select

from database.connection import SessionLocal
from database.models import User

def main():
    # CREATE
    with SessionLocal().begin() as session:
        user = User(
            full_name="SQLAlchemy Test",
            email="sqlalchemy-test@example.com",
        )
        
        session.add(user)
        
    # READ
    with SessionLocal().begin() as session:
        statement = select(User).where(
            User.email == "sqlalchemy-test@example.com"
        )
        
        user = session.scalars(statement).first()
        
        if user:
            print(user.id)
            print(user.full_name)
    
    # UPDATE
    with SessionLocal.begin() as session:
        user = session.scalars(
            select(User).where(
                User.email == "sqlalchemy-test@example.com"
            )
        ).first()
        
        if user:
            user.full_name = "SQLAlchemy Test Updated"

if __name__ == "__main__":
    main()