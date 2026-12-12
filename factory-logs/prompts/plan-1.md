MODE: new ticket

## REQUEST
push-path proof

## CODEBASE SCAN
# Codebase scan
- Stack: python
- Test command: ~\AppData\Local\Programs\Python\Python314\python.exe -m pytest -q
- Git repo: True
- Top level: .gitignore, PROBLEM.md, README.md, lendr/, tests/

## Gate steps
- install: `-` (not available: no requirements.txt or pyproject.toml)
- db-up: `-` (not available: no compose file (compose.yaml / docker-compose.yml))
- db-reset: `-` (not available: no db reset command detected for this stack)
- test: `~\AppData\Local\Programs\Python\Python314\python.exe -m pytest -q` (detected test command)
- typecheck: `-` (not available: no typecheck command detected for this stack)
- build: `-` (not available: no build command detected for this stack)
- lint: `-` (not available: no lint command detected for this stack)

## README.md (first 3000 chars)
# Lendr

A small library lending tracker (books, members, loans). Python 3.11+, standard library only.

```
python -m lendr.cli --db lendr.json add-book b1 "Dune" 1500
python -m lendr.cli --db lendr.json add-member m1 "Asha"
python -m lendr.cli --db lendr.json checkout b1 m1
python -m lendr.cli --db lendr.json overdue
```

Run the tests: `python -m pytest -q`

Status: checkout, return, overdue list and JSON storage work. Fines and reservations are on the roadmap.

## REPO MAP
PROBLEM.md (64 lines)
README.md (15 lines)
lendr/__init__.py (2 lines)
lendr/cli.py (66 lines): _build_parser(), main(argv)
lendr/config.py (5 lines)
lendr/errors.py (15 lines): class LendrError[], class UnknownBook[], class UnknownMember[], class NoLoan[]
lendr/models.py (29 lines): class Book(id, title, price_cents, copies)[], class Member(id, name, tier)[], class Loan(book_id, member_id, checked_out, due, returned)[]
lendr/service.py (76 lines): class Library[__init__(store), add_book(book), add_member(member), _book(book_id), _member(member_id), open_loans(member_id, book_id), available_copies(book_id), checkout(book_id, member_id, today), return_book(book_id, member_id, today), overdue(today), fine_cents(loan, today), member_fines_cents(member_id, today)]
lendr/store.py (61 lines): class Store[__init__(), to_dict(), from_dict(data), save(path), load(path)]
tests/conftest.py (23 lines): lib()
tests/test_checkout.py (35 lines): test_checkout_creates_open_loan(lib), test_due_date_is_14_days_after_checkout(lib), test_return_sets_returned_date(lib), test_return_without_loan_raises(lib), test_unknown_book_raises(lib)
tests/test_overdue.py (20 lines): test_overdue_lists_late_open_loans(lib), test_not_overdue_on_the_due_date(lib), test_overdue_ignores_returned_loans(lib)
tests/test_store.py (22 lines): test_round_trip_books_and_members(lib, tmp_path), test_round_trip_keeps_returned_date(lib, tmp_path)
