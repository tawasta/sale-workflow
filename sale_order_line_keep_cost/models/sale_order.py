from odoo import Command, api, models


class SaleOrder(models.Model):
    _inherit = "sale.order"

    # A customer change sets the pricelist and the currency of the order, and
    # through the currency Odoo recomputes the cost of every line. The cost is
    # not tied to the customer, so the lines keep it. The recomputation is
    # stopped in the ORM, so every module that computes the cost keeps it.

    @api.onchange("partner_id")
    def _onchange_partner_id_keep_purchase_price(self):
        # The onchange marks the cost to compute before the onchange methods
        # run, so unmarking it here keeps the value of the form.
        self.env.remove_to_compute(
            self.order_line._fields["purchase_price"], self.order_line
        )

    def write(self, vals):
        if "partner_id" not in vals:
            return super().write(vals)
        lines_before = self.order_line
        recomputed_line_ids = self._get_lines_to_recompute_purchase_price(
            vals.get("order_line") or []
        )
        kept_lines = lines_before.filtered(
            lambda line: line.id not in recomputed_line_ids
        )
        purchase_price_field = lines_before._fields["purchase_price"]
        with self.env.protecting([purchase_price_field], kept_lines):
            result = super().write(vals)
        # Odoo marks the dependencies of the customer after the lines are
        # written, so the new lines, which got their cost when created, are
        # marked too.
        self.env.remove_to_compute(purchase_price_field, self.order_line - lines_before)
        return result

    def action_confirm(self):
        # Confirming creates the stock moves, and through them Odoo recomputes
        # the cost of the lines. The lines keep the cost of the quotation. The
        # pending computations, such as the state of the delivery, are flushed
        # inside the protection, because they would recompute the cost later.
        lines = self.order_line
        with self.env.protecting([lines._fields["purchase_price"]], lines):
            result = super().action_confirm()
            self.env.flush_all()
        return result

    @api.model
    def _get_lines_to_recompute_purchase_price(self, line_commands):
        # A line that gets a new product or unit without a cost in the same
        # call gets the cost of the new product.
        return {
            command[1]
            for command in line_commands
            if isinstance(command, (list, tuple))
            and command[0] == Command.UPDATE
            and {"product_id", "product_uom_id"} & command[2].keys()
            and "purchase_price" not in command[2]
        }
