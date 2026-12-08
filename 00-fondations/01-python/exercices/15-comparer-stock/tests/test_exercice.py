"""Tests de l'exercice « Comparer le stock et décider »."""

from exercice import classify_stock, is_stock_sufficient


def test_is_stock_sufficient_au_dessus():
    result = is_stock_sufficient(35, 25)
    assert result is True, (
        f"Pour quantity=35 et minimum=25, attendu True, obtenu {result!r}. "
        "Vérifie la comparaison quantity >= minimum."
    )


def test_is_stock_sufficient_egal_seuil():
    result = is_stock_sufficient(20)
    assert result is True, (
        f"Pour quantity=20 et le minimum par défaut (20), attendu True, obtenu {result!r}. "
        "Attention à utiliser >= et non >."
    )


def test_is_stock_sufficient_en_dessous():
    result = is_stock_sufficient(19)
    assert result is False, (
        f"Pour quantity=19 et minimum=20, attendu False, obtenu {result!r}."
    )


def test_classify_stock_rupture():
    for qty in (0, -3):
        result = classify_stock(qty)
        assert result == "rupture", (
            f"Pour quantity={qty}, attendu 'rupture', obtenu {result!r}."
        )


def test_classify_stock_faible():
    for qty in (1, 19):
        result = classify_stock(qty)
        assert result == "faible", (
            f"Pour quantity={qty}, attendu 'faible', obtenu {result!r}. "
            "Le niveau 'faible' couvre de 1 à 19 inclus."
        )


def test_classify_stock_normal():
    for qty in (20, 49):
        result = classify_stock(qty)
        assert result == "normal", (
            f"Pour quantity={qty}, attendu 'normal', obtenu {result!r}. "
            "Le niveau 'normal' couvre de 20 à 49 inclus."
        )


def test_classify_stock_abondant():
    for qty in (50, 120):
        result = classify_stock(qty)
        assert result == "abondant", (
            f"Pour quantity={qty}, attendu 'abondant', obtenu {result!r}. "
            "Le niveau 'abondant' commence à 50 inclus."
        )
