from fastapi import APIRouter, Depends, status, Request
from my_fastapi_app.teacher.dtos import TeacherSchema, TeacherResponseSchema, TeacherLoginSchema
from sqlalchemy.orm import Session
from my_fastapi_app.utils.db import get_db
from my_fastapi_app.teacher import controller


teacher_routes = APIRouter(prefix="/teacher")

@teacher_routes.post("/register", response_model=TeacherResponseSchema, status_code=status.HTTP_201_CREATED)
def register(body:TeacherSchema, db:Session= Depends(get_db)):
    return controller.register(body, db)


@teacher_routes.post("/login", status_code=status.HTTP_200_OK)
def login_teacher(body:TeacherLoginSchema, db:Session= Depends(get_db)):
    return controller.login_teacher(body, db)

@teacher_routes.get("/is_auth", response_model=TeacherResponseSchema, status_code=status.HTTP_200_OK) # here get is done because we are sending it in headers not in body.
def is_authenticated(request:Request, db:Session= Depends(get_db)):
    return controller.is_authenticated(request, db)