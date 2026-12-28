from sqlalchemy import select
from sqlalchemy.exc import IntegrityError
from sqlalchemy.orm import Session

from app.core.security import (
    hash_password,
    verify_password,
    create_access_token,
)
from app.models import User
from app.schemas.auth import UserRegister, UserLogin


def register_user(db: Session, user_data: UserRegister) -> User:
    normalized_email = user_data.email.strip().lower()

    existing_user = db.scalar(
        select(User).where(User.email == normalized_email)
    )

    if existing_user:
        raise ValueError("An account with this email already exists.")

    new_user = User(
        full_name=user_data.full_name,
        email=normalized_email,
        hashed_password=hash_password(user_data.password),
    )

    try:
        db.add(new_user)
        db.commit()

    except IntegrityError:
        db.rollback()
        raise ValueError("An account with this email already exists.")

    except Exception:
        db.rollback()
        raise

    db.refresh(new_user)

    return new_user


def login_user(db: Session, user_data: UserLogin) -> str:
    normalized_email = user_data.email.strip().lower()

    user = db.scalar(
        select(User).where(User.email == normalized_email)
    )

    if user is None or not verify_password(
        user_data.password,
        user.hashed_password,
    ):
        raise ValueError("Invalid email or password.")

    if not user.is_active:
        raise ValueError("This account is inactive.")

    access_token = create_access_token(
        subject=str(user.id)
    )

    return access_token