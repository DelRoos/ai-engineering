"""Tests de l'exercice « Combiner des itinéraires avec itertools »."""

import pytest
from exercice import (
    driver_pairs,
    first_n_deliveries,
    merge_routes,
    schedule_slots,
)


def test_merge_routes_nominal_et_limites():
    routes = [["Ouagadougou", "Koudougou"], ["Bobo-Dioulasso"], []]
    result = merge_routes(routes)
    assert result == ["Ouagadougou", "Koudougou", "Bobo-Dioulasso"], (
        f"Fusion attendue ['Ouagadougou', 'Koudougou', 'Bobo-Dioulasso'], obtenu {result!r}."
    )
    assert merge_routes([]) == [], (
        "Pour une liste de tournées vide, merge_routes doit renvoyer []."
    )


def test_driver_pairs_nominal_et_limites():
    drivers = ["Issa", "Salif", "Mariam"]
    pairs = driver_pairs(drivers)
    assert pairs == [("Issa", "Salif"), ("Issa", "Mariam"), ("Salif", "Mariam")], (
        f"Binômes attendus [('Issa', 'Salif'), ('Issa', 'Mariam'), ('Salif', 'Mariam')], obtenu {pairs!r}."
    )
    assert driver_pairs(["Issa"]) == [], (
        "Avec un seul chauffeur, aucun binôme n'est possible : attendu []."
    )
    assert driver_pairs([]) == [], (
        "Avec zéro chauffeur, attendu []."
    )


def test_schedule_slots_nominal_et_vide():
    vehicles = ["Camion-1", "Fourgon-2"]
    periods = ["Matin", "Après-midi"]
    slots = schedule_slots(vehicles, periods)
    assert slots == [
        ("Camion-1", "Matin"),
        ("Camion-1", "Après-midi"),
        ("Fourgon-2", "Matin"),
        ("Fourgon-2", "Après-midi"),
    ], f"Créneaux attendus avec product(), obtenu {slots!r}."
    assert schedule_slots([], ["Matin"]) == [], (
        "Si la liste de véhicules est vide, le produit cartésien est []."
    )


def test_first_n_deliveries_nominal_et_limites():
    routes = [["Banfora", "Gaoua"], ["Dédougou", "Kaya"]]
    assert first_n_deliveries(routes, 3) == ["Banfora", "Gaoua", "Dédougou"], (
        "Les 3 premières livraisons doivent être ['Banfora', 'Gaoua', 'Dédougou']."
    )
    assert first_n_deliveries(routes, 0) == [], (
        "Avec n=0, first_n_deliveries doit renvoyer []."
    )
    assert first_n_deliveries(routes, 10) == ["Banfora", "Gaoua", "Dédougou", "Kaya"], (
        "Si n dépasse le total des livraisons, toutes les livraisons doivent être renvoyées."
    )
    assert first_n_deliveries([], 3) == [], (
        "Pour une liste de tournées vide, attendu []."
    )


def test_first_n_deliveries_erreur():
    with pytest.raises(ValueError, match="négatif"):
        first_n_deliveries([["Banfora"]], -1)


def test_homonymes_et_identifiant_repete():
    assert driver_pairs(["Abi-1", "Abi-2"]) == [("Abi-1", "Abi-2")], (
        "Deux chauffeurs peuvent porter le même prénom et avoir des identifiants différents."
    )
    with pytest.raises(ValueError):
        driver_pairs(["Abi", "Abi", "Fatou"])
