# app/routes/loan_routes.py
from fastapi import APIRouter, Depends, status, Query
from sqlalchemy.orm import Session
from typing import List, Optional

from app.schemas.loan_schema import LoanCreate, LoanResponse, LoanDetailResponse
from app.services.loan_service import LoanService
from app.dependencies.database_dependency import get_db

router = APIRouter(
    prefix="/loans",
    tags=["Loans"]
)

@router.post("/", response_model=LoanResponse, status_code=status.HTTP_201_CREATED, summary="Registrar un nuevo préstamo")
def create_loan(loan: LoanCreate, db: Session = Depends(get_db)):
    return LoanService.create_loan(db, loan)

@router.patch("/{loan_id}/return", response_model=LoanResponse, status_code=status.HTTP_200_OK, summary="Devolver un dispositivo prestado")
def return_device(loan_id: int, db: Session = Depends(get_db)):
    return LoanService.return_device(db, loan_id)

@router.get("/details", response_model=List[LoanDetailResponse], status_code=status.HTTP_200_OK, summary="Listar préstamos con información de usuarios y dispositivos (Joins)")
def get_loans_details(
    status: Optional[str] = Query(None, description="Filtrar por estado (active, returned, overdue)"),
    device_type: Optional[str] = Query(None, description="Filtrar por tipo de dispositivo"),
    user_email: Optional[str] = Query(None, description="Filtrar por correo electrónico del usuario"),
    db: Session = Depends(get_db)
):
    return LoanService.get_loans_with_details(db, status, device_type, user_email)