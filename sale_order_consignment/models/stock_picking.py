from odoo import fields, models


class StockPicking(models.Model):
    _inherit = "stock.picking"

    consignment_number = fields.Integer(related="sale_id.consignment_number")
