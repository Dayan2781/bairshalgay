"""
JWT Token удирдлага
"""

from datetime import datetime, timedelta
from typing import Optional, Dict
import jwt
from fastapi import HTTPException, Header
from config import settings


def create_access_token(data: dict, expires_delta: Optional[timedelta] = None) -> str:
    """
    JWT токен үүсгэх
    
    Args:
        data: Токенд хадгалах өгөгдөл (user_id, email, is_admin)
        expires_delta: Хүчинтэй байх хугацаа
    
    Returns:
        JWT токен string
    """
    to_encode = data.copy()
    
    if expires_delta:
        expire = datetime.utcnow() + expires_delta
    else:
        expire = datetime.utcnow() + timedelta(days=settings.JWT_EXPIRE_DAYS)
    
    to_encode.update({"exp": expire, "iat": datetime.utcnow()})
    
    encoded_jwt = jwt.encode(
        to_encode,
        settings.JWT_SECRET_KEY,
        algorithm=settings.JWT_ALGORITHM
    )
    
    return encoded_jwt


def decode_token(token: str) -> Dict:
    """
    JWT токен задлах
    
    Args:
        token: JWT токен string
    
    Returns:
        Токеноос задласан өгөгдөл
    
    Raises:
        HTTPException: Токен буруу эсвэл хүчингүй бол
    """
    try:
        payload = jwt.decode(
            token,
            settings.JWT_SECRET_KEY,
            algorithms=[settings.JWT_ALGORITHM]
        )
        return payload
        
    except jwt.ExpiredSignatureError:
        raise HTTPException(
            status_code=401,
            detail="Токены хугацаа дууссан байна"
        )
    except jwt.InvalidTokenError:
        raise HTTPException(
            status_code=401,
            detail="Буруу токен байна"
        )


def verify_token(authorization: Optional[str] = Header(None)) -> Dict:
    """
    HTTP Header-ээс токен шалгах (Dependency injection-д ашиглах)
    
    Args:
        authorization: Authorization header ("Bearer <token>")
    
    Returns:
        User мэдээлэл
    
    Raises:
        HTTPException: Токен байхгүй эсвэл буруу бол
    """
    if not authorization:
        raise HTTPException(
            status_code=401,
            detail="Authorization header байхгүй байна"
        )
    
    try:
        scheme, token = authorization.split()
        if scheme.lower() != 'bearer':
            raise HTTPException(
                status_code=401,
                detail="Токен Bearer схемтэй байх ёстой"
            )
    except ValueError:
        raise HTTPException(
            status_code=401,
            detail="Authorization header буруу форматтай байна"
        )
    
    return decode_token(token)


def verify_admin(authorization: Optional[str] = Header(None)) -> Dict:
    """
    Admin эрх шалгах
    
    Args:
        authorization: Authorization header
    
    Returns:
        Admin мэдээлэл
    
    Raises:
        HTTPException: Admin биш бол
    """
    user = verify_token(authorization)
    
    if not user.get('is_admin', False):
        raise HTTPException(
            status_code=403,
            detail="Зөвхөн admin хандах боломжтой"
        )
    
    return user
