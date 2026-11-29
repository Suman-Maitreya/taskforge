"""Discount codes: percentage off, fixed amount off, buy-X-get-Y and free shipping."""
from __future__ import annotations

from dataclasses import dataclass, field
from datetime import date

from .cart import Cart
from .money import percent_of


class InvalidCode(Exception):
    pass


@dataclass
class DiscountCode:
    code: str
    kind: str                      # "percent", "fixed", "bogo" or "free_shipping"
    value: float = 0               # percent for "percent", cents for "fixed"
    min_subtotal: int = 0          # cents
    category: str | None = None    # limit to one category
    starts: date | None = None
    expires: date | None = None
    max_uses: int | None = None
    uses: int = 0
    buy: int = 0                   # for "bogo": buy this many ...
    get: int = 0                   # ... get this many free (cheapest units first)
    stackable: bool = False

    def is_active(self, today: date) -> bool:
        """Inside its date window (both ends inclusive) and not used up."""
        if self.starts and today < self.starts:
            return False
        if self.expires and today > self.expires:
            return False
        if self.max_uses is not None and self.uses >= self.max_uses:
            return False
        return True


def eligible_subtotal(code: DiscountCode, cart: Cart) -> int:
    """The part of the cart the code applies to: everything, or one category."""
    if code.category is None:
        return cart.subtotal()
    return sum(l.total for l in cart.lines() if l.product.category == code.category)


def bogo_discount(code: DiscountCode, cart: Cart) -> int:
    """Buy ``code.buy`` get ``code.get`` free among eligible units: every group of
    ``buy + get`` units makes its ``get`` cheapest units free."""
    if code.buy <= 0 or code.get <= 0:
        raise ValueError("bogo codes need positive buy and get")
    prices: list[int] = []
    for line in cart.lines():
        if code.category is None or line.product.category == code.category:
            prices.extend([line.product.price] * line.qty)
    prices.sort(reverse=True)
    group = code.buy + code.get
    free = 0
    for start in range(0, len(prices) - group + 1, group):
        chunk = prices[start:start + group]
        free += sum(chunk[-code.get:])
    return free


def discount_amount(code: DiscountCode, cart: Cart) -> int:
    """Cents taken off the cart's subtotal by this code (never more than the
    eligible subtotal). Free shipping codes take nothing off the subtotal."""
    base = eligible_subtotal(code, cart)
    if code.kind == "percent":
        amount = percent_of(base, code.value)
    elif code.kind == "fixed":
        amount = int(code.value)
    elif code.kind == "bogo":
        amount = bogo_discount(code, cart)
    elif code.kind == "free_shipping":
        amount = 0
    else:
        raise ValueError(f"unknown discount kind {code.kind}")
    return min(amount, base)


@dataclass
class CodeBook:
    codes: dict[str, DiscountCode] = field(default_factory=dict)

    def add(self, code: DiscountCode) -> None:
        self.codes[code.code.upper()] = code

    def lookup(self, text: str) -> DiscountCode:
        """Find a code, ignoring case and surrounding spaces."""
        try:
            return self.codes[text.strip().upper()]
        except KeyError:
            raise InvalidCode(f"unknown code {text!r}") from None

    def validate(self, text: str, cart: Cart, today: date) -> DiscountCode:
        """Return the code if it can be used on this cart today, else raise ``InvalidCode``
        with the reason."""
        code = self.lookup(text)
        if not code.is_active(today):
            raise InvalidCode(f"{code.code} is not active")
        if cart.subtotal() < code.min_subtotal:
            raise InvalidCode(f"{code.code} needs a subtotal of at least {code.min_subtotal}")
        if code.category and eligible_subtotal(code, cart) == 0:
            raise InvalidCode(f"{code.code} only applies to {code.category}")
        return code


def best_combination(codes: list[DiscountCode], cart: Cart) -> tuple[list[DiscountCode], int]:
    """Choose which codes to apply: all stackable codes together, or the single best
    non-stackable code, whichever saves more. Returns (codes, total discount); the
    total never exceeds the cart subtotal."""
    stack = [c for c in codes if c.stackable]
    stack_total = min(sum(discount_amount(c, cart) for c in stack), cart.subtotal())
    best_single, best_amount = None, -1
    for c in codes:
        if not c.stackable:
            amount = discount_amount(c, cart)
            if amount > best_amount:
                best_single, best_amount = c, amount
    if best_single is not None and best_amount > stack_total:
        return [best_single], best_amount
    return stack, stack_total
