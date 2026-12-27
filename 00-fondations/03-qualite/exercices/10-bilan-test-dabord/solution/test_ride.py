"""Tests du prix d'une course, écrits d'après la règle de l'énoncé."""

import pytest
from ride import compute_fare


@pytest.mark.parametrize(
    "distance_m, start_hour, expected",
    [
        # Cas normaux
        pytest.param(5_300, 14, 750, id="usual_day"),
        pytest.param(5_300, 23, 950, id="usual_night"),
        # Les distances acceptées, au bord
        pytest.param(1, 10, 250, id="shortest_ride"),
        pytest.param(15_000, 10, 1_650, id="longest_ride"),
        # Le passage au kilomètre suivant
        pytest.param(2_000, 10, 350, id="exactly_two_km"),
        pytest.param(2_001, 10, 450, id="third_km_started"),
        # Le début et la fin de la nuit
        pytest.param(1_200, 21, 350, id="last_evening_hour"),
        pytest.param(1_200, 22, 550, id="first_night_hour"),
        pytest.param(1_200, 4, 550, id="last_night_hour"),
        pytest.param(1_200, 5, 350, id="first_morning_hour"),
    ],
)
def test_fare(distance_m, start_hour, expected):
    """Une course acceptée a le prix de la règle."""
    assert compute_fare(distance_m, start_hour) == expected


@pytest.mark.parametrize("distance_m", [0, 15_001])
def test_refused_distance(distance_m):
    """Une distance trop courte ou trop longue est refusée."""
    with pytest.raises(ValueError, match="distance refusée"):
        compute_fare(distance_m, 10)
