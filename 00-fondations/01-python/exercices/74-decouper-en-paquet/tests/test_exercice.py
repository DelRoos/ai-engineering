"""Tests de l'exercice « Découper une boutique en paquet Python »."""

import pytest
import sandaga_shop
from sandaga_shop import Product, calculate_line_total, daily_summary, format_fcfa
from sandaga_shop.models import Product as ModelProduct
from sandaga_shop.pricing import (
    calculate_line_total as pricing_total,
)
from sandaga_shop.pricing import (
    format_fcfa as pricing_format,
)
from sandaga_shop.reports import daily_summary as reports_summary


def test_exports_et_structure_paquet():
    assert set(sandaga_shop.__all__) == {
        "Product",
        "calculate_line_total",
        "daily_summary",
        "format_fcfa",
    }, f"__all__ inattendu dans sandaga_shop : {sandaga_shop.__all__!r}."
    assert Product is ModelProduct, "Product doit venir de sandaga_shop.models."
    assert calculate_line_total is pricing_total, (
        "calculate_line_total doit venir de sandaga_shop.pricing."
    )
    assert format_fcfa is pricing_format, (
        "format_fcfa doit venir de sandaga_shop.pricing."
    )
    assert daily_summary is reports_summary, (
        "daily_summary doit venir de sandaga_shop.reports."
    )
    assert format_fcfa(Product("Test", 50).unit_price) == "50 FCFA", (
        "Les symboles réexportés par sandaga_shop doivent être fonctionnels."
    )


def test_product_validation_et_attributs():
    with pytest.raises(ValueError):
        Product("", 250)
    with pytest.raises(ValueError):
        Product("   ", 250)
    with pytest.raises(ValueError):
        Product("Jus de bissap", 0)
    with pytest.raises(ValueError):
        Product("Jus de bissap", -50)

    min_prod = Product("  Fataya  ", 1)
    assert min_prod.name == "Fataya", (
        f"Le nom doit être nettoyé des espaces ('Fataya'), obtenu {min_prod.name!r}."
    )
    assert min_prod.unit_price == 1, (
        f"Un prix unitaire de 1 FCFA doit être accepté, obtenu {min_prod.unit_price!r}."
    )


def test_pricing_calcul_et_format():
    bissap = Product("Bissap", 175)

    with pytest.raises(TypeError):
        calculate_line_total("Bissap", 2)  # type: ignore[arg-type]
    with pytest.raises(ValueError):
        calculate_line_total(bissap, 0)
    with pytest.raises(ValueError):
        calculate_line_total(bissap, -3)
    with pytest.raises(ValueError):
        calculate_line_total(bissap, 2, discount_percent=-0.5)
    with pytest.raises(ValueError):
        calculate_line_total(bissap, 2, discount_percent=50.5)

    assert calculate_line_total(bissap, 1) == 175, (
        "Une quantité de 1 sans remise doit renvoyer le prix unitaire."
    )
    # 175 * 3 = 525 ; avec 15 % de remise -> 446.25 -> arrondi à 446
    discounted = calculate_line_total(bissap, 3, discount_percent=15.0)
    assert discounted == 446, (
        f"Total attendu 446 FCFA après remise de 15 %, obtenu {discounted!r}."
    )
    # Remise maximale de 50 % autorisée
    half = calculate_line_total(Product("Gnamakoudji", 300), 4, discount_percent=50.0)
    assert half == 600, f"Une remise de 50 % doit donner 600 FCFA, obtenu {half!r}."

    with pytest.raises(ValueError):
        format_fcfa(-1)
    assert format_fcfa(0) == "0 FCFA", (
        f"Format attendu '0 FCFA', obtenu {format_fcfa(0)!r}."
    )
    assert format_fcfa(950) == "950 FCFA", (
        f"Format attendu '950 FCFA', obtenu {format_fcfa(950)!r}."
    )
    assert format_fcfa(12500) == "12 500 FCFA", (
        f"Format attendu '12 500 FCFA', obtenu {format_fcfa(12500)!r}."
    )


def test_daily_summary():
    with pytest.raises(ValueError):
        daily_summary([])

    thiakry = Product("Thiakry", 500)
    pastel = Product("Pastel", 150)

    with pytest.raises(ValueError):
        daily_summary([(thiakry, 0)])

    summary = daily_summary([(thiakry, 4), (pastel, 10), (thiakry, 2)])
    assert summary == {"items_sold": 16, "total_fcfa": 4500}, (
        f"Synthèse attendue {{'items_sold': 16, 'total_fcfa': 4500}}, obtenu {summary!r}."
    )
