from fastapi import FastAPI
from my_fastapi_app.utils.db import Base, engine
from my_fastapi_app.user.router import student_routes
from my_fastapi_app.teacher.router import teacher_routes



# from my_fastapi_app.user.models import StudentModel # this was just for db testing in step 6.

Base.metadata.create_all(engine) # create Db and prepare right at the start -> It does not alter or modify the table it just check that is a table with name is present or not. 
# Like we added new col but now it is not updated because of it (app 3) -> For this we need migration tool.
# Alembic is better option. 

app = FastAPI() # we can provde title, description as well. 

app.include_router(student_routes) # now all routes from user are added in main file.
app.include_router(teacher_routes)