from pydantic import BaseModel, EmailStr

class TeacherSchema(BaseModel):
    name : str
    username : str
    password : str
    email : EmailStr
    homeroom_class : str
    is_mentor : bool

class TeacherResponseSchema(BaseModel):
    id: int
    name : str
    username : str
    email : EmailStr
    homeroom_class : str
    is_mentor : bool

class TeacherLoginSchema(BaseModel):
    username : str
    password : str