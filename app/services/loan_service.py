# app/services/loan_service.py
from sqlalchemy.orm import Session
from datetime import datetime
from fastapi import HTTPException, status
from app.models.loan_model import LoanModel
from app.models.device_model import DeviceModel
from app.models.user_model import UserModel
from app.schemas.loan_schema import LoanCreate

class LoanService:

    @staticmethod
    def create_loan(db: Session, loan_data: LoanCreate):
        # 1. Validar que el usuario exista
        user = db.query(UserModel).filter(UserModel.id == loan_data.user_id).first()
        if not user:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Usuario no encontrado")

        # 2. Validar que el dispositivo exista
        device = db.query(DeviceModel).filter(DeviceModel.id == loan_data.device_id).first()
        if not device:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Dispositivo no encontrado")

        # 3. Validar que esté disponible (Regla de negocio)
        if not device.is_available:
            raise HTTPException(
                status_code=status.HTTP_409_CONFLICT, 
                detail="El dispositivo no está disponible para préstamo"
            )

        # 4. Crear el registro del préstamo
        new_loan = LoanModel(
            user_id=loan_data.user_id,
            device_id=loan_data.device_id,
            status="active"
        )
        
        # 5. Cambiar el estado del dispositivo a NO disponible
        device.is_available = False

        db.add(new_loan)
        db.commit()
        db.refresh(new_loan)
        return new_loan

    @staticmethod
    def return_device(db: Session, loan_id: int):
        # 1. Validar que el préstamo exista
        loan = db.query(LoanModel).filter(LoanModel.id == loan_id).first()
        if not loan:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Préstamo no encontrado")

        # 2. Validar que no se haya devuelto ya
        if loan.status == "returned":
            raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="Este préstamo ya fue devuelto")

        # 3. Registrar retorno
        loan.status = "returned"
        loan.return_date = datetime.utcnow()

        # 4. Liberar el equipo asociado
        device = db.query(DeviceModel).filter(DeviceModel.id == loan.device_id).first()
        if device:
            device.is_available = True

        db.commit()
        db.refresh(loan)
        return loan

    @staticmethod
    def get_loans_with_details(db: Session, status_filter: str = None, device_type: str = None, user_email: str = None):
        # Fase 10: Consulta avanzada aplicando Joins relacionales explícitos
        query = db.query(LoanModel).join(UserModel).join(DeviceModel)

        if status_filter:
            query = query.filter(LoanModel.status == status_filter)
        if device_type:
            query = query.filter(DeviceModel.device_type == device_type)
        if user_email:
            query = query.filter(UserModel.email == user_email)

        results = query.all()
        
        # Formatear la salida para que encaje con LoanDetailResponse de Pydantic
        detailed_loans = []
        for loan in results:
            detailed_loans.append({
                "loan_id": loan.id,
                "status": loan.status,
                "loan_date": loan.loan_date,
                "return_date": loan.return_date,
                "user": loan.user,
                "device": loan.device
            })
        return detailed_loans