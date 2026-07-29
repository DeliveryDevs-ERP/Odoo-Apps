from odoo import models, fields, api, _
from odoo.exceptions import UserError


class SaleOrder(models.Model):
    _inherit = 'sale.order'

    # The salesperson field linked to HR employees
    employee_id = fields.Many2one(
        'hr.employee',
        string='Salesperson (Employee)',
        required=True,
        tracking=True,
        domain="[('active', '=', True)]"
    )

    @api.onchange('user_id')
    def _onchange_showroom_user_warehouse(self):
        """
        Automatically sets the default warehouse based on the current showroom user.
        Assumes the user has a default warehouse configured on their profile.
        """
        if self.env.user.property_warehouse_id:
            self.warehouse_id = self.env.user.property_warehouse_id.id
