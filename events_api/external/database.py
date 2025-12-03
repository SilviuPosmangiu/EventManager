from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
import os
from dotenv import load_dotenv

load_dotenv()

DATABASE_URL = os.getenv("DATABASE_EVENIMENTE_URL")
DEBUG = (os.getenv("DEBUG") == "True")

engine = create_engine(DATABASE_URL, echo=DEBUG)

SessionLocal = sessionmaker(autocommit=False, autoflush=False, bind=engine)

Base = declarative_base()

def get_db():
    try:
        db = SessionLocal()
        
        db.connection()
    except Exception as e:
        print("Eroare la conectarea la baza de date: ", e)
        yield None
        return
    try:
        yield db
    finally:
        db.close()
