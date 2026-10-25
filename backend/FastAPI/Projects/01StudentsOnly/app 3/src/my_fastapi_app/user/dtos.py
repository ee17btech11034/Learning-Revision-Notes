from pydantic import BaseModel

class StudentSchema(BaseModel):
    name:str
    section:str
    age:int
    is_regular:bool=True

class StudentResponseSchema(BaseModel):
    name:str
    section:str
    is_regular:bool
    teacher_id: int | None = 0