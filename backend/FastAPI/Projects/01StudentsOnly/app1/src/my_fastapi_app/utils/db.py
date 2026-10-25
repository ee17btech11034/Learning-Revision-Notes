from sqlalchemy import create_engine
from sqlalchemy.orm import sessionmaker, declarative_base
from my_fastapi_app.utils.settings import settings

Base = declarative_base()

engine = create_engine(url=settings.DB_CONNECTION)

LocalSession = sessionmaker(bind=engine)

def get_db():
    session = LocalSession() # crete a session. 
    try:
        yield session
    finally:
        session.close() # closewhen closing the app.