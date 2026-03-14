# FreelanceMarket — Django MVT

Mini Upwork platformasi. Mijozlar loyiha joylashtiradi, freelancerlar taklif yuboradi.

## Ishga tushirish (Windows)

```bash
# 1. Virtual muhit
python -m venv venv
venv\Scripts\activate

# 2. Kutubxonalar
pip install -r requirements.txt

# 3. Migrations
python manage.py makemigrations users
python manage.py makemigrations projects
python manage.py makemigrations bids
python manage.py makemigrations contracts
python manage.py makemigrations reviews
python manage.py migrate

# 4. Test ma'lumotlar
python manage.py seed

# 5. Serverni ishga tushirish
python manage.py runserver
```

## Ishga tushirish (Mac/Linux)

```bash
python3 -m venv venv
source venv/bin/activate
pip install -r requirements.txt
python manage.py makemigrations users projects bids contracts reviews
python manage.py migrate
python manage.py seed
python manage.py runserver
```

## URL: http://127.0.0.1:8000/

## Test foydalanuvchilar

| Username      | Parol         | Rol        |
|---------------|---------------|------------|
| client1       | client123     | Mijoz      |
| client2       | client123     | Mijoz      |
| freelancer1   | freelancer123 | Freelancer |
| freelancer2   | freelancer123 | Freelancer |
| freelancer3   | freelancer123 | Freelancer |

## Admin panel
```bash
python manage.py createsuperuser
# http://127.0.0.1:8000/admin/
```

## Xususiyatlar
- 3 usulda login: username / email / telefon
- Parol tiklash: email (terminalda) yoki telefon (terminalda SMS simulation)
- Loyiha CRUD + qidiruv + filter + pagination
- Bid yuborish (1 ta per loyiha cheklovi)
- Bid qabul qilganda contract avtomatik yaratiladi
- Loyiha tugagach mijoz freelancerga baho beradi (1-5 yulduz)
- Dark theme dizayn
