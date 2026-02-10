"""
Token generator utility
Password reset болон verification token-д ашиглана
"""

import secrets
import hashlib


def generate_reset_token() -> str:
    """
    Аюулгүй reset token үүсгэх
    
    Returns:
        URL-safe токен (32 байт)
    """
    return secrets.token_urlsafe(32)


def hash_token(token: str) -> str:
    """
    Token-г hash хийх (database-д хадгалахын тулд)
    
    Args:
        token: Эх токен
    
    Returns:
        SHA-256 hash
    """
    return hashlib.sha256(token.encode()).hexdigest()


def verify_token_hash(token: str, token_hash: str) -> bool:
    """
    Token ба hash тохирч байгаа эсэхийг шалгах
    
    Args:
        token: Эх токен
        token_hash: Database-аас авсан hash
    
    Returns:
        Тохирч байвал True
    """
    return hash_token(token) == token_hash
