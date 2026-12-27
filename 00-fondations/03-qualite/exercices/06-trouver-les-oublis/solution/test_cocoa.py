"""Tests de cocoa.py : les sommes attendues sont calculées à la main."""

import pytest
from cocoa import compute_payment


def test_first_grade_sack():
    """Sac de première qualité : 70 x 1 000, plus la prime de 2 000."""
    assert compute_payment(70, 1, 7) == 72_000


def test_second_grade_sack():
    """Sac de deuxième qualité : 65 x 800, plus la prime de 2 000."""
    assert compute_payment(65, 2, 6) == 54_000


def test_too_wet_sack():
    """Ligne du raise : un sac à plus de 12 % est refusé."""
    with pytest.raises(ValueError, match="trop humide"):
        compute_payment(70, 1, 15)


def test_moist_sack():
    """Ligne de la retenue : 80 x (1 000 - 100), plus la prime de 2 000."""
    assert compute_payment(80, 1, 10) == 74_000


def test_light_sack():
    """Chemin sans la prime : 45 x 1 000, rien de plus."""
    assert compute_payment(45, 1, 7) == 45_000
