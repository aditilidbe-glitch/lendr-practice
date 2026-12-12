from __future__ import annotations

from dataclasses import dataclass
from datetime import date


@dataclass
class Book:
    id: str
    title: str
    price_cents: int
    copies: int = 1


@dataclass
class Member:
    id: str
    name: str
    tier: str = "standard"  # "standard" or "student"


@dataclass
class Loan:
    book_id: str
    member_id: str
    checked_out: date
    due: date
    returned: date | None = None
