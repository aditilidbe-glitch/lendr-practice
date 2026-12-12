
### 2026-12-12 15:29:44 | gate
<!-- decision {"time": "2026-12-12 15:29:44", "kind": "gate", "task": "", "what": "3 test(s) already failing before any change: tests.test_checkout::test_due_date_is_14_days_after_checkout, tests.test_overdue::test_overdue_ignores_returned_loans, tests.test_store::test_round_trip_keeps_returned_date", "chosen": "tolerate baseline failures", "why": "they may stay failing, but every test that passed must keep passing"} -->
- **What:** 3 test(s) already failing before any change: tests.test_checkout::test_due_date_is_14_days_after_checkout, tests.test_overdue::test_overdue_ignores_returned_loans, tests.test_store::test_round_trip_keeps_returned_date
- **Chosen:** tolerate baseline failures
- **Why:** they may stay failing, but every test that passed must keep passing
