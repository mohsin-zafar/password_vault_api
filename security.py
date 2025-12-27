from cryptography.fernet import Fernet
import os

# Generate a key (in production, load from environment variable)
KEY_FILE = "secret.key"


def load_or_create_key():
    if os.path.exists(KEY_FILE):
        with open(KEY_FILE, "rb") as key_file:
            return key_file.read()
    else:
        key = Fernet.generate_key()
        with open(KEY_FILE, "wb") as key_file:
            key_file.write(key)
        return key


ENCRYPTION_KEY = load_or_create_key()
cipher = Fernet(ENCRYPTION_KEY)


def encrypt_password(password: str) -> str:
    """Encrypt password using Fernet"""
    return cipher.encrypt(password.encode()).decode()


def decrypt_password(encrypted_password: str) -> str:
    """Decrypt password using Fernet"""
    return cipher.decrypt(encrypted_password.encode()).decode()
