from fastapi import APIRouter, Depends
from sqlalchemy.orm import Session

from app.database.database import get_db
from app.database.device_repository import get_devices

router = APIRouter(
    tags=["Devices"]
)


@router.get("/devices")
def devices(db: Session = Depends(get_db)):
    return get_devices(db)