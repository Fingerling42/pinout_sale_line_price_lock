from odoo import api, fields, models


class SaleOrderLine(models.Model):
    _inherit = "sale.order.line"

    price_unit_locked = fields.Boolean(
        string="Lock Unit Price",
        default=False,
        copy=True,
        help=(
            "If enabled, the unit price will not be recomputed when quantity "
            "or other non-product fields are changed."
        ),
    )

    def _should_keep_locked_price_unit(self):
        self.ensure_one()
        if not self.price_unit_locked or not self.product_id:
            return False

        origin = self._origin
        if origin and origin.product_id and self.product_id != origin.product_id:
            return False

        return True

    @api.depends("product_id", "product_uom", "product_uom_qty")
    def _compute_price_unit(self):
        locked_lines = self.filtered(lambda line: line._should_keep_locked_price_unit())
        locked_prices = [(line, line.price_unit) for line in locked_lines]

        super()._compute_price_unit()

        for line, price_unit in locked_prices:
            line.price_unit = price_unit

    @api.onchange("price_unit")
    def _onchange_price_unit_locked(self):
        for line in self:
            if line.product_id:
                line.price_unit_locked = True

    @api.onchange("product_id")
    def _onchange_product_id_reset_price_unit_lock(self):
        for line in self:
            origin = line._origin
            if not origin or line.product_id != origin.product_id:
                line.price_unit_locked = False

    def write(self, vals):
        vals = dict(vals)
        if "product_id" in vals and "price_unit_locked" not in vals:
            vals["price_unit_locked"] = False
        elif (
            "price_unit" in vals
            and "price_unit_locked" not in vals
            and not any(
                field_name in vals
                for field_name in ("product_uom_qty", "product_uom", "product_id")
            )
        ):
            vals["price_unit_locked"] = True
        return super().write(vals)
