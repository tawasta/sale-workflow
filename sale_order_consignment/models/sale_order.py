from odoo import fields, models


class SaleOrder(models.Model):
    _inherit = "sale.order"

    consignment_number = fields.Integer(copy=False)
