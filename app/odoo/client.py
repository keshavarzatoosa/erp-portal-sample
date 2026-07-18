import xmlrpc.client

from app.core.config import settings
from .auth import OdooAuth


class OdooClient:

    def __init__(self, username: str, password: str):
        self.username = username
        self.password = password

        self.auth = OdooAuth()

        self.uid = self.auth.login(
            settings.ODOO_DB,
            username,
            password
        )

        self.models = xmlrpc.client.ServerProxy(
            f"{settings.ODOO_URL}/xmlrpc/2/object"
        )

    def search_read(self, model: str, domain: list, fields: list):
        return self.models.execute_kw(
            settings.ODOO_DB,
            self.uid,
            self.password,
            model,
            "search_read",
            [domain],
            {"fields": fields}
        )