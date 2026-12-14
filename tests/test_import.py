import ruo_graphics


def test_version_is_exposed() -> None:
    assert ruo_graphics.version() == "0.1.0"
