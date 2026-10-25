from sqlalchemy import Column, Integer, String, Boolean, ForeignKey
from my_fastapi_app.utils.db import Base

class StudentModel(Base):
    __tablename__= "student_names"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    section = Column(String)
    age = Column(Integer)
    is_regular = Column(Boolean, default=True)
    teacher_id = Column(Integer, ForeignKey("teacher_table.id", ondelete="CASCADE")) #means if teacher is removed from row then student will be removed automatically.

