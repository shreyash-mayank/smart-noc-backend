from sqlalchemy import Column, Integer, String, DateTime
from datetime import datetime

from app.database.database import Base


class Device(Base):
    __tablename__ = "devices"

    id = Column(Integer, primary_key=True, index=True)

    ip_address = Column(String, unique=True)

    mac_address = Column(String)

    status = Column(String)

    last_seen = Column(DateTime, default=datetime.utcnow)