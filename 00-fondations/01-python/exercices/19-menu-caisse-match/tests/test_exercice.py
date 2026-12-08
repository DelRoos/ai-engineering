"""Tests de l'exercice « Menu de caisse avec match / case »."""

import pytest
from exercice import describe_beignet_pack, get_payment_fee


def test_get_payment_fee_especes():
    for method in ("espèces", "  ESPECES "):
        result = get_payment_fee(method)
        assert result == 0, (
            f"Pour {method!r}, les frais doivent être 0 FCFA, obtenu {result!r}."
        )


def test_get_payment_fee_mobile_et_carte():
    assert get_payment_fee("Wave") == 100, "Pour 'Wave', attendu 100 FCFA."
    assert get_payment_fee("orange_money") == 150, "Pour 'orange_money', attendu 150 FCFA."
    assert get_payment_fee("  OM ") == 150, "Pour 'OM', attendu 150 FCFA."
    assert get_payment_fee("carte") == 300, "Pour 'carte', attendu 300 FCFA."


def test_get_payment_fee_inconnu():
    for unknown in ("cheque", "", "bitcoin"):
        with pytest.raises(ValueError):
            get_payment_fee(unknown)


def test_describe_beignet_pack_valides():
    assert describe_beignet_pack("s") == "Petit sachet (5 beignets) — 500 FCFA", (
        "Pour 's', attendu 'Petit sachet (5 beignets) — 500 FCFA'."
    )
    assert describe_beignet_pack(" M ") == "Sachet moyen (12 beignets) — 1000 FCFA", (
        "Pour ' M ', attendu 'Sachet moyen (12 beignets) — 1000 FCFA'."
    )
    assert describe_beignet_pack("L") == "Grand sachet (25 beignets) — 2000 FCFA", (
        "Pour 'L', attendu 'Grand sachet (25 beignets) — 2000 FCFA'."
    )


def test_describe_beignet_pack_inconnu():
    for unknown in ("XL", "", "petit"):
        result = describe_beignet_pack(unknown)
        assert result == "Format inconnu", (
            f"Pour {unknown!r}, attendu 'Format inconnu', obtenu {result!r}."
        )
