import lumex


def test_version_is_exposed() -> None:
    assert lumex.version() == "0.1.0"
