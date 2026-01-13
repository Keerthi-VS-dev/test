from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from urllib.parse import quote_plus

# MySQL connection URL
# Format:
# mysql+pymysql://<username>:<password>@<host>:<port>/<database_name>

SQLALCHEMY_DATABASE_URL = (
    f"mysql+pymysql://root:{quote_plus('mysql@250920')}@localhost:3306/attend_db"
)
engine = create_engine(SQLALCHEMY_DATABASE_URL)

SessionLocal = sessionmaker(
    autocommit=False,
    autoflush=False,
    bind=engine
)
Base = declarative_base()
