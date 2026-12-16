.. image:: https://img.shields.io/badge/licence-AGPL--3-blue.svg
   :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
   :alt: License: AGPL-3

=============================================
Sale Order Line: Keep Cost on Customer Change
=============================================

* Keeps the cost of the sale order lines when the customer of an order
  changes, and with it the pricelist or the currency. Without this module Odoo
  resets the cost of every line to the cost of the product, also a cost
  entered by hand, such as freight.
* Keeps the cost of the lines when a quotation is confirmed and when the
  quantity of a line on a confirmed order changes. Without this module Odoo
  recomputes the cost from the stock moves that the confirmation or the
  quantity change creates, and a product with average or FIFO costing gets
  the cost of the product, for example in factory deliveries.
* The cost is computed as in Odoo when a product is chosen on the line. A
  change of the quantity on a quotation does not change the cost, as in Odoo.
* The sales price and delivering work as in Odoo.
* The module adds no fields and does not change existing data.

Configuration
=============
\-

Usage
=====
* Enter the cost of a line by hand on a quotation. The cost stays when the
  customer, and with it the pricelist or the currency, changes, when the
  quotation is confirmed and when the quantity changes after the confirmation.

Known issues / Roadmap
======================
* When the customer changes to one with another currency, the cost keeps its
  amount and is shown in the new currency, as the sales price in Odoo.
* If products are added before the customer is chosen for the first time, the
  cost is kept in the currency of the company also when the customer has a
  pricelist in another currency.
* Only a customer change, the confirmation and a quantity change on a
  confirmed order keep the cost. A change of the pricelist by hand computes
  the cost as in Odoo.
* For a product with average or FIFO costing, Odoo still recomputes the cost
  of a confirmed line when its delivery changes state, for example when the
  goods are reserved: before anything is delivered the line gets the cost of
  the product, and after the delivery the cost of the delivered goods. A
  product with standard costing keeps the cost also then.
* A line whose product is changed during the confirmation, for example a
  reward line of a loyalty programme, keeps the cost of its previous product.

Credits
=======

Contributors
------------

* Valtteri Lattu <valtteri.lattu@futural.fi>

Maintainer
----------

.. image:: https://futural.fi/templates/tawastrap/images/logo.png
   :alt: Futural Oy
   :target: https://futural.fi/

This module is maintained by Futural Oy
