from fastapi import APIRouter
import psutil

router = APIRouter(tags=["Statistics"])


@router.get("/stats")
def stats():

    return {

        "cpu": psutil.cpu_percent(),

        "memory": psutil.virtual_memory().percent,

        "disk": psutil.disk_usage("/").percent

    }