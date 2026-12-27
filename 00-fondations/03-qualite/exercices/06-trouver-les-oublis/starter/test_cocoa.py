"""Tests de cocoa.py : deux sont déjà écrits, les autres sont à toi.

Garde ces deux tests. Ajoute les tiens à la fin du fichier.
"""

from cocoa import compute_payment


def test_first_grade_sack():
    """Sac de première qualité : 70 x 1 000, plus la prime de 2 000."""
    assert compute_payment(70, 1, 7) == 72_000


def test_second_grade_sack():
    """Sac de deuxième qualité : 65 x 800, plus la prime de 2 000."""
    assert compute_payment(65, 2, 6) == 54_000
