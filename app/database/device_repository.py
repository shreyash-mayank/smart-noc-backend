from sqlalchemy.orm import Session
from app.database.models import Device


def add_device(db: Session, ip, mac, status):
    device = Device(
        ip_address=ip,
        mac_address=mac,
        status=status
    )

    db.add(device)
    db.commit()
    db.refresh(device)

    return device


def get_devices(db: Session):
    return db.query(Device).all()