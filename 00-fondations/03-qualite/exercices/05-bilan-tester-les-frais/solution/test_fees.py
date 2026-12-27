"""Tests des frais du guichet de Garoua, d'après la règle de l'énoncé."""

import pytest
from fees import compute_fee


@pytest.mark.parametrize(
    "amount, expected",
    [
        # Un cas normal par famille
        pytest.param(5_000, 100, id="usual_flat_fee"),
        pytest.param(25_000, 375, id="usual_rate"),
        pytest.param(300_000, 3_000, id="usual_capped_fee"),
        # Les cas limites acceptés
        pytest.param(1_000, 100, id="smallest_amount"),
        pytest.param(10_000, 100, id="last_flat_fee"),
        pytest.param(10_001, 151, id="first_rate"),
        pytest.param(400_000, 3_000, id="largest_amount"),
    ],
)
def test_fee(amount, expected):
    """Un montant accepté donne les frais de la grille."""
    assert compute_fee(amount) == expected


@pytest.mark.parametrize("amount", [999, 400_001])
def test_amount_out_of_limits(amount):
    """Un montant trop petit ou trop grand est refusé."""
    with pytest.raises(ValueError, match="montant hors limites"):
        compute_fee(amount)
