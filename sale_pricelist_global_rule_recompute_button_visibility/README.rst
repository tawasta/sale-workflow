.. image:: https://img.shields.io/badge/licence-AGPL--3-blue.svg
   :target: http://www.gnu.org/licenses/agpl-3.0-standalone.html
   :alt: License: AGPL-3

=======================================================
Sale Pricelist Global Rule: Recompute button visibility
=======================================================
* The "Recompute pricelist global" button from ``sale_pricelist_global_rule``
  module is shown on quotations whenever the order's pricelist, or a pricelist
  its rules are based on, has "Global - Product template" or
  "Global - Product category" rules
* The button stays visible even when the current quantities no longer reach
  the rules' minimum quantity
* Intended to avoid situations where the user had no way to recalculate the 
  prices after having lowered the quantities below discount thresholds.

Configuration
=============
* None needed

Usage
=====
* Change the quantities on a quotation and click
  "Recompute pricelist global" to reprice all lines

Known issues / Roadmap
======================
* Note that the button resets the discount of every line to 0 before
  repricing, just as it originally does in ``sale_pricelist_global_rule``.

Credits
=======

Contributors
------------

* Timo Talvitie <timo.talvitie@futural.fi>

Maintainer
----------

.. image:: https://futural.fi/templates/tawastrap/images/logo.png
   :alt: Futural Oy
   :target: https://futural.fi/

This module is maintained by Futural Oy
