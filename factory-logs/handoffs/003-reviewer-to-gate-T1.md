gate PASS: 8 passed, 3 failed
regression by name: 0 broken, 0 new failing, 3 still failing from baseline (tolerated), 0 fixed
  step install: skipped
  step db-up: skipped
  step db-reset: skipped
  step typecheck: skipped
  step build: skipped
  step lint: skipped
object at 0x000001D7A0EC60D0>

    def test_due_date_is_14_days_after_checkout(lib):
        loan = lib.checkout("b1", "m1", D)
>       assert loan.due == D + timedelta(days=14)
E       AssertionError: assert datetime.date(2026, 1, 14) == (datetime.date(2026, 1, 1) + datetime.timedelta(days=14))
E        +  where datetime.date(2026, 1, 14) = Loan(book_id='b1', member_id='m1', checked_out=datetime.date(2026, 1, 1), due=datetime.date(2026, 1, 14), returned=None).due
E        +  and   datetime.timedelta(days=14) = timedelta(days=14)

tests\test_checkout.py:18: AssertionError
_____________________ test_overdue_ignores_returned_loans _____________________

lib = <lendr.service.Library object at 0x000001D7A0F68F30>

    def test_overdue_ignores_returned_loans(lib):
        loan = lib.checkout("b1", "m1", D)
        lib.return_book("b1", "m1", loan.due)
>       assert lib.overdue(loan.due + timedelta(days=5)) == []
E       AssertionError: assert [Loan(book_id...2026, 1, 14))] == []
E         
E         Left contains one more item: Loan(book_id='b1', member_id='m1', checked_out=datetime.date(2026, 1, 1), due=datetime.date(2026, 1, 14), returned=datetime.date(2026, 1, 14))
E         Use -v to get more diff

tests\test_overdue.py:19: AssertionError
_____________________ test_round_trip_keeps_returned_date _____________________

lib = <lendr.service.Library object at 0x000001D7A0F20150>
tmp_path = WindowsPath('~/AppData/Local/Temp/pytest-of-aditi.lidbe_coditas/pytest-305/test_round_trip_keeps_returned0')

    def test_round_trip_keeps_returned_date(lib, tmp_path):
        lib.checkout("b1", "m1", D)
        lib.return_book("b1", "m1", date(2026, 1, 5))
        path = tmp_path / "db.json"
        lib.store.save(path)
>       assert Store.load(path).loans[0].returned == date(2026, 1, 5)
E       AssertionError: assert None == datetime.date(2026, 1, 5)
E        +  where None = Loan(book_id='b1', member_id='m1', checked_out=datetime.date(2026, 1, 1), due=datetime.date(2026, 1, 14), returned=None).returned
E        +  and   datetime.date(2026, 1, 5) = date(2026, 1, 5)

tests\test_store.py:21: AssertionError
=========================== short test summary info ===========================
FAILED tests/test_checkout.py::test_due_date_is_14_days_after_checkout - Asse...
FAILED tests/test_overdue.py::test_overdue_ignores_returned_loans - Assertion...
FAILED tests/test_store.py::test_round_trip_keeps_returned_date - AssertionEr...
3 failed, 8 passed in 0.49s

verdict: {'verdict': 'approve', 'issues': []}
