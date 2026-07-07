from fastapi import APIRouter
import psutil

from app.services.alert_service import generate_alert

router = APIRouter(tags=["Alerts"])


@router.get("/alerts")
def alerts():

    cpu = psutil.cpu_percent()

    memory = psutil.virtual_memory().percent

    return generate_alert(cpu, memory)