# app/services/device_service.py
from sqlalchemy.orm import Session
from sqlalchemy import or_
from app.models.device_model import DeviceModel
from app.schemas.device_schema import DeviceCreate, DeviceUpdate
from fastapi import HTTPException, status

class DeviceService:

    @staticmethod
    def get_all(db: Session, device_type: str = None, is_available: bool = None, brand: str = None, search: str = None):
        query = db.query(DeviceModel)
        
        # Filtros específicos
        if device_type:
            query = query.filter(DeviceModel.device_type == device_type)
        if is_available is not None:
            query = query.filter(DeviceModel.is_available == is_available)
        if brand:
            query = query.filter(DeviceModel.brand.ilike(f"%{brand}%"))
            
        # Filtro de búsqueda general (Fase 8: search)
        if search:
            query = query.filter(
                or_(
                    DeviceModel.name.ilike(f"%{search}%"),
                    DeviceModel.serial_number.ilike(f"%{search}%")
                )
            )
        return query.all()

    @staticmethod
    def get_by_id(db: Session, device_id: int):
        device = db.query(DeviceModel).filter(DeviceModel.id == device_id).first()
        if not device:
            raise HTTPException(status_code=status.HTTP_404_NOT_FOUND, detail="Dispositivo no encontrado")
        return device

    @staticmethod
    def create(db: Session, device_data: DeviceCreate):
        # Fase 11: Validar número de serie duplicado (Regla de negocio)
        existing = db.query(DeviceModel).filter(DeviceModel.serial_number == device_data.serial_number).first()
        if existing:
            raise HTTPException(
                status_code=status.HTTP_400_BAD_REQUEST, 
                detail="El número de serie ya está registrado"
            )
        
        new_device = DeviceModel(
            name=device_data.name,
            serial_number=device_data.serial_number,
            device_type=device_data.device_type,
            brand=device_data.brand
        )
        db.add(new_device)
        db.commit()
        db.refresh(new_device)
        return new_device

    @staticmethod
    def update(db: Session, device_id: int, device_data: DeviceUpdate):
        device = DeviceService.get_by_id(db, device_id)
        
        # Si se va a actualizar el serial, validar que no esté duplicado
        if device_data.serial_number and device_data.serial_number != device.serial_number:
            existing = db.query(DeviceModel).filter(DeviceModel.serial_number == device_data.serial_number).first()
            if existing:
                raise HTTPException(status_code=status.HTTP_400_BAD_REQUEST, detail="El número de serie ya existe")

        for key, value in device_data.model_dump(exclude_unset=True).items():
            setattr(device, key, value)
            
        db.commit()
        db.refresh(device)
        return device

    @staticmethod
    def delete(db: Session, device_id: int):
        device = DeviceService.get_by_id(db, device_id)
        db.delete(device)
        db.commit()
        return {"detail": "Dispositivo eliminado con éxito"}