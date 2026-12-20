from odoo import models

GLOBAL_APPLIED_ON = ("3_1_global_product_template", "3_2_global_product_category")


class ProductPricelist(models.Model):
    _inherit = "product.pricelist"

    def _has_global_rule(self, checked=None):
        """Tell whether the pricelist, or a pricelist its rules are based on, has
        global rules, whatever the rules' dates and minimum quantities.

        :param checked: the pricelists already on the way here. Core refuses
            pricelist chains that loop back since 19.0, but a database migrated
            from an older version may still have them.
        """
        checked = (checked or self.browse()) | self
        for item in self.item_ids:
            if item.applied_on in GLOBAL_APPLIED_ON:
                return True
            if item.base != "pricelist" or item.base_pricelist_id in checked:
                continue
            if item.base_pricelist_id._has_global_rule(checked):
                return True
        return False
