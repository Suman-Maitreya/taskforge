# shopapp

A small online-shop library used as TaskForge's second target. It echoes the hackathon's
example task ("add discount codes to a shopping app") and has nothing in common with TinyDB:
money in integer cents, a product catalog, inventory reservations, a cart, discount codes
(percent, fixed, buy-X-get-Y, free shipping, stacking rules), regional sales tax, shipping
rates, and checkout that ties them together.

It was written for this project, so unlike TinyDB it is not an outside codebase. It is
included to show that the factory works on a second codebase with a different domain and
style, without changing any TaskForge code.

Run its tests with `python -m pytest tests` from this folder.
