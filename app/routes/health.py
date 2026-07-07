from fastapi import APIRouter
import psutil
from datetime import datetime

router = APIRouter(
    prefix="",
    tags=["System Health"]
)

@router.get("/health", summary="Get system health information")
def get_system_health():
    return {
        "timestamp": datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        "cpu_usage": psutil.cpu_percent(interval=1),
        "memory_usage": psutil.virtual_memory().percent,
        "disk_usage": psutil.disk_usage("/").percent
    }