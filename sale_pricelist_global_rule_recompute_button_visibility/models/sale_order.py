from odoo import models


class SaleOrder(models.Model):
    _inherit = "sale.order"

    def _compute_has_pricelist_global(self):
        # Replaces the original compute on purpose, without calling super(). That
        # compute is True only while a global rule applies at the current
        # quantities, so lowering them below the rule's minimum hid the button
        # and left the lines with prices that could not be recomputed.
        for order in self:
            order.has_pricelist_global = order.pricelist_id._has_global_rule()
