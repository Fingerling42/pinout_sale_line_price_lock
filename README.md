# Pinout Sale Line Price Lock

Odoo 17 addon for keeping manually edited unit prices on sales order lines.

## Features

- Add a Lock Unit Price checkbox to quotation and sales order lines.
- Keep Unit Price unchanged when quantity is changed on locked lines.
- Automatically lock the line when Unit Price is manually changed.
- Reset the lock when the product is changed so standard Odoo pricing applies.
- Leave subtotal, taxes, discounts, invoicing, delivery, stock, and accounting
  logic unchanged.

## Dependencies

- sale

## Installation

Add the module to an Odoo addons path, update the Apps list, and install
Pinout Sale Line Price Lock.

## Usage

Open or create a quotation and add a product line.

Set a custom Unit Price or enable Lock Unit Price manually. When the quantity
is changed, the locked line keeps the same Unit Price while Odoo recalculates
the subtotal and totals normally.

Change the product on a locked line to disable Lock Unit Price and let Odoo
compute the price for the new product.

## License

Apache-2.0
