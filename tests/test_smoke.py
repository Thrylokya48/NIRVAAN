import nirvaan
from nirvaan import allocation, data, db, features, models, ui


def test_package_version() -> None:
    assert nirvaan.__version__


def test_layers_are_importable() -> None:
    for module in (data, features, models, allocation, db, ui):
        assert module.__name__.startswith("nirvaan.")
