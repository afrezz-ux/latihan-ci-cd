from main import kurang, tambah


def test_tambah() -> None:
    assert tambah(1, 2) == 3


def test_kurang() -> None:
    assert kurang(5, 3) == 2
