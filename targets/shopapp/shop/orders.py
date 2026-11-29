"""Checkout: turning a cart into a priced, stock-reserved order."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date

from .cart import Cart
from .discounts import CodeBook, best_combination
from .inventory import Inventory
from .shipping import shipping_cost
from .tax import tax_for_lines

STATUSES = ("pending", "paid", "shipped", "delivered", "cancelled")
TRANSITIONS = {"pending": {"paid", "cancelled"}, "paid": {"shipped", "cancelled"},
               "shipped": {"delivered"}, "delivered": set(), "cancelled": set()}


@dataclass
class Order:
    number: int
    items: list[tuple[str, int, int]]      # (sku, qty, unit price)
    subtotal: int
    discount: int
    shipping: int
    tax: int
    codes: list[str] = field(default_factory=list)
    status: str = "pending"

    @property
    def total(self) -> int:
        return self.subtotal - self.discount + self.shipping + self.tax

    def advance(self, new_status: str) -> None:
        """Move to ``new_status`` if the transition is allowed, else raise ``ValueError``."""
        if new_status not in TRANSITIONS[self.status]:
            raise ValueError(f"cannot go from {self.status} to {new_status}")
        self.status = new_status


def allocate_discount(discount: int, lines: list[tuple[str, int]]) -> list[int]:
    """Spread ``discount`` over ``(category, amount)`` lines in proportion to their
    amounts, in whole cents, summing exactly to ``discount``. Leftover cents go to
    the largest lines first."""
    total = sum(a for _, a in lines)
    if total == 0:
        return [0] * len(lines)
    shares = [discount * a // total for _, a in lines]
    leftover = discount - sum(shares)
    order = sorted(range(len(lines)), key=lambda i: (-lines[i][1], i))
    for i in order[:leftover]:
        shares[i] += 1
    return shares


class Checkout:
    def __init__(self, inventory: Inventory, codebook: CodeBook, region: str, zone: str):
        self.inventory = inventory
        self.codebook = codebook
        self.region = region
        self.zone = zone
        self._next_number = 1000

    def price(self, cart: Cart, code_texts: list[str], today: date,
              express: bool = False) -> Order:
        """Price a cart without touching stock. Tax is charged on what the customer
        pays for goods after discounts, line by line."""
        if cart.is_empty():
            raise ValueError("cart is empty")
        codes = [self.codebook.validate(t, cart, today) for t in code_texts]
        chosen, discount = best_combination(codes, cart)
        subtotal = cart.subtotal()
        free_ship = any(c.kind == "free_shipping" for c in chosen)
        ship = 0 if free_ship else shipping_cost(cart.weight(), self.zone,
                                                 subtotal - discount, express)
        lines = [(l.product.category, l.total) for l in cart.lines()]
        shares = allocate_discount(discount, lines)
        taxed = [(cat, amount - share) for (cat, amount), share in zip(lines, shares)]
        tax = tax_for_lines(self.region, taxed)
        items = [(l.product.sku, l.qty, l.product.price) for l in cart.lines()]
        return Order(0, items, subtotal, discount, ship, tax, [c.code for c in chosen])

    def place(self, cart: Cart, code_texts: list[str], today: date,
              express: bool = False) -> Order:
        """Price the cart, reserve stock for every line (all or nothing), count code
        uses and give the order a number."""
        order = self.price(cart, code_texts, today, express)
        done: list[tuple[str, int]] = []
        try:
            for sku, qty, _ in order.items:
                self.inventory.reserve(sku, qty)
                done.append((sku, qty))
        except Exception:
            for sku, qty in done:
                self.inventory.release(sku, qty)
            raise
        for text in order.codes:
            self.codebook.lookup(text).uses += 1
        order.number = self._next_number
        self._next_number += 1
        return order
