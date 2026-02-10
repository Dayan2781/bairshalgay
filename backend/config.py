"""
БайрШалгая - Тохиргооны файл
.env файлаас тохиргоог уншиж, валидаци хийнэ
"""

import os
from dotenv import load_dotenv
from pathlib import Path

# .env файл ачаалах
env_path = Path('.') / '.env'
load_dotenv(dotenv_path=env_path)

class Settings:
    """Application тохиргоо"""
    
    # Supabase
    SUPABASE_URL: str = os.getenv('SUPABASE_URL', '')
    SUPABASE_KEY: str = os.getenv('SUPABASE_KEY', '')
    
    # JWT
    JWT_SECRET_KEY: str = os.getenv('JWT_SECRET_KEY', '')
    JWT_ALGORITHM: str = os.getenv('JWT_ALGORITHM', 'HS256')
    JWT_EXPIRE_DAYS: int = int(os.getenv('JWT_EXPIRE_DAYS', '7'))
    
    # Email (Gmail SMTP)
    EMAIL_HOST: str = os.getenv('EMAIL_HOST', 'smtp.gmail.com')
    EMAIL_PORT: int = int(os.getenv('EMAIL_PORT', '465'))
    EMAIL_USER: str = os.getenv('EMAIL_USER', '')
    EMAIL_PASSWORD: str = os.getenv('EMAIL_PASSWORD', '')
    
    # CORS
    ALLOWED_ORIGINS: list = os.getenv(
        'ALLOWED_ORIGINS', 
        'http://localhost:3000'
    ).split(',')
    
    # API
    API_PORT: int = int(os.getenv('API_PORT', '8000'))
    DEBUG: bool = os.getenv('DEBUG', 'False').lower() == 'true'
    
    def validate(self):
        """Заавал шаардлагатай тохиргоонуудыг шалгах"""
        errors = []
        
        if not self.SUPABASE_URL:
            errors.append("SUPABASE_URL тохируулаагүй байна")
        if not self.SUPABASE_KEY:
            errors.append("SUPABASE_KEY тохируулаагүй байна")
        if not self.JWT_SECRET_KEY:
            errors.append("JWT_SECRET_KEY тохируулаагүй байна")
        
        if errors:
            raise ValueError(
                "Тохиргооны алдаа:\n" + "\n".join(f"  - {e}" for e in errors)
            )
        
        return True

# Global settings instance
settings = Settings()

# Эхлэхдээ валидаци хийх
try:
    settings.validate()
except ValueError as e:
    print(f"⚠️  {e}")
    print("\n💡 .env файлаа шалгаж, зөв утгуудыг оруулна уу!")
