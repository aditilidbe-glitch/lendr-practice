from __future__ import annotations

import json
from datetime import date
from pathlib import Path

from .models import Book, Loan, Member


class Store:
    """In-memory data with JSON save/load."""

    def __init__(self) -> None:
        self.books: dict[str, Book] = {}
        self.members: dict[str, Member] = {}
        self.loans: list[Loan] = []
        self.reservations: dict[str, list[str]] = {}  # book_id -> member ids, first in line first

    def to_dict(self) -> dict:
        return {
            "books": [vars(b) for b in self.books.values()],
            "members": [vars(m) for m in self.members.values()],
            "loans": [
                {
                    "book_id": l.book_id,
                    "member_id": l.member_id,
                    "checked_out": l.checked_out.isoformat(),
                    "due": l.due.isoformat(),
                    "returned": l.returned.isoformat() if l.returned else None,
                }
                for l in self.loans
            ],
            "reservations": self.reservations,
        }

    @classmethod
    def from_dict(cls, data: dict) -> "Store":
        s = cls()
        for b in data.get("books", []):
            s.books[b["id"]] = Book(**b)
        for m in data.get("members", []):
            s.members[m["id"]] = Member(**m)
        for l in data.get("loans", []):
            s.loans.append(
                Loan(
                    l["book_id"],
                    l["member_id"],
                    date.fromisoformat(l["checked_out"]),
                    date.fromisoformat(l["due"]),
                )
            )
        s.reservations = data.get("reservations", {})
        return s

    def save(self, path: str | Path) -> None:
        Path(path).write_text(json.dumps(self.to_dict(), indent=2), encoding="utf-8")

    @classmethod
    def load(cls, path: str | Path) -> "Store":
        return cls.from_dict(json.loads(Path(path).read_text(encoding="utf-8")))
