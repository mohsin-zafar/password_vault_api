from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.orm import Session
from database import get_db
from models import PasswordEntry
from schemas import PasswordCreate, PasswordUpdate, PasswordResponse
from security import encrypt_password, decrypt_password

router = APIRouter(prefix="/passwords", tags=["passwords"])


@router.post("/", response_model=PasswordResponse, status_code=status.HTTP_201_CREATED)
def create_password(password: PasswordCreate, db: Session = Depends(get_db)):
    """Create a new password entry"""
    existing = db.query(PasswordEntry).filter(
        PasswordEntry.service_name == password.service_name
    ).first()
    
    if existing:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail=f"Password entry for '{password.service_name}' already exists"
        )
    
    encrypted_pwd = encrypt_password(password.password)
    db_password = PasswordEntry(
        service_name=password.service_name,
        username=password.username,
        encrypted_password=encrypted_pwd,
        email=password.email
    )
    db.add(db_password)
    db.commit()
    db.refresh(db_password)
    
    # Return with decrypted password for response
    return PasswordResponse(
        id=db_password.id,
        service_name=db_password.service_name,
        username=db_password.username,
        password=decrypt_password(db_password.encrypted_password),
        email=db_password.email,
        created_at=db_password.created_at,
        updated_at=db_password.updated_at
    )


@router.get("/{password_id}", response_model=PasswordResponse)
def get_password(password_id: int, db: Session = Depends(get_db)):
    """Get a specific password entry"""
    db_password = db.query(PasswordEntry).filter(
        PasswordEntry.id == password_id
    ).first()
    
    if not db_password:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Password entry not found"
        )
    
    return PasswordResponse(
        id=db_password.id,
        service_name=db_password.service_name,
        username=db_password.username,
        password=decrypt_password(db_password.encrypted_password),
        email=db_password.email,
        created_at=db_password.created_at,
        updated_at=db_password.updated_at
    )


@router.get("/")
def list_passwords(db: Session = Depends(get_db)):
    """List all password entries (without decrypted passwords for security)"""
    entries = db.query(PasswordEntry).all()
    return [
        {
            "id": entry.id,
            "service_name": entry.service_name,
            "username": entry.username,
            "email": entry.email,
            "created_at": entry.created_at,
            "updated_at": entry.updated_at
        }
        for entry in entries
    ]


@router.put("/{password_id}", response_model=PasswordResponse)
def update_password(password_id: int, password: PasswordUpdate, db: Session = Depends(get_db)):
    """Update a password entry"""
    db_password = db.query(PasswordEntry).filter(
        PasswordEntry.id == password_id
    ).first()
    
    if not db_password:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Password entry not found"
        )
    
    if password.username:
        db_password.username = password.username
    if password.password:
        db_password.encrypted_password = encrypt_password(password.password)
    if password.email:
        db_password.email = password.email
    
    db.commit()
    db.refresh(db_password)
    
    return PasswordResponse(
        id=db_password.id,
        service_name=db_password.service_name,
        username=db_password.username,
        password=decrypt_password(db_password.encrypted_password),
        email=db_password.email,
        created_at=db_password.created_at,
        updated_at=db_password.updated_at
    )


@router.delete("/{password_id}", status_code=status.HTTP_204_NO_CONTENT)
def delete_password(password_id: int, db: Session = Depends(get_db)):
    """Delete a password entry"""
    db_password = db.query(PasswordEntry).filter(
        PasswordEntry.id == password_id
    ).first()
    
    if not db_password:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Password entry not found"
        )
    
    db.delete(db_password)
    db.commit()
    return None
