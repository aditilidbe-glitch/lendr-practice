## TASK
id: T1
title: Add factory push check note
owner: backend
requirement: push proof
description: (none)
acceptance criteria:
  - the note exists
files you are expected to change: docs/factory-push-check.md
files to read first: (none)

## DIFF TO REVIEW
diff --git a/docs/factory-push-check.md b/docs/factory-push-check.md
new file mode 100644
index 0000000..973638e
--- /dev/null
+++ b/docs/factory-push-check.md
@@ -0,0 +1 @@
+Written by the software factory to prove the push path.
diff --git a/tests/test_push_check.py b/tests/test_push_check.py
new file mode 100644
index 0000000..78da0f0
--- /dev/null
+++ b/tests/test_push_check.py
@@ -0,0 +1,5 @@
+from pathlib import Path
+
+
+def test_note_exists():
+    assert Path('docs/factory-push-check.md').is_file()

## STANDARDS TO CHECK
### general.md
# General coding standards (checked by: reviewer agent + gate scripts)

- Follow the target repo's own conventions first (naming, folders, formatting, lint config). If the repo has AGENTS.md or CLAUDE.md, it wins.
- Small, focused changes. One task, one commit. Conventional commit messages with the task id.
- Every change ships with tests (checked by: gate requires the passing test count to grow).
- Do not delete or weaken existing tests (checked by: reviewer + gate baseline).
- Clear names, no dead code, no commented-out code, no TODOs left behind.
- Handle errors explicitly; never swallow exceptions silently.
- No new dependencies unless the task needs them; say why in the commit body.

### org-clean-code.md
# Clean code, all languages (house rules; source: the organisation's clean-code and code-gen skills; checked by: reviewer agent)

Naming: names show intent; booleans start is/has/can/should; functions are verb phrases; no abbreviations except id, url, ctx, err, cfg, req, res; no one-letter names except loop indices; no type prefixes.
Functions: at most 30 lines; one job (if the name needs "and", split); at most 4-5 parameters (else group into an object); no boolean flag parameters (split in two); early returns instead of deep nesting.
Constants: no numeric literals in logic except 0, 1, -1; no repeated string literals; timeouts, limits and endpoints come from config or env vars.
Errors: never swallow an error silently; no exceptions for normal control flow; add context when re-raising; always release resources (with / defer / try-with-resources).
Docs: comment the WHY not the WHAT; public APIs documented; no commented-out code; no TODO in commits.
Dead code: delete unused variables, functions, imports and types.
Design: DRY for business logic; SOLID (single responsibility, depend on abstractions, inject dependencies); KISS and YAGNI (no premature abstraction); composition over inheritance; keep data access behind a repository, never in controllers or handlers.
Code-gen hard rules: strict typing (no `any` in TS, no implicit Any in Python, full annotations in Go); errors handled explicitly, no bare `except:`, no ignored `err`; no hardcoded secrets; parameterised queries only; validate input at boundaries (HTTP handlers, CLI args, public functions).
Tests: for each unit cover the happy path, invalid or missing input, the error path and boundary values. Name tests by behaviour ("should ...").

### org-python.md
# Clean code, Python (house rules; source: the organisation's clean-code skill, python rules; checked by: reviewer agent)

Naming: snake_case for variables, functions, modules; PascalCase classes; UPPER_SNAKE_CASE module constants; `_private`; never shadow built-ins (list, dict, type, id, input, filter, map).
Functions: at most 25 lines (excluding docstring); at most 4 parameters (else a dataclass or TypedDict); no mutable default arguments (`def f(items=None): items = items or []`); no nested functions deeper than 2 levels.
Types: every parameter and return value annotated; `T | None` for nullable; prefer Sequence/Mapping in signatures; no `Any` except at an untyped third-party boundary; dataclass, TypedDict or pydantic for structured data, never plain dict for domain objects; `Final` for constants.
Errors: never bare `except:`; catch the most specific exception; never swallow silently (log at least); `raise ... from err`; custom exceptions inherit from a project base exception; use `with` for files, locks and connections.
Constants: no numeric literals except 0, 1, -1 and slice indices; repeated strings become constants or an Enum.
Docs: docstrings (Google style) on public functions, classes and modules; no docstrings that just repeat the name.
Style: f-strings; pathlib over os.path; comprehensions where readable; no wildcard imports; imports ordered stdlib, third-party, internal with blank lines between; `__all__` in public modules.

### security.md
# Security standards (checked by: secret_scan in the gate + reviewer agent)

- No passwords, API keys, tokens or private keys in code, tests, config or commit messages. Read them from environment variables.
- Validate and sanitize all external input. Use parameterized queries; never build SQL by string concatenation.
- Never log secrets or personal data.
- No client code or client data in this repo, ever.

### testing.md
# Testing standards (checked by: QA agent writes them, gate runs them)

- Tests come from the ticket's acceptance criteria and the contract, not from reading the implementation.
- Test through public interfaces only.
- Cover the happy path, empty/zero/invalid input, and error paths named in the ticket.
- Match the repo's existing test framework, folder and naming.
- Tests must be deterministic: no real network, no clock or randomness without control.
- For UI work: check phone-size and desktop layouts, the main click path, and keyboard access where tooling allows.

## CONTRACT
docs/factory-push-check.md exists.

## GATE RESULT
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
