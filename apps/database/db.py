
import os

import streamlit as st
from dotenv import load_dotenv
from sqlalchemy import create_engine, text
from sqlalchemy.engine import URL
from sqlalchemy.orm import sessionmaker

from apps.database.base import Base

load_dotenv()

def get_db_config():
    try:
        return {
            "DB_HOST": st.secrets["DB_HOST"],
            "DB_PORT": st.secrets["DB_PORT"],
            "DB_NAME": st.secrets["DB_NAME"],
            "DB_USER": st.secrets["DB_USER"],
            "DB_PASSWORD": st.secrets["DB_PASSWORD"],
        }
    except Exception:
        return {
            "DB_HOST": os.getenv("DB_HOST"),
            "DB_PORT": os.getenv("DB_PORT"),
            "DB_NAME": os.getenv("DB_NAME"),
            "DB_USER": os.getenv("DB_USER"),
            "DB_PASSWORD": os.getenv("DB_PASSWORD"),
        }


config = get_db_config()

required_values = ["DB_HOST", "DB_PORT", "DB_NAME", "DB_USER", "DB_PASSWORD"]

missing_values = [
    key for key in required_values
    if not config.get(key)
]

if missing_values:
    raise ValueError(
        f"Missing database configuration: {', '.join(missing_values)}"
    )

# NORMALIZE DATABASE HOST
db_host = str(config["DB_HOST"]).strip().lower()

# SSL CONFIGURATION
if db_host in ("localhost", "127.0.0.1"):
    db_query = {"sslmode": "disable"}
else:
    db_query = {"sslmode": "require"}

DATABASE_URL = URL.create(
    drivername="postgresql+psycopg2",
    username=config["DB_USER"],
    password=config["DB_PASSWORD"],
    host=db_host,
    port=int(config["DB_PORT"]),
    database=config["DB_NAME"],
    query=db_query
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
