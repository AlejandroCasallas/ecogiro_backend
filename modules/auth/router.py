# modules/auth/router.py
# -*- coding: utf-8 -*-
from fastapi import APIRouter, HTTPException, Depends
from sqlalchemy.orm import Session

from core.db import SessionLocal
from modules.auth.models import LoginRequest, LoginResponse
from modules.auth.db import db_login_user


router = APIRouter(prefix="/auth", tags=["Autenticación"])


def get_db() -> Session:
    db = SessionLocal()
    try:
        yield db
    finally:
        db.close()


@router.post("/login", response_model=LoginResponse)
def login(data: LoginRequest, db: Session = Depends(get_db)):
    """Endpoint de login que retorna rol e id del usuario"""
    user = db_login_user(db, data.email, data.password)
    if not user:
        raise HTTPException(status_code=401, detail="Credenciales inválidas")
    return LoginResponse(
        user_id=user["user_id"],
        rol=user["rol"],
        nombres=user["nombres"],
        apellidos=user["apellidos"],
        telefono=user["telefono"],
        puntos_acumulados=user["puntos_acumulados"],
        nivel_gamificacion=user["nivel_gamificacion"],
    )

