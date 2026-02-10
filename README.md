<<<<<<< HEAD
\# БайрШалгая



Үл хөдлөх хөрөнгийн баталгаажуулалт систем



\## Тухай



БайрШалгая нь Монгол дахь үл хөдлөх хөрөнгийн луйврын эсрэг систем юм. Худалдан авагч нар өмнө нь эзэмшигч, гэрээний мэдээллийг шалгаж, аюулгүй худалдан авах боломжтой.



\## Технологи



\- \*\*Backend:\*\* FastAPI (Python)

\- \*\*Database:\*\* Supabase (PostgreSQL)

\- \*\*Frontend:\*\* HTML/CSS/JavaScript

\- \*\*Authentication:\*\* JWT



\## Суулгах заавар



\### Backend

```bash

cd backend

python -m venv venv

venv\\Scripts\\activate  # Windows

pip install -r requirements.txt



\# .env файл тохируулах

cp .env.example .env

\# SUPABASE\_URL болон SUPABASE\_KEY оруулах



python main.py

```



\### Frontend

```bash

cd frontend

python -m http.server 5500

```



\### Database Migration



Supabase SQL Editor дээр `database/migration.sql` ажиллуулах



\## Хэрэглэх



1\. Backend: http://localhost:8000

2\. Frontend: http://localhost:5500/login.html

3\. API Docs: http://localhost:8000/docs



\*\*Test бүртгэл:\*\*

\- Email: admin@bairshalgaya.mn

\- Password: admin123



\## License



MIT License © 2024 БайрШалгая

=======
# bairshalgay
>>>>>>> e5a749e509a9efbbfde06d210e0ff514af53e2d9
