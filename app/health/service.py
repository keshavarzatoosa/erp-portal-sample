from .schema import HealthResponse
from app.odoo.client import OdooClient
from app.core.config import settings


class HealthService:

    def check(self):

        client = OdooClient(
            username=settings.ODOO_USERNAME,
            password=settings.ODOO_PASSWORD
        )

        return client.search_read(
            model="res.users",
            domain=[],
            fields=["id", "name"]
        )


health_service = HealthService()
