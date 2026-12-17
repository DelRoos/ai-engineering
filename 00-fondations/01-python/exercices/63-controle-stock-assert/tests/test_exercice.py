"""Tests de l'exercice « Contrôle de stock et invariants avec assert »."""

import pytest
from exercice import compute_discount_price, merge_stock_batches, transfer_stock


def test_compute_discount_price_bornes_et_erreurs():
    assert compute_discount_price(2000, 15) == 1700, (
        "2000 FCFA avec 15 % de remise doit donner 1700."
    )
    prix_tronque = compute_discount_price(155, 10)
    assert prix_tronque == 139 and isinstance(prix_tronque, int), (
        f"155 FCFA avec 10 % de remise doit donner l'entier 139 (division entière //), "
        f"obtenu {prix_tronque!r}."
    )
    assert compute_discount_price(1500, 0) == 1500, (
        "Une remise de 0 % (borne incluse) doit laisser le prix à 1500."
    )
    assert compute_discount_price(1500, 100) == 0, (
        "Une remise de 100 % (borne incluse) doit donner 0."
    )
    assert compute_discount_price(0, 25) == 0, (
        "Un prix initial de 0 FCFA doit rester à 0."
    )

    with pytest.raises(ValueError):
        compute_discount_price(-50, 10)
    with pytest.raises(ValueError):
        compute_discount_price(1000, -1)
    with pytest.raises(ValueError):
        compute_discount_price(1000, 101)


def test_merge_stock_batches_cumul_et_validations():
    lots = [
        (" Beignets ", 30),
        ("Bissap", 15),
        ("Beignets", 20),
        ("Gingembre", 0),
    ]
    res = merge_stock_batches(lots)
    assert res == {"Beignets": 50, "Bissap": 15, "Gingembre": 0}, (
        f"Cumul attendu {{'Beignets': 50, 'Bissap': 15, 'Gingembre': 0}}, obtenu {res!r}."
    )

    assert merge_stock_batches([]) == {}, (
        "Une liste de lots vide doit renvoyer {}."
    )

    with pytest.raises(AssertionError):
        merge_stock_batches(("Beignets", 10))  # type: ignore[arg-type]

    with pytest.raises(ValueError):
        merge_stock_batches([("   ", 5)])

    with pytest.raises(ValueError):
        merge_stock_batches([("Bissap", -2)])


def test_transfer_stock_immutabilite_et_erreurs():
    initial = {"Attiéké": 40, "Alloco": 25}
    apres = transfer_stock(initial, "Attiéké", 15)

    assert apres == {"Attiéké": 25, "Alloco": 25}, (
        f"Après transfert de 15 Attiéké, le stock doit valoir {{'Attiéké': 25, 'Alloco': 25}}, "
        f"obtenu {apres!r}."
    )
    assert initial == {"Attiéké": 40, "Alloco": 25}, (
        "Le dictionnaire d'origine ne doit pas être modifié sur place."
    )

    unitaire = transfer_stock(initial, "Attiéké", 1)
    assert unitaire["Attiéké"] == 39, (
        "Transférer 1 unité (plus petite quantité valide) doit laisser 39."
    )

    vide = transfer_stock(initial, "Alloco", 25)
    assert vide["Alloco"] == 0, (
        "Transférer exactement tout le stock disponible (25 sur 25) doit être autorisé et laisser 0."
    )

    with pytest.raises(KeyError):
        transfer_stock(initial, "Garba", 5)
    with pytest.raises(KeyError):
        transfer_stock(initial, "Garba", 0)
    with pytest.raises(ValueError):
        transfer_stock(initial, "Attiéké", 0)
    with pytest.raises(ValueError):
        transfer_stock(initial, "Attiéké", -3)
    with pytest.raises(ValueError):
        transfer_stock(initial, "Alloco", 26)
