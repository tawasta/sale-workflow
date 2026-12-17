from odoo import models


class SaleOrder(models.Model):
    _inherit = "sale.order"

    def message_post(self, **kwargs):
        for sale in self:
            partner_ids = kwargs.get("partner_ids")

            if (
                partner_ids
                and sale.customer_contact_id
                and sale.partner_id.id in partner_ids
            ):
                if sale.customer_contact_id.id not in partner_ids:
                    partner_ids.remove(sale.partner_id.id)
                    partner_ids.append(sale.customer_contact_id.id)
                elif (
                    sale.customer_contact_id.id in partner_ids
                    and sale.partner_id.id in partner_ids
                ):
                    partner_ids.remove(sale.partner_id.id)

                kwargs["partner_ids"] = partner_ids

        return super().message_post(**kwargs)
