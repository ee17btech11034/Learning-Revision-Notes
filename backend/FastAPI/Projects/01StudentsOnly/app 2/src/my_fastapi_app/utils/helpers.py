from fastapi import Request, HTTPException, status, Depends
from sqlalchemy.orm import Session
from my_fastapi_app.teacher.models import TeacherModel
from my_fastapi_app.utils.settings import settings
from my_fastapi_app.utils.db import get_db
import jwt



def is_authenticated(request:Request, db:Session = Depends(get_db)):
    try:
        token = request.headers.get("authorization")
        if not token:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User does not exist(unauthorized)...")
        token = token.split(" ")[-1]

        data = jwt.decode(token, settings.SECRET_KEY, settings.ALGORITHM)
        # print(data)

        teacher_id = data.get("_id")

        is_teacher = db.query(TeacherModel).filter(TeacherModel.id == teacher_id).first()
        if not is_teacher:
            raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User does not exist(unauthorized)...")

        return is_teacher
    except jwt.ExpiredSignatureError:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Not authorized...")
    except jwt.InvalidTokenError: # for gereral
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Not authorized...")