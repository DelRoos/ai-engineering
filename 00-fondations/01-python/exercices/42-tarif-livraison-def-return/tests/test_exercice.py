"""Tests de l'exercice « Calculer des tarifs de livraison »."""

import pytest
from exercice import (
    calculate_delivery_fee,
    format_receipt,
    is_free_delivery,
)


def test_calculate_delivery_fee_nominal_et_limites():
    fee_long = calculate_delivery_fee(4.5, 350)
    assert fee_long == 1575, (
        f"Pour 4.5 km à 350 FCFA/km, attendu 1575, obtenu {fee_long!r}."
    )
    fee_round = calculate_delivery_fee(2.35, 250)
    assert fee_round == 588, (
        f"Pour 2.35 km à 250 FCFA/km (587.5 arrondi), attendu 588, obtenu {fee_round!r}."
    )
    fee_min = calculate_delivery_fee(1.2, 300)
    assert fee_min == 500, (
        f"Le tarif minimum doit être 500 FCFA (1.2 * 300 = 360 < 500), obtenu {fee_min!r}."
    )
    fee_zero = calculate_delivery_fee(0.0, 250)
    assert fee_zero == 500, (
        f"Pour 0 km, le tarif minimum de 500 FCFA doit s'appliquer, obtenu {fee_zero!r}."
    )
    fee_short = calculate_delivery_fee(0.5, 1200)
    assert fee_short == 600, (
        f"Pour 0.5 km à 1200 FCFA/km, attendu 600, obtenu {fee_short!r}."
    )
    assert calculate_delivery_fee(600.0, 1) == 600, (
        "Un tarif au kilomètre de 1 FCFA est valide et doit renvoyer 600."
    )
    with pytest.raises(ValueError):
        calculate_delivery_fee(-0.5, 300)
    with pytest.raises(ValueError):
        calculate_delivery_fee(2.0, 0)
    with pytest.raises(ValueError):
        calculate_delivery_fee(2.0, -100)


def test_is_free_delivery_nominal_et_seuil():
    assert is_free_delivery(15000, 10000) is True, (
        "15000 >= 10000 doit renvoyer True."
    )
    assert is_free_delivery(10000, 10000) is True, (
        "Quand la commande atteint exactement le seuil (10000 == 10000), la livraison est gratuite (True)."
    )
    assert is_free_delivery(9999, 10000) is False, (
        "9999 < 10000 doit renvoyer False."
    )
    assert is_free_delivery(0, 0) is True, (
        "Avec montant 0 et seuil 0, is_free_delivery doit renvoyer True."
    )
    with pytest.raises(ValueError):
        is_free_delivery(-100, 5000)
    with pytest.raises(ValueError):
        is_free_delivery(5000, -1)


def test_format_receipt():
    receipt = format_receipt("Ousmane", 3250)
    assert receipt == "Client : Ousmane | Total : 3250 FCFA", (
        f"Format de reçu inattendu : attendu 'Client : Ousmane | Total : 3250 FCFA', obtenu {receipt!r}."
    )
    receipt2 = format_receipt("Mariama", 500)
    assert receipt2 == "Client : Mariama | Total : 500 FCFA", (
        f"Format de reçu inattendu : obtenu {receipt2!r}."
    )
