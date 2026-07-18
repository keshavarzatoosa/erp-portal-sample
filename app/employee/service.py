from app.odoo.client import OdooClient


class EmployeeService:

    def __init__(self, odoo_client):
        self.odoo = odoo_client

    def get_employees(self):
        return self.odoo.search_read(
            model="hr.employee",
            domain=[],
            fields=["id", "name"]
        )