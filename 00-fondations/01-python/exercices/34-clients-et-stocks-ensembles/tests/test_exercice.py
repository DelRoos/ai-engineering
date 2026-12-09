"""Tests de l'exercice « Clients et stocks avec des ensembles »."""

from exercice import combined_catalog, loyal_and_new_clients, unique_items


def test_unique_items_nominal_et_vides():
    items = ["  Bissap ", "Beignet", "Bissap", "   ", "", "  Ataya  "]
    result = unique_items(items)
    assert result == {"Bissap", "Beignet", "Ataya"}, (
        f"Pour {items}, attendu {{'Bissap', 'Beignet', 'Ataya'}}, obtenu {result!r}."
    )
    assert isinstance(result, set), (
        f"unique_items doit renvoyer un set, pas {type(result).__name__}."
    )
    assert unique_items([]) == set(), "Pour une liste vide, attendu set()."


def test_loyal_and_new_clients_nominal():
    day1 = ["Awa", "Moussa", "Awa", "Kadiatou"]
    day2 = ["Moussa", "Oumar", "Kadiatou", "Salif", "Oumar"]
    loyal, new_clients = loyal_and_new_clients(day1, day2)
    assert loyal == {"Moussa", "Kadiatou"}, (
        f"Clients fidèles attendus {{'Moussa', 'Kadiatou'}}, obtenu {loyal!r}."
    )
    assert new_clients == {"Oumar", "Salif"}, (
        f"Nouveaux clients du jour 2 attendus {{'Oumar', 'Salif'}}, obtenu {new_clients!r}."
    )


def test_loyal_and_new_clients_disjoints_et_vides():
    loyal, new_clients = loyal_and_new_clients(["Awa"], ["Binta"])
    assert loyal == set(), f"Aucun client en commun attendu, obtenu {loyal!r}."
    assert new_clients == {"Binta"}, f"Attendu {{'Binta'}}, obtenu {new_clients!r}."

    loyal_empty, new_empty = loyal_and_new_clients(["Awa"], [])
    assert loyal_empty == set() and new_empty == set(), (
        "Si day2 est vide, les deux ensembles doivent être vides."
    )


def test_combined_catalog_nominal_et_vide():
    sandaga = {"Beignet", "Bissap", "Bouye"}
    tilene = {"Bissap", "Gnamakoudji", "Ataya"}
    result = combined_catalog(sandaga, tilene)
    assert result == ["Ataya", "Beignet", "Bissap", "Bouye", "Gnamakoudji"], (
        f"Union triée inattendue : obtenu {result!r}."
    )
    assert isinstance(result, list), (
        f"combined_catalog doit renvoyer une list, pas {type(result).__name__}."
    )
    assert combined_catalog(set(), set()) == [], (
        "Pour deux ensembles vides, attendu une liste vide []."
    )
