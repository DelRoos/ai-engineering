"""Tests de l'exercice « Éviter le piège des valeurs par défaut modifiables »."""

import pytest
from exercice import (
    add_item_to_basket,
    collect_tags,
    register_sale,
)


def test_add_item_to_basket_appels_independants():
    first = add_item_to_basket("Gombo")
    second = add_item_to_basket("Plantain")
    assert first == ["Gombo"], (
        f"Le premier panier ne doit pas être modifié par le second appel : attendu ['Gombo'], obtenu {first!r}."
    )
    assert second == ["Plantain"], (
        f"Le second panier doit être indépendant du premier : attendu ['Plantain'], obtenu {second!r}."
    )
    existing = ["Igname"]
    updated = add_item_to_basket("Macabo", existing)
    assert updated == ["Igname", "Macabo"], (
        f"Avec un panier existant, attendu ['Igname', 'Macabo'], obtenu {updated!r}."
    )


def test_register_sale_appels_independants_cumul_et_erreurs():
    ledger1 = register_sale("Savon", 3)
    ledger2 = register_sale("Huile", 2)
    assert ledger1 == {"Savon": 3}, (
        f"Le premier registre ne doit pas contenir les ventes du second : obtenu {ledger1!r}."
    )
    assert ledger2 == {"Huile": 2}, (
        f"Le second registre doit être neuf : attendu {{'Huile': 2}}, obtenu {ledger2!r}."
    )
    register_sale("Huile", 5, ledger2)
    assert ledger2 == {"Huile": 7}, (
        f"Deux ventes du même produit doivent se cumuler (2 + 5 = 7), obtenu {ledger2!r}."
    )
    assert register_sale("Sucre", 1) == {"Sucre": 1}, (
        "Une quantité de 1 doit être acceptée."
    )
    with pytest.raises(ValueError):
        register_sale("Savon", 0)
    with pytest.raises(ValueError):
        register_sale("Savon", -2)


def test_collect_tags_appels_independants():
    tags1 = collect_tags(["bio", "local"])
    tags2 = collect_tags(["frais"])
    assert tags1 == {"bio", "local"}, (
        f"Le premier ensemble doit rester {{'bio', 'local'}}, obtenu {tags1!r}."
    )
    assert tags2 == {"frais"}, (
        f"Le second ensemble doit être indépendant : attendu {{'frais'}}, obtenu {tags2!r}."
    )
    existing = {"sec"}
    merged = collect_tags(["local", "sec"], existing)
    assert merged == {"sec", "local"}, (
        f"Avec un ensemble existant, attendu {{'sec', 'local'}}, obtenu {merged!r}."
    )
