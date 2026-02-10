# БайрШалгая Backend API

Үл хөдлөх хөрөнгийн баталгаажуулалт систем

## 📋 Тохиргоо

### 1. Virtual Environment үүсгэх

```bash
# Windows
python -m venv venv
venv\Scripts\activate

# Mac/Linux
python3 -m venv venv
source venv/bin/activate
```

### 2. Dependencies суулгах

```bash
pip install -r requirements.txt
```

### 3. .env файл тохируулах

`.env.example` файлыг `.env` болгон хуулж, дараах утгуудыг бөглө:

#### Supabase тохиргоо
1. https://supabase.com руу орох
2. Төсөл үүсгэх эсвэл одоогийнхоо нээх
3. Settings → API хэсгээс авах:
   - `SUPABASE_URL`: Project URL
   - `SUPABASE_KEY`: anon/public key

#### Gmail SMTP тохиргоо
1. Gmail руу орох
2. Google Account → Security
3. "2-Step Verification" идэвхжүүлэх
4. "App passwords" үүсгэх
5. App password-г `EMAIL_PASSWORD`-д оруулах

#### JWT Secret Key
Эхний `.env` файлд автоматаар үүссэн байна. Хэрэв солих бол:

```bash
python -c "import secrets; print(secrets.token_urlsafe(64))"
```

### 4. Database Migration

Supabase Dashboard → SQL Editor дээр `migration.sql` ажиллуулах

### 5. Server ажиллуулах

```bash
# Development mode (auto-reload)
python main.py

# Production mode
uvicorn main:app --host 0.0.0.0 --port 8000
```

Server: http://localhost:8000
API Docs: http://localhost:8000/docs

## 🔑 API Endpoints

### Authentication

| Method | Endpoint | Тайлбар |
|--------|----------|---------|
| POST | `/api/auth/register` | Бүртгүүлэх |
| POST | `/api/auth/verify/email` | Email баталгаажуулах |
| POST | `/api/auth/login` | Нэвтрэх |
| GET | `/api/auth/me` | Хэрэглэгчийн мэдээлэл |
| POST | `/api/auth/password/forgot` | Нууц үг мартсан |
| POST | `/api/auth/password/reset` | Нууц үг солих |

## 📁 Төслийн бүтэц

```
backend/
├── main.py                 # FastAPI application
├── config.py              # Тохиргоо удирдлага
├── .env                   # Environment variables (Git-д оруулахгүй!)
├── .env.example           # Environment загвар
├── requirements.txt       # Python dependencies
│
├── routers/
│   ├── __init__.py
│   └── auth.py           # Authentication router
│
└── utils/
    ├── __init__.py
    ├── jwt_handler.py    # JWT токен удирдлага
    ├── email_sender.py   # Email илгээх
    └── token_generator.py # Token үүсгэгч
```

## 🧪 Тест хийх

### Postman эсвэл cURL:

```bash
# Бүртгүүлэх
curl -X POST http://localhost:8000/api/auth/register \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "phone": "99999999",
    "password": "password123",
    "surname": "Дорж",
    "name": "Бат"
  }'

# Нэвтрэх
curl -X POST http://localhost:8000/api/auth/login \
  -H "Content-Type: application/json" \
  -d '{
    "email": "test@example.com",
    "password": "password123"
  }'
```

### Браузер:
http://localhost:8000/docs - Swagger UI ашиглах

## ⚙️ Асуудал шийдэх

### Email илгээхэд алдаа
- Gmail App Password зөв эсэхийг шалгах
- 2-Step Verification идэвхтэй эсэхийг шалгах
- Less secure app access-г идэвхжүүлэх

### Database холбогдохгүй байна
- `SUPABASE_URL` болон `SUPABASE_KEY` зөв эсэхийг шалгах
- Supabase төсөл идэвхтэй эсэхийг шалгах

### JWT алдаа
- `JWT_SECRET_KEY` тохируулсан эсэхийг шалгах
- Token хугацаа дуусаагүй эсэхийг шалгах

## 📝 License

MIT License - БайрШалгая © 2024
