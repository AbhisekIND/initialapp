from fastapi import APIRouter, Depends, HTTPException
from sqlalchemy.orm import Session

from app.api.deps import get_db
from app.models.user import User
from app.schemas.auth import TokenResponse, UserCreate
from app.services.auth import generate_token, hash_password

router = APIRouter(prefix="/auth", tags=["auth"])


@router.post("/register", response_model=TokenResponse)
def register_user(payload: UserCreate, db: Session = Depends(get_db)) -> TokenResponse:
    existing = db.query(User).filter(User.email == payload.email).first()
    if existing:
        raise HTTPException(status_code=400, detail="Email already registered")

    token = generate_token()
    user = User(email=payload.email, password_hash=hash_password(payload.password), api_token=token)
    db.add(user)
    db.commit()
    db.refresh(user)
    return TokenResponse(api_token=user.api_token)
