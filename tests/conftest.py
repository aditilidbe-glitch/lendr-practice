import sys
from datetime import date
from pathlib import Path

import pytest

sys.path.insert(0, str(Path(__file__).resolve().parent.parent))

from lendr.models import Book, Member  # noqa: E402
from lendr.service import Library  # noqa: E402
from lendr.store import Store  # noqa: E402

D = date(2026, 1, 1)


@pytest.fixture
def lib():
    library = Library(Store())
    library.add_book(Book("b1", "Dune", 1500, copies=1))
    library.add_member(Member("m1", "Asha"))
    library.add_member(Member("m2", "Ben"))
    return library
