from sqlalchemy import Column, Integer, String, Boolean
from my_fastapi_app.utils.db import Base

class StudentModel(Base):
    __tablename__= "student_names"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    section = Column(String)
    age = Column(Integer)
    is_regular = Column(Boolean, default=True)

