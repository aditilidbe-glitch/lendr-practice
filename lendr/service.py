from __future__ import annotations

from datetime import date, timedelta

from .errors import NoLoan, UnknownBook, UnknownMember
from .models import Book, Loan, Member
from .store import Store

LOAN_DAYS = 14
MAX_LOANS = 3


class Library:
    def __init__(self, store: Store) -> None:
        self.store = store

    # --- setup -------------------------------------------------------
    def add_book(self, book: Book) -> None:
        self.store.books[book.id] = book

    def add_member(self, member: Member) -> None:
        self.store.members[member.id] = member

    def _book(self, book_id: str) -> Book:
        if book_id not in self.store.books:
            raise UnknownBook(book_id)
        return self.store.books[book_id]

    def _member(self, member_id: str) -> Member:
        if member_id not in self.store.members:
            raise UnknownMember(member_id)
        return self.store.members[member_id]

    # --- loans -------------------------------------------------------
    def open_loans(self, member_id: str | None = None, book_id: str | None = None) -> list[Loan]:
        return [
            l
            for l in self.store.loans
            if l.returned is None
            and (member_id is None or l.member_id == member_id)
            and (book_id is None or l.book_id == book_id)
        ]

    def available_copies(self, book_id: str) -> int:
        return self._book(book_id).copies - len(self.open_loans(book_id=book_id))

    def checkout(self, book_id: str, member_id: str, today: date) -> Loan:
        self._book(book_id)
        self._member(member_id)
        loan = Loan(book_id, member_id, today, today + timedelta(days=LOAN_DAYS - 1))
        self.store.loans.append(loan)
        return loan

    def return_book(self, book_id: str, member_id: str, today: date) -> Loan:
        for loan in self.store.loans:
            if loan.book_id == book_id and loan.member_id == member_id and loan.returned is None:
                loan.returned = today
                return loan
        raise NoLoan(f"{member_id} has no open loan for {book_id}")

    def overdue(self, today: date) -> list[Loan]:
        return [l for l in self.store.loans if l.due < today]

    # --- not built yet -----------------------------------------------
    def fine_cents(self, loan: Loan, today: date) -> int:
        raise NotImplementedError("TODO: fines")

    def member_fines_cents(self, member_id: str, today: date) -> int:
        raise NotImplementedError("TODO: fines")

    def reserve(self, book_id: str, member_id: str) -> int:
        raise NotImplementedError("TODO: reservations")

    def queue(self, book_id: str) -> list[str]:
        raise NotImplementedError("TODO: reservations")
