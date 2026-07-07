from fastapi import FastAPI
from app.routes.health import router as health_router
from app.routes.scanner import router as scanner_router
from app.database.database import engine
from app.database.models import Base
from app.routes.ping import router as ping_router
from app.routes.device import router as device_router
from app.routes.alerts import router as alerts_router
from app.routes.stats import router as stats_router



Base.metadata.create_all(bind=engine)
app = FastAPI(
    title="Smart NOC API",
    description="A backend system for network monitoring and diagnostics.",
    version="1.0.0"
)

app.include_router(health_router)
app.include_router(ping_router)
app.include_router(device_router)
app.include_router(alerts_router)
app.include_router(stats_router)
app.include_router(scanner_router)

@app.get("/")
def root():
    return {
        "project": "Smart NOC",
        "status": "Running",
        "version": "1.0.0"
    }