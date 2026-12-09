"""Tests de l'exercice « Bilan de la journée et copie de prix »."""

import pytest
from exercice import apply_promo_copy, sales_summary


def test_sales_summary_nominal():
    amounts = [1200, 500, 2500, 800]
    result = sales_summary(amounts)
    assert result == [4, 500, 2500, 5000], (
        f"Pour {amounts}, attendu [4, 500, 2500, 5000], obtenu {result!r}."
    )


def test_sales_summary_un_element():
    result = sales_summary([1500])
    assert result == [1, 1500, 1500, 1500], (
        f"Pour [1500], attendu [1, 1500, 1500, 1500], obtenu {result!r}."
    )


def test_sales_summary_vide():
    with pytest.raises(ValueError, match="vide"):
        sales_summary([])


def test_apply_promo_copy_nominal():
    original = [1000, 2500, 400]
    result = apply_promo_copy(original, 500)
    assert result == [500, 2000, 0], (
        f"Avec une réduction de 500 sur [1000, 2500, 400], attendu [500, 2000, 0], obtenu {result!r}."
    )
    assert original == [1000, 2500, 400], (
        f"La liste d'origine ne doit pas être modifiée, mais vaut maintenant {original!r}."
    )


def test_apply_promo_copy_sans_reduction_et_vide():
    original = [750, 1250]
    result = apply_promo_copy(original, 0)
    assert result == [750, 1250], "Avec discount=0, les prix doivent rester identiques."
    assert result is not original, (
        "apply_promo_copy doit toujours renvoyer une nouvelle liste, pas la référence originale."
    )
    assert apply_promo_copy([], 200) == [], "Sur une liste vide, attendu []."


def test_apply_promo_copy_plancher_zero():
    result = apply_promo_copy([300, 300], 300)
    assert result == [0, 0], f"Un prix égal à la réduction doit donner 0, obtenu {result!r}."


def test_apply_promo_copy_discount_negatif():
    with pytest.raises(ValueError):
        apply_promo_copy([1000, 2000], -100)
