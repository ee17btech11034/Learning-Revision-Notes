from my_fastapi_app.user.dtos import StudentSchema
from sqlalchemy.orm import Session
from my_fastapi_app.user.models import StudentModel
from fastapi import HTTPException
from my_fastapi_app.teacher.models import TeacherModel

def add_student(body:StudentSchema, db: Session, teacher:TeacherModel):
    # print(body) # but this is pydantic object, use model_dump to make it dict.
    # print(body.model_dump())
    data = body.model_dump()

    new_student = StudentModel(name = data["name"],
                                section = data["section"],
                                age = data["age"],
                                is_regular = data["is_regular"],
                                teacher_id = teacher.id # new added -> step 14 (1st way)
                            )


    db.add(new_student)
    db.commit()
    db.refresh(new_student) # refresh as it will fetch new data with ID. 

    # return {"status":"Student added successfully...", "data":new_student}
    return new_student # this will have to return with new response dtos check

def get_students(db:Session): # ass teacher as dependency.
    students = db.query(StudentModel).all()
    # students = db.query(StudentModel).filter(StudentModel.teacher_id == teacher.id).all() ## this will be done when dependes on teacher.
    return {
        "status":"All Students",
        "data":students
    }

def get_student(student_id:int, db:Session):
    student = db.query(StudentModel).get(student_id) # is table ya model wale me jake is id ko find kro

    if not student:
        # return HTTPException(404) # it will send 200 
        raise HTTPException(404) 
    
    return {
        "status": "Successfully fetched the student",
        "student": student
    }

def update_student(body:StudentSchema, student_id:int, db: Session):
    student = db.query(StudentModel).get(student_id) 
    
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    # student.name = body.name if (body.name) else student.name
    # student.section = body.section if (body.section) else student.section
    # student.age = body.age if (body.age) else student.age
    # student.is_regular = body.is_regular if (body.is_regular) else student.is_regular



    ###### Authorization
    # if (student.teacher_id != teacher.id): raise exception as other users can not updat the task aof other user 


    # body = body.model_dump() # using this will create the new row entry and remove the old row. 
    body = body.model_dump(exclude_unset=True) # no use, still same above issue -> but found it is chara of SQL

    for field, value in body.items():
        setattr(student, field, value)
    
    db.add(student)
    db.commit()
    db.refresh(student)

    return {
            "status": "Successfully Updated the student Details",
            "student": student
        }

def dalete_student(student_id:int, db:Session):
    student = db.query(StudentModel).get(student_id) 
        
    if not student:
        raise HTTPException(status_code=404, detail="Student not found")

    # ######### Here also use authorization.
    db.delete(student)
    db.commit()

    # return {
    #     "status": "Successfully Removed the student Details",
    #     "student": student
    # } # generally delete kuch bhi return nhi karta hai
    return None