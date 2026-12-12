from datetime import date, timedelta

D = date(2026, 1, 1)


def test_overdue_lists_late_open_loans(lib):
    loan = lib.checkout("b1", "m1", D)
    assert lib.overdue(loan.due + timedelta(days=1)) == [loan]


def test_not_overdue_on_the_due_date(lib):
    loan = lib.checkout("b1", "m1", D)
    assert lib.overdue(loan.due) == []


def test_overdue_ignores_returned_loans(lib):
    loan = lib.checkout("b1", "m1", D)
    lib.return_book("b1", "m1", loan.due)
    assert lib.overdue(loan.due + timedelta(days=5)) == []
