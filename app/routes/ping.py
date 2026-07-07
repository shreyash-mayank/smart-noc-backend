from fastapi import APIRouter
from pydantic import BaseModel

from app.services.ping_service import ping_host


router = APIRouter(
    tags=["Ping Service"]
)


class PingRequest(BaseModel):
    ip: str


@router.post("/ping")
def ping(request: PingRequest):
    return ping_host(request.ip)