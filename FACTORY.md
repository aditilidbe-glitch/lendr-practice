# FACTORY.md

## How the factory works

A Python program drives free/open models through a fixed pipeline; every step is logged in `factory-logs/`.

1. **Scan**: detect the stack and test command, run the existing tests once to record a baseline.
2. **Plan**: a manager agent turns the ticket into a spec, an interface contract and small tasks with testable acceptance criteria. If the ticket is genuinely ambiguous it asks the human, waits, then takes its stated default.
3. **Per task**: a builder agent writes the code; a QA agent writes tests from the ticket without seeing the code; a second QA agent writes hidden acceptance tests that are moved to a vault outside the repo, so the builder never sees them.
4. **Script gate** (no model): the full test suite must pass, no test that passed before may fail (regression by count and test name), the hidden tests must pass, and the diff must be free of secrets.
5. **Review**: a reviewer agent reads the diff and approves or rejects with concrete issues; rejections go back to the builder.
6. **Commit and push** each approved task. Throughout, Factory Floor heartbeats report the current station and progress.

## How it tested itself

- Script gate runs: 1 (0 failed and sent work back)
- Hidden acceptance test runs: 0 (0 failed)
- Reviewer verdicts: 1 approved, 0 rejected
- Tests passing at baseline: 7 (failing 3); now: 8 (failing 3)
- Tasks done: 1 of 1; commits: 1

## Decisions

- **gate**: 3 test(s) already failing before any change: tests.test_checkout::test_due_date_is_14_days_after_checkout, tests.test_overdue::test_overdue_ignores_returned_loans, tests.test_store::test_round_trip.... Chose: tolerate baseline failures. Why: they may stay failing, but every test that passed must keep passing

## Where it got stuck

No task got stuck and every coding-agent run exited cleanly.
- Human interventions: 0

## Cost and time

Elapsed 0m 11s (first to last metric); coding-agent time 0.0s over 3 runs. Tokens by model/role: manager: 10 in / 10 out; reviewer: 10 in / 10 out.
