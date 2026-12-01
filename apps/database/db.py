import os

from dotenv import load_dotenv
from sqlalchemy import create_engine , text
from sqlalchemy.orm import sessionmaker
from apps.database.base import Base



load_dotenv()

DB_HOST = os.getenv("DB_HOST")
DB_PORT = os.getenv("DB_PORT")
DB_NAME = os.getenv("DB_NAME")
DB_USER = os.getenv("DB_USER")
DB_PASSWORD = os.getenv("DB_PASSWORD")


from sqlalchemy.engine import URL

DATABASE_URL = URL.create(
    drivername="postgresql+psycopg2",
    username=DB_USER,
    password=DB_PASSWORD,
    host=DB_HOST,
    port=int(DB_PORT),
    database=DB_NAME
)
engine = create_engine(DATABASE_URL)


SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)


if __name__ == "__main__":

    try:
        with engine.connect() as connection:
            result = connection.execute(text("SELECT version()"))

            print("PostgreSQL connected successfully!")
            print(result.fetchone()[0])

        from apps.database import models

        Base.metadata.create_all(bind=engine)

        print("Banking database tables created successfully!")

    except Exception as e:
        print("Database operation failed!")
        print(e)
