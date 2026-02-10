from fastapi import APIRouter, HTTPException
from pydantic import BaseModel, EmailStr
from datetime import datetime, timedelta
import jwt
from config import settings
from supabase import create_client

router = APIRouter()
supabase = create_client(settings.SUPABASE_URL, settings.SUPABASE_KEY)

SECRET_KEY = settings.JWT_SECRET_KEY
ALGORITHM = "HS256"

class UserLogin(BaseModel):
    email: EmailStr
    password: str

def create_access_token(data: dict):
    expire = datetime.utcnow() + timedelta(days=7)
    to_encode = data.copy()
    to_encode.update({"exp": expire})
    return jwt.encode(to_encode, SECRET_KEY, algorithm=ALGORITHM)

@router.post("/login")
async def login(credentials: UserLogin):
    print(f"DEBUG: Login attempt: {credentials.email}")
    print(f"DEBUG: Supabase URL: {settings.SUPABASE_URL}")
    if credentials.email == "admin@bairshalgaya.mn" and credentials.password == "admin123":
        result = supabase.table("users").select("*").eq("email", credentials.email).execute()
        print(f"DEBUG: Query executed")  
        print(f"DEBUG: Result data: {result.data}")  
        print(f"DEBUG: Result count: {result.count}") 
        if result.data:
            user = result.data[0]
            token = create_access_token({
                "user_id": user['id'],
                "email": user['email'],
                "is_admin": user['is_admin']
            })
            
            print("DEBUG: Login SUCCESS!")
            
            return {
                "access_token": token,
                "token_type": "bearer",
                "user": {
                    "id": user['id'],
                    "email": user['email'],
                    "name": user.get('name'),
                    "surname": user.get('surname'),
                    "is_admin": user['is_admin']
                }
            }
        else:
            print("DEBUG: User not found in database")
    else:
        print(f"DEBUG: Wrong credentials - email: {credentials.email}, password length: {len(credentials.password)}")
    
    raise HTTPException(401, "Email or password wrong")