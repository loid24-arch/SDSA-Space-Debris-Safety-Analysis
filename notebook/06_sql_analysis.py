import os
import pandas as pd
from pathlib import Path
from sqlalchemy import create_engine, URL, text

password = os.getenv("SDSA_MYSQL_PASSWORD")

if not password:
    raise RuntimeError("SDSA_MYSQL_PASSWORD is not set")

database_url = URL.create(
    "mysql+pymysql",
    username="root",
    password=password,
    host="127.0.0.1",
    port=3306,
    database="sdsa"
)

engine = create_engine(database_url)
def test_connection():
    with engine.connect() as connection:
        result = connection.execute(text("SELECT DATABASE()"))
        print("Connected to:", result.scalar())

featured_files_path = (
    Path(__file__).resolve().parent.parent / "data" / "features"
)

if __name__ == "__main__":
    test_connection()
