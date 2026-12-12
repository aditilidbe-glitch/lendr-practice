from datetime import date

from lendr.store import Store

D = date(2026, 1, 1)


def test_round_trip_books_and_members(lib, tmp_path):
    path = tmp_path / "db.json"
    lib.store.save(path)
    again = Store.load(path)
    assert again.books["b1"].title == "Dune"
    assert again.members["m2"].name == "Ben"


def test_round_trip_keeps_returned_date(lib, tmp_path):
    lib.checkout("b1", "m1", D)
    lib.return_book("b1", "m1", date(2026, 1, 5))
    path = tmp_path / "db.json"
    lib.store.save(path)
    assert Store.load(path).loans[0].returned == date(2026, 1, 5)
