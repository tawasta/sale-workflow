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
* The cost is computed as in Odoo when a product is chosen on the line. A
  change of the quantity does not change the cost, as in Odoo.
* The sales price, confirming and delivering work as in Odoo.
* The module adds no fields and does not change existing data.

Configuration
=============
\-

Usage
=====
* Enter the cost of a line by hand on a quotation. The cost stays when the
  customer, and with it the pricelist or the currency, changes.

Known issues / Roadmap
======================
* When the customer changes to one with another currency, the cost keeps its
  amount and is shown in the new currency, as the sales price in Odoo.
* If products are added before the customer is chosen for the first time, the
  cost is kept in the currency of the company also when the customer has a
  pricelist in another currency.
* Only a customer change keeps the cost. A change of the pricelist by hand
  computes the cost as in Odoo.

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
