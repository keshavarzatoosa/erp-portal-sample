from fastapi import APIRouter

from .service import EmployeeService

def get_router(employee_service: EmployeeService):

    router = APIRouter(
        prefix="/employees",
        tags=["Employee"]
    )

    @router.get("/")
    def list_employees():
        return employee_service.get_employees()

    return router