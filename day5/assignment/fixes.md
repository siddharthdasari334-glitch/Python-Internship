
# PyKart Assignment – Bug Fix Report

## Ticket 1 – Welcome Message
- File: main.py
- Function: welcome()
- Problem: The customer's name was not passed to make_greeting().
- Fix: Passed name as an argument.

## Ticket 2 – Lowercase Product IDs
- File: main.py
- Function: get_product()
- Problem: The cleaned product ID was not stored.
- Fix: Assigned clean_id(product_id) back to product_id.

## Ticket 3 – Price with GST
- File: store.py
- Function: calculate_gst()
- Problem: GST was printed instead of returned.
- Fix: Replaced print() with return.

## Ticket 4 – Checkout with Coupon
- File: main.py
- Function: checkout()
- Problem: Discount arguments were passed in the wrong order.
- Fix: Corrected the argument order.

## Ticket 5 – Cart Total
- File: store.py
- Function: cart_subtotal()
- Problem: Return statement was inside the loop.
- Fix: Moved return outside the loop.
