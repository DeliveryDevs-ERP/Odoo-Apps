from odoo import models, fields, api


class CommissionPlan(models.Model):
    _name = 'commission.plan'
    _inherit = ['mail.thread']  # Enables the History/Chatter
    _description = 'Commission Plan'

    name = fields.Char(required=True, tracking=True)
    active = fields.Boolean(default=True, tracking=True)
    slab_ids = fields.One2many('commission.plan.slab', 'plan_id', string="Slabs")

    @api.model_create_multi
    def create(self, vals_list):
        # Check if a record already exists
        if self.search_count([]) > 0:
            raise UserError(_("You cannot create a new plan. Please edit the existing Global Plan."))
        return super().create(vals_list)

    def unlink(self):
        raise UserError(_("Deleting the Global Commission Plan is forbidden to ensure system stability."))


class CommissionPlanSlab(models.Model):
    _name = 'commission.plan.slab'
    _inherit = ['mail.thread']  # Enables the History/Chatter
    _description = 'Commission Slab'
    _order = 'min_units asc'

    plan_id = fields.Many2one('commission.plan', ondelete='cascade')
    min_units = fields.Integer(string="Minimum Units", required=True, tracking=True)
    max_units = fields.Integer(string="Maximum Units", tracking=True)
    commission_rate = fields.Float(string="Commission (%)", required=True, tracking=True)
