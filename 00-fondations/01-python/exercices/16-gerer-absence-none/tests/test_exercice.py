"""Tests de l'exercice « Gérer l'absence de valeur avec None »."""

from exercice import apply_discount, format_price


def test_format_price_none():
    result = format_price(None)
    assert result == "Prix non fixé", (
        f"Pour amount=None, attendu 'Prix non fixé', obtenu {result!r}. "
        "Pense à tester avec 'is None'."
    )


def test_format_price_zero():
    result = format_price(0)
    assert result == "0 FCFA", (
        f"Pour amount=0, attendu '0 FCFA', obtenu {result!r}. "
        "Attention : 0 n'est pas None, utilise 'if amount is None:' et non 'if not amount:'."
    )


def test_format_price_positif():
    result = format_price(1500)
    assert result == "1500 FCFA", (
        f"Pour amount=1500, attendu '1500 FCFA', obtenu {result!r}."
    )


def test_apply_discount_none():
    result = apply_discount(1200, None)
    assert result == 1200, (
        f"Pour price=1200 et discount=None, attendu 1200, obtenu {result!r}."
    )


def test_apply_discount_zero():
    result = apply_discount(800, 0)
    assert result == 800, (
        f"Pour price=800 et discount=0, attendu 800, obtenu {result!r}."
    )


def test_apply_discount_nominal():
    result = apply_discount(1500, 300)
    assert result == 1200, (
        f"Pour price=1500 et discount=300, attendu 1200, obtenu {result!r}."
    )


def test_apply_discount_depasse_prix():
    result = apply_discount(500, 900)
    assert result == 0, (
        f"Pour price=500 et discount=900, le prix ne peut pas être négatif : "
        f"attendu 0, obtenu {result!r}."
    )
