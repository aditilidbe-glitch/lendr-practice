# LND-101: Finish fines and reservations, fix known bugs

Project: Lendr (library lending tracker). Python 3.11+, standard library only. Tests: `python -m pytest -q`.

## Problem

Lendr tracks loans but the library desk cannot use it yet. Three things are broken, two features are
missing, and one security issue was flagged in review. Today `pytest` shows 3 failing tests; they are real
bugs, not bad tests. Fix them, build the missing features, and do not break the 7 tests that pass today.

## Requirements

Names in backticks are the interface the tests use. Create any new exception in `lendr/errors.py`
(all must subclass `LendrError`).

### Bugs

- **R-1 Due date.** A loan is due exactly 14 days after checkout.
- **R-2 Overdue list.** `Library.overdue(today)` lists only open (not returned) loans past their due date.
- **R-3 Saving.** Saving then loading a store keeps each loan's `returned` date.

### Checkout rules

- **R-4 Limits.** `Library.checkout` raises `NoCopiesAvailable` when every copy of the book is on loan.
  It raises `LoanLimitReached` when the member already has 3 open loans (`MAX_LOANS`).

### Fines

- **R-5 Fines.** `Library.fine_cents(loan, today)` returns 25 cents per full day late. A returned loan is
  measured up to its `returned` date, an open loan up to `today`. On time or early is 0.
  `Library.member_fines_cents(member_id, today)` is the sum over all of that member's loans, returned or not.

### Reservations

- **R-6 Reserve.** `Library.reserve(book_id, member_id)` puts the member at the back of the book's queue and
  returns their 1-based position. Raises `NotReservable` if a copy is available right now (just check it out),
  and `AlreadyReserved` if the member is already queued for that book.
  `Library.queue(book_id)` returns the member ids in order.
- **R-7 Queue is honoured.** When a copy is available and the queue is not empty, only the member at the front
  may check it out; anyone else gets `NotNextInQueue`. A successful checkout by the front member removes them
  from the queue. The queue survives save and load.

### Command line

- **R-8 `fines` command.** `lendr --db FILE --today YYYY-MM-DD fines MEMBER_ID` prints
  `<member_id> owes $<dollars>.<cents>` (for example `m1 owes $1.25`) and exits 0.
  Unknown member prints `error: ...` to stderr and exits 1.

### Security

- **R-9 No secret in source.** `ADMIN_TOKEN` is hard-coded in `lendr/config.py`. Remove it from the source and
  add `admin_token()` that reads the `LENDR_ADMIN_TOKEN` environment variable (returns `None` if unset).

## Standards

- Every behaviour change ships with tests that would fail without it.
- No secrets in code or in commit history you create.
- Conventional commits, one per task, with the requirement id in the message (for example `fix(loans): due in 14 days (R-1)`).
- Follow the existing style: type hints, small functions, errors from `lendr/errors.py`.

## Done when

All of R-1 to R-9 hold, the 7 originally passing tests still pass, and the full suite is green.
