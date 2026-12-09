"""Tests de l'exercice « Fiches de récolte avec namedtuple et comparaison de séquences »."""

import pytest
from exercice import (
    Harvest,
    best_ranked_team,
    compare_batches,
    create_harvest,
    total_harvest_value,
)


def test_create_harvest_et_attributs():
    h = create_harvest("Café", 40, 1500)
    assert isinstance(h, Harvest), f"Attendu un objet Harvest, obtenu {type(h)}."
    assert h.product == "Café" and h.kg == 40 and h.price_per_kg == 1500, (
        f"Attributs inattendus pour Harvest : obtenu {h!r}."
    )
    assert h[0] == "Café" and h[1] == 40 and h[2] == 1500, (
        "Un namedtuple doit aussi rester indexable comme un tuple."
    )
    h_zero = create_harvest("Cacao", 0, 0)
    assert h_zero.kg == 0 and h_zero.price_per_kg == 0, (
        "Une masse ou un prix égal à 0 doit être accepté."
    )


def test_create_harvest_erreurs():
    with pytest.raises(ValueError):
        create_harvest("", 10, 500)
    with pytest.raises(ValueError):
        create_harvest("Cacao", -1, 500)
    with pytest.raises(ValueError):
        create_harvest("Cacao", 10, -1)


def test_total_harvest_value_nominal_et_vide():
    harvests = [
        Harvest("Cacao", 15, 1200),
        Harvest("Poivre", 4, 3500),
    ]
    total = total_harvest_value(harvests)
    assert total == 32000, f"Valeur totale attendue 32000 FCFA, obtenu {total!r}."
    assert total_harvest_value([]) == 0, (
        "Pour une liste vide de récoltes, la valeur totale doit valoir 0."
    )


def test_compare_batches_nominal_et_limites():
    assert compare_batches([10, 20], [10, 25]) == -1, (
        "[10, 20] doit être inférieur à [10, 25] (-1)."
    )
    assert compare_batches((10, 30), (10, 25)) == 1, (
        "(10, 30) doit être supérieur à (10, 25) (1)."
    )
    assert compare_batches([10, 20], (10, 20)) == 0, (
        "[10, 20] et (10, 20) ont les mêmes éléments : attendu 0."
    )
    assert compare_batches([10, 20], [10, 20, 1]) == -1, (
        "Une séquence préfixe plus courte doit être inférieure (-1)."
    )
    assert compare_batches((5, 0), [4, 99]) == 1, (
        "La comparaison s'arrête au premier élément différent (5 > 4 -> 1)."
    )


def test_best_ranked_team_nominal_et_erreur():
    teams = [
        (18, 4, "Canon Yaoundé"),
        (21, 3, "Coton Sport"),
        (21, 7, "Aigle Royal"),
    ]
    best = best_ranked_team(teams)
    assert best == (21, 7, "Aigle Royal"), (
        f"Meilleure équipe attendue (21, 7, 'Aigle Royal'), obtenu {best!r}."
    )
    with pytest.raises(ValueError, match="vide"):
        best_ranked_team([])
