from main import kurang, tambah


def test_tambah() -> None:
    assert tambah(1, 2) == 3


def test_kurang() -> None:
    assert kurang(5, 3) == 2


def test_tambah_dengan_nol() -> None:
    assert tambah(2, 0) == 2


def test_tambah_hasil_yang_diharapkan() -> None:
    assert tambah(2, 3) == 5
