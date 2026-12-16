from odoo import models


class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"

    def write(self, vals):
        # A quantity change on a confirmed order creates or changes the stock
        # moves, and through them Odoo recomputes the cost. The line keeps its
        # cost, also a cost written in the same call, as when the quotation is
        # confirmed. A new product or unit in the same call gets its cost as in
        # Odoo.
        new_product = {"product_id", "product_uom_id"} & vals.keys()
        if "product_uom_qty" not in vals or new_product:
            return super().write(vals)
        confirmed_lines = self.filtered(lambda line: line.state == "sale")
        if not confirmed_lines:
            return super().write(vals)
        with self.env.protecting([self._fields["purchase_price"]], confirmed_lines):
            result = super().write(vals)
            # The pending computations, such as the state of the delivery,
            # would recompute the cost after the protection.
            self.env.flush_all()
        return result
