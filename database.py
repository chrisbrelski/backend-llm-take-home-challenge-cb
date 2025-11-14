import os

from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker

from dotenv import load_dotenv

load_dotenv()

dbUrl = os.environ.get("DATABASE_URL")

engine = create_engine(dbUrl)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)
