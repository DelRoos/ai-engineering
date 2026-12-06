"""Tests de l'exercice « Ticket de caisse avec les f-strings »."""

import pytest
from exercice import format_amount_fcfa, format_receipt


def test_format_amount_fcfa_milliers():
    result = format_amount_fcfa(45250)
    assert result == "45,250 FCFA", (
        f"Pour 45250, attendu '45,250 FCFA', obtenu {result!r}. "
        "Utilise le format :,.0f dans la f-string."
    )


def test_format_amount_fcfa_petit_et_arrondi():
    assert format_amount_fcfa(750) == "750 FCFA", "Pour 750, attendu '750 FCFA'."
    assert format_amount_fcfa(1200.4) == "1,200 FCFA", (
        "Pour 1200.4, attendu '1,200 FCFA' sans décimales."
    )


def test_format_receipt_nominal():
    result = format_receipt("Bissap", 12, 250.5)
    expected = (
        "Produit : Bissap       | Qté :  12\n"
        "Prix u. : 250.50 FCFA\n"
        "Total   : 3,006 FCFA"
    )
    assert result == expected, (
        f"Ticket incorrect.\nAttendu :\n{expected}\n\nObtenu :\n{result}"
    )


def test_format_receipt_zero():
    result_qty = format_receipt("Gingembre", 0, 150.0)
    expected_qty = (
        "Produit : Gingembre    | Qté :   0\n"
        "Prix u. : 150.00 FCFA\n"
        "Total   : 0 FCFA"
    )
    assert result_qty == expected_qty, (
        f"Pour une quantité nulle, attendu :\n{expected_qty}\n\nObtenu :\n{result_qty}"
    )

    result_price = format_receipt("Gingembre", 3, 0.0)
    expected_price = (
        "Produit : Gingembre    | Qté :   3\n"
        "Prix u. : 0.00 FCFA\n"
        "Total   : 0 FCFA"
    )
    assert result_price == expected_price, (
        f"Pour un prix nul, attendu :\n{expected_price}\n\nObtenu :\n{result_price}"
    )


def test_format_receipt_negatif():
    with pytest.raises(ValueError):
        format_receipt("Mangue", -1, 200)
    with pytest.raises(ValueError):
        format_receipt("Mangue", 2, -50.0)
