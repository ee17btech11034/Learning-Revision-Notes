from my_fastapi_app.teacher.dtos import TeacherSchema, TeacherLoginSchema
from sqlalchemy.orm import Session
from my_fastapi_app.teacher.models import TeacherModel
from my_fastapi_app.utils.settings import settings
from fastapi import HTTPException, status, Request, BackgroundTasks
from pwdlib import PasswordHash
from datetime import datetime, timedelta
from my_fastapi_app.utils.mail import send_email
import jwt



password_hash = PasswordHash.recommended()

def get_hashed_password(password:str):
    return password_hash.hash(password)


def verify_password(plain_pass, hashed_pass):
    return password_hash.verify(plain_pass, hashed_pass)



async def register(body:TeacherSchema, bg_task:BackgroundTasks, db:Session):
    # print(body)
    ## Need to do some checks
    # 1. Username validation -> if no already existing uname as same
    is_teacher = db.query(TeacherModel).filter(TeacherModel.username == body.username).first()
    if (is_teacher):
        raise HTTPException(400, detail="Username already exist...")
    
    # 2. email validation
    is_teacher = db.query(TeacherModel).filter(TeacherModel.email == body.email).first()
    if (is_teacher):
        raise HTTPException(400, detail="Email already exist...")

    ## Hash password
    hashed_password = get_hashed_password(body.password)

    new_teacher = TeacherModel(name = body.name,
                                username = body.username,
                                hash_password = hashed_password,
                                email = body.email,
                                homeroom_class = body.homeroom_class,
                                is_mentor = body.is_mentor
                            )

    db.add(new_teacher)
    db.commit()
    db.refresh(new_teacher)


    ## Send email confirmation
    # await send_email(new_teacher.email) # simple
    bg_task.add_task(send_email, [new_teacher.email])


    # return {"msg":"Registration Done...", "new_teacher":new_teacher}
    return new_teacher


def login_teacher(body:TeacherLoginSchema, db:Session):

    is_teacher = db.query(TeacherModel).filter(TeacherModel.username == body.username).first()
    if not is_teacher:
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Username does not exist...")
    # print(body)


    if not verify_password(body.password, is_teacher.hash_password):
        raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Password is incorrect...")

    # now useris validated -> so generate a token
    # token = jwt.encode({})
    # encode takes 3 pastrs
        # 1. Payload -> data that we want to encode -> mainly unique addresses
        # 2. Secret Key -> Individual secret key in our whole system
        # 3. algorithm -> on which encode and decode will happen
    # We define key in env file.

    # token = jwt.encode({"_id":is_teacher.id, "username":is_teacher.username}, settings.SECRET_KEY, settings.ALGORITHM)
    # is upar wale me token har baar same hi hoga that can be issue, so to make it different everytime.
    
    # iske liye ham expiry time add krte hai ki generated ke kitne der baad tak ye valid hoga
    exp_time = datetime.now() + timedelta(minutes=settings.EXP_TIME)
    token = jwt.encode({"_id":is_teacher.id, "username":is_teacher.username, "exp":exp_time.timestamp()}, settings.SECRET_KEY, settings.ALGORITHM)


    return {"token": token}


# # token send
# def is_authenticated(request:Request, db:Session):
#     # print(request.headers)
#     token = request.headers.get("authorization")
#     if not token:
#         raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User does not exist...")
#     # print(token.split(" ")[-1])
#     token = token.split(" ")[-1]

#     data = jwt.decode(token, settings.SECRET_KEY, settings.ALGORITHM)
#     # print(data)

#     teacher_id = data.get("_id")
#     # exp_time = data.get("exp")

#     # curr_time = datetime.now().timestamp()
#     # print("time diff: ", exp_time - curr_time)
#     # if (curr_time > exp_time): #not needed as this is validated in decode itself
#     #     raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="You are not authorized. Token expired.")

#     is_teacher = db.query(TeacherModel).filter(TeacherModel.id == teacher_id).first()
#     if not is_teacher:
#         raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User does not exist...")

#     return is_teacher


# token send
# def is_authenticated(request:Request, db:Session):
#     try:
#         token = request.headers.get("authorization")
#         if not token:
#             raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User does not exist...")
#         token = token.split(" ")[-1]

#         data = jwt.decode(token, settings.SECRET_KEY, settings.ALGORITHM)
#         # print(data)

#         teacher_id = data.get("_id")

#         is_teacher = db.query(TeacherModel).filter(TeacherModel.id == teacher_id).first()
#         if not is_teacher:
#             raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="User does not exist...")

#         return is_teacher
#     except jwt.ExpiredSignatureError:
#         raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Not authorized...")
#     except jwt.InvalidTokenError: # for gereral
#         raise HTTPException(status_code=status.HTTP_401_UNAUTHORIZED, detail="Not authorized...") # Moved to helper as we want this as dependency