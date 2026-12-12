from datetime import date, timedelta

import pytest

from lendr.errors import NoLoan, UnknownBook

D = date(2026, 1, 1)


def test_checkout_creates_open_loan(lib):
    loan = lib.checkout("b1", "m1", D)
    assert loan.returned is None
    assert lib.open_loans("m1") == [loan]


def test_due_date_is_14_days_after_checkout(lib):
    loan = lib.checkout("b1", "m1", D)
    assert loan.due == D + timedelta(days=14)


def test_return_sets_returned_date(lib):
    lib.checkout("b1", "m1", D)
    loan = lib.return_book("b1", "m1", D + timedelta(days=3))
    assert loan.returned == D + timedelta(days=3)


def test_return_without_loan_raises(lib):
    with pytest.raises(NoLoan):
        lib.return_book("b1", "m1", D)


def test_unknown_book_raises(lib):
    with pytest.raises(UnknownBook):
        lib.checkout("nope", "m1", D)
