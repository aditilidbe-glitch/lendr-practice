from pathlib import Path


def test_note_exists():
    assert Path('docs/factory-push-check.md').is_file()
