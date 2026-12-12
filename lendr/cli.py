from __future__ import annotations

import argparse
import sys
from datetime import date
from pathlib import Path

from . import config
from .errors import LendrError
from .models import Book, Member
from .service import Library
from .store import Store


def _build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(prog="lendr")
    p.add_argument("--db", default=config.DB_PATH)
    p.add_argument("--today", default=None, help="YYYY-MM-DD, defaults to today")
    sub = p.add_subparsers(dest="cmd", required=True)
    b = sub.add_parser("add-book")
    b.add_argument("id"), b.add_argument("title"), b.add_argument("price_cents", type=int)
    b.add_argument("--copies", type=int, default=1)
    m = sub.add_parser("add-member")
    m.add_argument("id"), m.add_argument("name")
    m.add_argument("--tier", default="standard")
    for name in ("checkout", "return"):
        c = sub.add_parser(name)
        c.add_argument("book_id"), c.add_argument("member_id")
    sub.add_parser("overdue")
    f = sub.add_parser("fines")
    f.add_argument("member_id")
    return p


def main(argv: list[str] | None = None) -> int:
    args = _build_parser().parse_args(argv)
    db = Path(args.db)
    store = Store.load(db) if db.exists() else Store()
    lib = Library(store)
    today = date.fromisoformat(args.today) if args.today else date.today()
    try:
        if args.cmd == "add-book":
            lib.add_book(Book(args.id, args.title, args.price_cents, args.copies))
        elif args.cmd == "add-member":
            lib.add_member(Member(args.id, args.name, args.tier))
        elif args.cmd == "checkout":
            loan = lib.checkout(args.book_id, args.member_id, today)
            print(f"due {loan.due.isoformat()}")
        elif args.cmd == "return":
            lib.return_book(args.book_id, args.member_id, today)
        elif args.cmd == "overdue":
            for loan in lib.overdue(today):
                print(f"{loan.member_id} {loan.book_id} due {loan.due.isoformat()}")
        elif args.cmd == "fines":
            print("fines are not implemented yet")
            return 2
    except LendrError as exc:
        print(f"error: {exc}", file=sys.stderr)
        return 1
    store.save(db)
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
