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

<!-- factory:start -->
## Built by the software factory

See [FACTORY.md](FACTORY.md) for how this change was planned, built and checked, and [factory-logs/](factory-logs/) for every prompt, handoff and decision.
<!-- factory:end -->
