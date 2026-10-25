from sqlalchemy import Column, String, Integer, DateTime, Boolean
from my_fastapi_app.utils.db import Base

class TeacherModel(Base):
    __tablename__="teacher_table"

    id = Column(Integer, primary_key=True)
    name = Column(String)
    username = Column(String, unique=True, nullable=False)
    hash_password = Column(String, nullable=False)
    email = Column(String)
    homeroom_class = Column(String, default="0A")
    is_mentor = Column(Boolean, default=False)