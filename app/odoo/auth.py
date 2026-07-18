import xmlrpc.client
from app.core.config import settings


class OdooAuth:

    def login(self, db: str, username: str, password: str) -> int:
        common = xmlrpc.client.ServerProxy(
            f"{settings.ODOO_URL}/xmlrpc/2/common"
        )

        uid = common.authenticate(
            db,
            username,
            password,
            {}
        )

        if not uid:
            raise Exception("Odoo authentication failed")

        return uid