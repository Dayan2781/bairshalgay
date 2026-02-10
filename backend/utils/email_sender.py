"""
Email илгээх utility
Gmail SMTP ашиглана
"""

import smtplib
from email.mime.text import MIMEText
from email.mime.multipart import MIMEMultipart
import random
import string
from typing import Optional
from config import settings


def generate_otp(length: int = 6) -> str:
    """
    Тоон OTP код үүсгэх
    
    Args:
        length: Кодын урт (default: 6)
    
    Returns:
        Тоон код (жишээ: "123456")
    """
    return ''.join(random.choices(string.digits, k=length))


async def send_email(
    to_email: str,
    subject: str,
    html_body: str,
    from_name: str = "БайрШалгая"
) -> bool:
    """
    HTML имэйл илгээх
    
    Args:
        to_email: Хүлээн авагчийн имэйл
        subject: Имэйлийн гарчиг
        html_body: HTML агуулга
        from_name: Илгээгчийн нэр
    
    Returns:
        True - амжилттай, False - алдаа гарсан
    """
    if not settings.EMAIL_USER or not settings.EMAIL_PASSWORD:
        print("⚠️  Email тохиргоо дутуу байна (.env шалгана уу)")
        return False
    
    try:
        message = MIMEMultipart("alternative")
        message["From"] = f"{from_name} <{settings.EMAIL_USER}>"
        message["To"] = to_email
        message["Subject"] = subject
        
        # HTML хэсэг нэмэх
        html_part = MIMEText(html_body, "html", "utf-8")
        message.attach(html_part)
        
        # SMTP холболт
        with smtplib.SMTP_SSL(settings.EMAIL_HOST, settings.EMAIL_PORT) as server:
            server.login(settings.EMAIL_USER, settings.EMAIL_PASSWORD)
            server.send_message(message)
        
        print(f"✓ Email амжилттай илгээлээ: {to_email}")
        return True
        
    except Exception as e:
        print(f"✗ Email илгээхэд алдаа: {e}")
        return False


async def send_verification_email(email: str, code: str) -> bool:
    """
    Баталгаажуулах код илгээх
    
    Args:
        email: Хүлээн авагчийн имэйл
        code: Баталгаажуулах код
    
    Returns:
        Амжилттай эсэх
    """
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <style>
            body {{
                font-family: Arial, sans-serif;
                background-color: #f4f4f4;
                margin: 0;
                padding: 0;
            }}
            .container {{
                max-width: 600px;
                margin: 40px auto;
                background: white;
                border-radius: 8px;
                overflow: hidden;
                box-shadow: 0 2px 8px rgba(0,0,0,0.1);
            }}
            .header {{
                background: linear-gradient(135deg, #4CAF50 0%, #45a049 100%);
                padding: 30px;
                text-align: center;
                color: white;
            }}
            .content {{
                padding: 40px 30px;
                text-align: center;
            }}
            .code {{
                background: #f5f5f5;
                padding: 20px;
                font-size: 36px;
                font-weight: bold;
                letter-spacing: 8px;
                color: #4CAF50;
                border-radius: 8px;
                margin: 30px 0;
                font-family: 'Courier New', monospace;
            }}
            .footer {{
                background: #f9f9f9;
                padding: 20px;
                text-align: center;
                color: #666;
                font-size: 12px;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1 style="margin: 0;">БайрШалгая</h1>
                <p style="margin: 10px 0 0 0;">Үл хөдлөх хөрөнгийн баталгаажуулалт</p>
            </div>
            <div class="content">
                <h2>Бүртгэл баталгаажуулалт</h2>
                <p>Сайн байна уу,</p>
                <p>Таны баталгаажуулах код:</p>
                <div class="code">{code}</div>
                <p style="color: #666;">Энэ код <strong>10 минут</strong>ын дараа хүчингүй болно.</p>
                <p style="color: #999; font-size: 14px; margin-top: 30px;">
                    Хэрэв та бүртгүүлээгүй бол энэ имэйлийг үл хэрэгсээрэй.
                </p>
            </div>
            <div class="footer">
                © 2024 БайрШалгая. Бүх эрх хуулиар хамгаалагдсан.
            </div>
        </div>
    </body>
    </html>
    """
    
    return await send_email(
        to_email=email,
        subject="БайрШалгая - Баталгаажуулах код",
        html_body=html
    )


async def send_password_reset_email(email: str, reset_url: str) -> bool:
    """
    Нууц үг сэргээх имэйл илгээх
    
    Args:
        email: Хүлээн авагчийн имэйл
        reset_url: Нууц үг солих холбоос
    
    Returns:
        Амжилттай эсэх
    """
    html = f"""
    <!DOCTYPE html>
    <html>
    <head>
        <meta charset="UTF-8">
        <style>
            body {{
                font-family: Arial, sans-serif;
                background-color: #f4f4f4;
                margin: 0;
                padding: 0;
            }}
            .container {{
                max-width: 600px;
                margin: 40px auto;
                background: white;
                border-radius: 8px;
                overflow: hidden;
                box-shadow: 0 2px 8px rgba(0,0,0,0.1);
            }}
            .header {{
                background: linear-gradient(135deg, #4CAF50 0%, #45a049 100%);
                padding: 30px;
                text-align: center;
                color: white;
            }}
            .content {{
                padding: 40px 30px;
            }}
            .button {{
                display: inline-block;
                padding: 14px 28px;
                background: #4CAF50;
                color: white;
                text-decoration: none;
                border-radius: 6px;
                font-weight: bold;
                margin: 20px 0;
            }}
            .footer {{
                background: #f9f9f9;
                padding: 20px;
                text-align: center;
                color: #666;
                font-size: 12px;
            }}
        </style>
    </head>
    <body>
        <div class="container">
            <div class="header">
                <h1 style="margin: 0;">БайрШалгая</h1>
                <p style="margin: 10px 0 0 0;">Нууц үг сэргээх</p>
            </div>
            <div class="content">
                <h2>Нууц үг сэргээх хүсэлт</h2>
                <p>Сайн байна уу,</p>
                <p>Та нууц үгээ сэргээх хүсэлт илгээсэн байна. Доорх товч дарж шинэ нууц үг үүсгэнэ үү:</p>
                <div style="text-align: center;">
                    <a href="{reset_url}" class="button">Нууц үг сэргээх</a>
                </div>
                <p style="color: #666; margin-top: 30px;">
                    Энэ холбоос <strong>15 минут</strong>ын дараа хүчингүй болно.
                </p>
                <p style="color: #999; font-size: 14px; margin-top: 20px;">
                    Хэрэв та энэ хүсэлт илгээгээгүй бол энэ имэйлийг үл хэрэгсээрэй.
                </p>
            </div>
            <div class="footer">
                © 2024 БайрШалгая. Бүх эрх хуулиар хамгаалагдсан.
            </div>
        </div>
    </body>
    </html>
    """
    
    return await send_email(
        to_email=email,
        subject="БайрШалгая - Нууц үг сэргээх",
        html_body=html
    )
