import egra


def test_version_is_exposed() -> None:
    assert egra.version() == "0.1.0"
