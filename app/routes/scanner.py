from fastapi import APIRouter
from app.services.scanner_service import scan_network

router = APIRouter(
    tags=["Network Scanner"]
)


@router.get("/scan", summary="Scan local network")
def scan():
    return scan_network()