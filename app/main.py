from fastapi import FastAPI

from app.health.router import router as health_router
from app.employee.router import get_router
from app.core.config import settings
from app.odoo.client import OdooClient

from app.employee.service import EmployeeService

app = FastAPI(
    title=settings.APP_NAME,
    version=settings.APP_VERSION,
)


odoo_client = OdooClient(
    username=settings.ODOO_USERNAME,
    password=settings.ODOO_PASSWORD
)

employee_service = EmployeeService(odoo_client)
employee_router = get_router(employee_service)
app.include_router(health_router)
app.include_router(employee_router)

@app.get("/")
def root():
    return {
        "message": "Project Started Successfully"
    }
