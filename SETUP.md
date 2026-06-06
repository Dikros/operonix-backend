# Operonix IT Company — Django Back-end Setup Walkthrough

This directory holds the complete, enterprise-grade Django REST Framework (DRF) backend. It connects to PostgreSQL or SQLite databases and exposes endpoints for products filtering, tech blog feeds, contact requests, and JWT authentications with Google Sign-In support.

## 📁 File Structure

```text
/django_backend
  ├── requirements.txt         # Python dependencies
  ├── manage.py                # Django executive script
  ├── SETUP.md                 # Setup walkthrough instructions
  ├── operonix_backend/
  │     ├── __init__.py
  │     ├── settings.py        # Settings configuration (simple-jwt, CORS)
  │     ├── urls.py            # Main, root url routes redirection
  │     └── wsgi.py
  └── api/
        ├── __init__.py
        ├── apps.py
        ├── models.py          # PostgreSQL / SQLite DB schemas (Product, BlogPost, etc)
        ├── serializers.py     # Translatable object serializers (RU, UZ, EN translation)
        ├── admin.py           # Register administrative interfaces
        ├── views.py           # REST views (Token generators, Search/Filter algorithms)
        └── urls.py            # Local rest-api sub-path bindings
```

## 🛠️ Step-by-Step Installation Instructions

To setup the environment on your local system or production server (e.g. Ubuntu, Cloud VPS):

### 1. Configure Python Virtual Environment
Navigate to the root and create a safe sandbox workspace:
```bash
cd django_backend
python3 -m venv venv
source venv/bin/activate  # On Windows use: venv\Scripts\activate
```

### 2. Install Dependencies
Run python installations:
```bash
pip install --upgrade pip
pip install -r requirements.txt
```

### 3. Setup PostgreSQL Database (Optional)
By default, the settings file falls back onto flat **SQLite 3** (`db.sqlite3`) for immediate instant testing. To transition onto enterprise **PostgreSQL**:
1. Create a raw PG Database named `operonix_db`.
2. Add environment variables to specify connectivity credentials:
```bash
export DATABASE_URL="postgresql://postgres_user:secure_password@localhost:5432/operonix_db"
```
3. Update `DATABASES` dictionary configuration nested inside `operonix_backend/settings.py` if custom port overrides are required.

### 4. Apply Database Migrations
Construct and run database tables inside your target database node:
```python
python manage.py makemigrations
python manage.py migrate
```

### 5. Create Administrative Superuser
Build credentials so you can access the powerful built-in Django Admin dashboard panel:
```bash
python manage.py createsuperuser
# Specify admin email, representative name and secure password
```

### 6. Start Development Server
Initiate server execution on your local node:
```bash
python manage.py runserver 8000
```
- Rest API endpoints route automatically under: `http://127.0.0.1:8000/api/`
- Management layout accessible under: `http://127.0.0.1:8000/admin/`

---

## 🔐 Google Social OAuth & JWT Token Details

### Simple-JWT Configuration
Tokens are issued on successful `/api/auth/login/` validations and sign-ons:
- **Access tokens** are valid for **24 Hours**.
- **Refresh tokens** are valid for **7 Days** (rotating automatic issue pipelines).
- Include bearer authentication headers in frontend API actions:
```http
Authorization: Bearer <your_access_token>
```

### Google Sign-In Setup Guide
To integrate real-world Google Sign-In:
1. Navigate to your [Google Cloud Console (Credentials section)](https://console.cloud.google.com/).
2. Create an **OAuth 2.0 Client ID** as a web application.
3. Configure redirect authorized URIs:
   - Authorized JavaScript origins: `http://localhost:3000` (React)
   - Authorized redirect URIs: `http://localhost:8000/accounts/google/login/callback/`
4. Register the created Client ID & Secret key inside Django administration panels under: **http://127.0.0.1:8000/admin/socialaccount/socialapp/**.
