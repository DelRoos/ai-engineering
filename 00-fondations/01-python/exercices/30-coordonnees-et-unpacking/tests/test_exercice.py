"""Tests de l'exercice « Fiches de livraison avec des tuples et unpacking »."""

import pytest
from exercice import create_lot, lot_total, unpack_summary


def test_create_lot_nominal():
    result = create_lot("  Farine de mil  ", 12, 450)
    assert result == ("Farine de mil", 12, 450), (
        f"Attendu ('Farine de mil', 12, 450), obtenu {result!r}."
    )
    assert isinstance(result, tuple), (
        f"Le lot doit être un tuple, pas {type(result).__name__}."
    )


def test_create_lot_prix_nul_autorise():
    result = create_lot("Échantillon bissap", 1, 0)
    assert result == ("Échantillon bissap", 1, 0), (
        f"Un prix unitaire de 0 FCFA doit être accepté, obtenu {result!r}."
    )


def test_create_lot_invalides():
    with pytest.raises(ValueError):
        create_lot("   ", 5, 300)
    with pytest.raises(ValueError):
        create_lot("Sucre", 0, 600)
    with pytest.raises(ValueError):
        create_lot("Sucre", -2, 600)
    with pytest.raises(ValueError):
        create_lot("Sucre", 2, -50)


def test_lot_total_nominal():
    lot = ("Huile d'arachide", 4, 1250)
    result = lot_total(lot)
    assert result == ("Huile d'arachide", 5000), (
        f"Pour le lot {lot}, attendu ('Huile d'arachide', 5000), obtenu {result!r}."
    )
    assert isinstance(result, tuple), (
        f"lot_total doit renvoyer un tuple, pas {type(result).__name__}."
    )


def test_lot_total_prix_nul():
    lot = ("Sachet", 10, 0)
    result = lot_total(lot)
    assert result == ("Sachet", 0), (
        f"Pour un prix unitaire de 0, attendu ('Sachet', 0), obtenu {result!r}."
    )


def test_unpack_summary_nominal():
    lots = [
        ("Beignet", 20, 100),
        ("Bissap", 15, 250),
        ("Gnamakoudji", 5, 300),
    ]
    result = unpack_summary(lots)
    assert result == (40, 7250), (
        f"Pour {lots}, attendu (40, 7250), obtenu {result!r}."
    )
    assert isinstance(result, tuple), (
        f"unpack_summary doit renvoyer un tuple, pas {type(result).__name__}."
    )


def test_unpack_summary_liste_vide():
    result = unpack_summary([])
    assert result == (0, 0), (
        f"Pour une liste de lots vide, attendu (0, 0), obtenu {result!r}."
    )
