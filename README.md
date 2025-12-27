# Password Vault API

A simple and secure password vault API built with **FastAPI** and **SQLAlchemy**.

## 📁 Folder Structure

```
password_vault_api/
├── main.py              # FastAPI app entry point
├── database.py          # SQLAlchemy database setup
├── models.py            # Database models (PasswordEntry table)
├── schemas.py           # Pydantic request/response schemas
├── security.py          # Encryption/decryption functions
├── routes.py            # API endpoints (CRUD operations)
├── requirements.txt     # Python dependencies
└── README.md            # This file
```

## 📝 File Descriptions

### **main.py** - Application Entry Point
- Creates FastAPI app instance
- Creates database tables on startup
- Adds CORS middleware
- Includes routes
- Provides `/` welcome endpoint and `/health` health check

### **database.py** - Database Configuration
- Sets up SQLite connection (`password_vault.db`)
- Creates SQLAlchemy engine and session factory
- Provides `get_db()` dependency for routes

### **models.py** - Database Model
- Defines `PasswordEntry` table with columns:
  - `id` - Primary key
  - `service_name` - Service name (unique)
  - `username` - Username/login
  - `encrypted_password` - Encrypted password
  - `email` - Optional email
  - `created_at` - Creation timestamp
  - `updated_at` - Update timestamp

### **schemas.py** - Data Validation
- `PasswordCreate` - For creating new entries
- `PasswordUpdate` - For updating entries
- `PasswordResponse` - For returning data with decrypted password

### **security.py** - Encryption
- `encrypt_password()` - Encrypts password using Fernet
- `decrypt_password()` - Decrypts password using Fernet
- Auto-generates `secret.key` file (encryption key)

### **routes.py** - API Endpoints
- `POST /passwords/` - Create password entry
- `GET /passwords/` - List all entries (no passwords)
- `GET /passwords/{id}` - Get specific entry with decrypted password
- `PUT /passwords/{id}` - Update password entry
- `DELETE /passwords/{id}` - Delete password entry

### **requirements.txt** - Dependencies
- fastapi - Web framework
- uvicorn - ASGI server
- sqlalchemy - Database ORM
- cryptography - Encryption
- pydantic - Data validation

## ⚙️ Installation

```bash
# Create virtual environment
python -m venv venv

# Activate (Windows)
venv\Scripts\activate

# Install dependencies
pip install -r requirements.txt
```

## ▶️ Run the Application

```bash
uvicorn main:app --reload
```

Access at:
- **API**: http://localhost:8000
- **Swagger UI**: http://localhost:8000/docs
- **Health Check**: http://localhost:8000/health

## 🔌 API Endpoints

### Create Password
```bash
POST /passwords/
{
  "service_name": "Gmail",
  "username": "user@gmail.com",
  "password": "secure_password",
  "email": "user@gmail.com"
}
```

### List All Passwords
```bash
GET /passwords/
# Returns metadata only (no passwords)
```

### Get Specific Password
```bash
GET /passwords/1
# Returns decrypted password
```

### Update Password
```bash
PUT /passwords/1
{
  "password": "new_password"
}
```

### Delete Password
```bash
DELETE /passwords/1
```

## 🔐 Security

- Passwords encrypted with **Fernet** (symmetric encryption)
- Encryption key stored in `secret.key`
- List endpoint returns metadata only
- Passwords decrypted only on individual retrieval
- **⚠️ Don't commit `secret.key` to git**

## 💻 Example Usage

```python
import requests

BASE_URL = "http://localhost:8000"

# Create
response = requests.post(
    f"{BASE_URL}/passwords/",
    json={
        "service_name": "GitHub",
        "username": "user",
        "password": "pass"
    }
)

# Get all
response = requests.get(f"{BASE_URL}/passwords/")

# Get one with decrypted password
response = requests.get(f"{BASE_URL}/passwords/1")

# Update
response = requests.put(
    f"{BASE_URL}/passwords/1",
    json={"password": "newpass"}
)

# Delete
response = requests.delete(f"{BASE_URL}/passwords/1")
```

## 🗄️ Database

- Uses SQLite (`password_vault.db`)
- Auto-created on startup
- One table: `password_entries`
- Passwords stored encrypted

## 📚 Tech Stack

- **Framework**: FastAPI
- **Database**: SQLAlchemy + SQLite
- **Encryption**: Fernet
- **Server**: Uvicorn
- **Validation**: Pydantic
