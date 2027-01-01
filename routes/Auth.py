import os
from dotenv import load_dotenv
from models import User, get_db
from pydantic import BaseModel
from fastapi import APIRouter,FastAPI, Depends, Request,HTTPException,status,Response # Depnds is added so records are persisted to the database
#below are imports that allow authentication and authorization
from fastapi.security import OAuth2PasswordBearer, OAuth2PasswordRequestForm   #fastapi uses this request form to safely read login details
from datetime import datetime,timedelta,timezone
from typing_extensions import Annotated
from jose import jwt ,JWTError
from passlib.context import CryptContext  
from typing import List

from rate_limit import strict_limit, moderate_limit, low_limit

from fastapi.responses import JSONResponse  #FastAPI puts the JWT into an HttpOnly cookie.


from sqlalchemy.orm import Session

load_dotenv(override=True)

router = APIRouter()


SECRET_KEY = os.getenv("SECRET_KEY")
if not SECRET_KEY:
    raise RuntimeError("SECRET_KEY is not set. Add it to your .env file.")
ALGORITHM="HS256"

oauth2_scheme=OAuth2PasswordBearer(tokenUrl="token")  #unused since i switched to http

#setup password context(bycrpt) and secret key for signing context

pwd_context=CryptContext(schemes=["bcrypt"],deprecated="auto")

# hashed_password = pwd_context.hash(password)

# print(hashed_password)


#FAKe db to be removed


class UserSchema(BaseModel):
    username:str
    email:str
    hashed_password:str
    role:str

class RegisterSchema(BaseModel):
    username: str
    email: str
    password: str
    confirm_password: str

    

#the login route
@router.post("/token",dependencies=[strict_limit])
async def login(response: Response,form_data:Annotated[OAuth2PasswordRequestForm,Depends()],
                db: Annotated[Session, Depends(get_db)]):
     user = db.query(User).filter(
          User.username == form_data.username
           ).first()
     if not user:
        raise HTTPException(status_code=400,detail="Incorrect username or password")
     

    #verify  password using bycrpt

     password_matches=pwd_context.verify(form_data.password,user.hashed_password)

     if not password_matches:
            raise HTTPException(status_code=400, detail="Incorrect username or password")

    #creatte the jtw
     expire_time=datetime.now(timezone.utc)+timedelta(minutes=15)
     token_data={"sub":user.username,"exp":expire_time}

    #sign with our secret key so no one can forge it

     encoded_jwt=jwt.encode(token_data, SECRET_KEY,algorithm=ALGORITHM)

     response.set_cookie(
        key="access_token",
        value=encoded_jwt,
        httponly=True,
        secure=True,
        samesite="none",
        max_age=900
    )  #response.set_cookie i have added to allow cookies to store jwt, in login route above i also added 'response: Response'

#RETURN TO THE USER
     return {"message":"login successful"}

#dependency function
async def get_current_user(request: Request,
                           db: Annotated[Session, Depends(get_db)]):

    token = request.cookies.get("access_token")


    credentials_exception=HTTPException(
        status_code=status.HTTP_401_UNAUTHORIZED,
        detail="could not validate credentials",
        headers={"WWW-Authenticate":"Bearer"}
    )

 # No cookie = not logged in
    if not token:
        raise credentials_exception

    try:
        #decode token using secret key
        payload=jwt.decode(token,SECRET_KEY,algorithms=[ALGORITHM])
        username:str=payload.get("sub")
        if username is None:
            raise credentials_exception
    except JWTError:
        #if the token is altered expired or fake it will fail here
        raise credentials_exception

    #look up the user in the db using username from token
    user = db.query(User).filter(
        User.username == username
    ).first()

    if user is None:
        raise credentials_exception
    return user

#a protected endpoint
@router.get("/users/me", dependencies=[low_limit])
async def read_users_me(current_user:Annotated[User,
                                               Depends(get_current_user)]):
    #this code only runs if token was valid
    #never return the password hash
    return {
        "id": current_user.id,
        "username": current_user.username,
        "email": current_user.email,
        "role": current_user.role
    }

#authorization dependancy helper
class RoleChecker:
    def __init__(self, allowed_roles:List[str]):
        self.allowed_roles=allowed_roles
    def __call__(self,current_user:Annotated[dict,
                                            Depends(get_current_user)]):
    #checks if user role is allowed 
        if current_user.role not in self.allowed_roles:
            raise HTTPException(
            status_code=status.HTTP_403_FORBIDDEN,
            detail="No permission to access"
        )
        return current_user

#create specific permission gates
allow_admin=RoleChecker(["admin"])
allow_any_user=RoleChecker(["admin","customer"])
admin_only=Depends(allow_admin)

#endpoint for promoting a user to admin

@router.post("/admin/users/{username}/promote",dependencies=[moderate_limit])
async def promote_user_to_admin(
    username: str,
    current_user: Annotated[User, Depends(allow_admin)],
    db: Annotated[Session, Depends(get_db)]
):
    # Find the user we want to promote
    user = db.query(User).filter(
        User.username == username
    ).first()

    if not user:
        raise HTTPException(
            status_code=404,
            detail="User not found"
        )

    # Check if they are already an admin
    if user.role == "admin":
        raise HTTPException(
            status_code=400,
            detail="User is already an admin"
        )

    # Promote user
    user.role = "admin"

    db.commit()
    db.refresh(user)

    return {
        "message": f"{user.username} is now an admin",
        "username": user.username,
        "role": user.role
    }

#endpoints with authorization
@router.get('/dashboard',dependencies=[low_limit])
async def view_dashboard(current_user:Annotated[dict,Depends(allow_any_user)]):
    return {
    "message": f"welcome to your dashboard,{current_user.username}!"
}

@router.get('/admin/settings')
async def view_admin_settings(current_user:Annotated[dict,Depends(allow_admin)]):
    return {"message":"welcome to admin panel"}

@router.post("/logout")
async def logout(response: Response):
    response.delete_cookie("access_token")
    return {"message": "logged out successfully"}


@router.post("/register",dependencies=[strict_limit])
async def register(
    user_data: RegisterSchema,
    db: Annotated[Session, Depends(get_db)]
):
    # Check if username already exists
    existing_username = db.query(User).filter(
        User.username == user_data.username
    ).first()

    if existing_username:
        raise HTTPException(
            status_code=400,
            detail="Username already exists"
        )

    # Check if email already exists
    existing_email = db.query(User).filter(
        User.email == user_data.email
    ).first()

    if existing_email:
        raise HTTPException(
            status_code=400,
            detail="Email already exists"
        )

    if user_data.password != user_data.confirm_password:
        raise HTTPException(
        status_code=400,
        detail="Passwords do not match"
    )

    # Hash the password before storing it
    hashed_password = pwd_context.hash(user_data.password)

    # Create user
    new_user = User(
        username=user_data.username,
        email=user_data.email,
        hashed_password=hashed_password,
        role="customer"
    )

    db.add(new_user)
    db.commit()
    db.refresh(new_user)

    return {
        "message": "User registered successfully",
        "username": new_user.username,
        "email": new_user.email,
        "role": new_user.role
    }