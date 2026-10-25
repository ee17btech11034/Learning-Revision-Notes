from fastapi import APIRouter, Depends, status
from my_fastapi_app.user import controller
from my_fastapi_app.user.dtos import StudentSchema, StudentResponseSchema
from my_fastapi_app.utils.db import get_db
from my_fastapi_app.utils.helpers import is_authenticated
from my_fastapi_app.teacher.models import TeacherModel
from sqlalchemy.orm import Session


student_routes = APIRouter(prefix="/student") # It tells ki iska main path kya hoga
# path .... localhost/student/(add or update or delete)



# @student_routes.post("/add") # here path will be /student/add or create
# @student_routes.post("/add", status_code=status.HTTP_201_CREATED) # new with status code -> it will return this status code
@student_routes.post("/add", response_model = StudentResponseSchema, status_code=status.HTTP_201_CREATED) # new with status code -> it will return this status code
def add_student(body:StudentSchema, db:Session = Depends(get_db), teacher:TeacherModel = Depends(is_authenticated)): # depends tells that we need db for this or else no use
# def add_student(body:StudentSchema, db:Session = Depends(get_db)): # depends tells that we need db for this or else no use
    return controller.add_student(body, db, teacher) # Isme StudentResponseSchema iske according hi response return hoga agar kuch etravalues hai bhi to wo send nhi hongi


# @student_routes.get("/all")
# @student_routes.get("/all", response_model = List[StudentResponseSchema], status_code=status.HTTP_200_OK) # from typing import List
@student_routes.get("/all", status_code=status.HTTP_200_OK)
def get_students(db:Session = Depends(get_db)):
    return controller.get_students(db)

@student_routes.get("/{student_id}", status_code=status.HTTP_200_OK)
def get_student(student_id:int, db:Session = Depends(get_db)):
    return controller.get_student(student_id, db)

# @student_routes.put("/update/{student_id}")
@student_routes.put("/update/{student_id}", status_code=status.HTTP_201_CREATED)
def update_student(body:StudentSchema, student_id:int, db:Session = Depends(get_db)):
    return controller.update_student(body, student_id, db)

# @student_routes.delete("/delete/{student_id}")
# @student_routes.delete("/delete/{student_id}", response_model = None, status_code=status.HTTP_204_NO_CONTENT)
@student_routes.delete("/delete/{student_id}", status_code=status.HTTP_204_NO_CONTENT)
def dalete_student(student_id:int, db:Session = Depends(get_db)):
    return controller.dalete_student(student_id, db)