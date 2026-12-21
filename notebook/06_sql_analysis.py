import os
from sqlalchemy import create_engine, URL

password = os.getenv("SDSA_MYSQL_PASSWORD")

if not password:
    raise RuntimeError("SDSA_MYSQL_PASSWORD is not set")

database_url = URL.create(
    drivername="mysql+pymysql",
    username="root",
    password=password,
    host="localhost",
    port=3306,
    database="sdsa"
)

engine = create_engine(database_url)
