"""Tests de l'exercice « Lecture et saisies sécurisées »."""

from exercice import parse_int_or_default, safe_unit_price, sum_valid_amounts


def test_parse_int_or_default_valides_et_erreurs():
    res_espace = parse_int_or_default("  1750  ")
    assert res_espace == 1750, (
        f"parse_int_or_default('  1750  ') doit renvoyer 1750, obtenu {res_espace!r}. "
        "Pense à nettoyer les espaces avec .strip()."
    )

    res_neg = parse_int_or_default("-42", default=10)
    assert res_neg == -42, (
        f"parse_int_or_default('-42', default=10) doit renvoyer -42, obtenu {res_neg!r}."
    )

    res_mot = parse_int_or_default("douze", default=99)
    assert res_mot == 99, (
        f"Sur une chaîne non numérique, parse_int_or_default doit renvoyer default (99), "
        f"obtenu {res_mot!r}."
    )

    res_none = parse_int_or_default(None, default=-1)
    assert res_none == -1, (
        f"Sur None, parse_int_or_default doit attraper TypeError et renvoyer -1, "
        f"obtenu {res_none!r}."
    )

    res_defaut = parse_int_or_default("")
    assert res_defaut == 0, (
        f"Par défaut, une chaîne vide doit renvoyer 0, obtenu {res_defaut!r}."
    )


def test_safe_unit_price_calcul_et_exceptions():
    prix = safe_unit_price("2500", "3")
    assert prix == 833.33, (
        f"2500 / 3 arrondi à 2 décimales doit valoir 833.33, obtenu {prix!r}."
    )

    prix_float = safe_unit_price(1500.0, 4)
    assert prix_float == 375.0, (
        f"1500.0 / 4 doit valoir 375.0, obtenu {prix_float!r}."
    )

    assert safe_unit_price(1000, 0) is None, (
        "Une division par zéro (quantity=0) doit renvoyer None."
    )
    assert safe_unit_price("1000", "0.0") is None, (
        "Une quantité nulle en chaîne ('0.0') doit renvoyer None."
    )
    assert safe_unit_price("invalide", 2) is None, (
        "Un montant non numérique doit renvoyer None (ValueError)."
    )
    assert safe_unit_price(1000, None) is None, (
        "Une quantité None doit renvoyer None (TypeError)."
    )


def test_sum_valid_amounts_cles_et_valeurs_mixtes():
    releves = [
        {"montant": "1200", "ville": "Dakar"},
        {"montant": "abc", "ville": "Thiès"},
        {"autre": "500"},
        {"montant": "  850 ", "ville": "Saint-Louis"},
        {"montant": None},
        {"montant": 300},
    ]
    total = sum_valid_amounts(releves, "montant")
    assert total == 2350, (
        f"La somme des montants valides (1200 + 850 + 300) doit valoir 2350, "
        f"obtenu {total!r}. Ignore KeyError, ValueError et TypeError."
    )

    assert sum_valid_amounts([], "montant") == 0, (
        "Une liste vide doit renvoyer 0."
    )
    assert sum_valid_amounts([{"montant": "x"}], "montant") == 0, (
        "Si aucune entrée n'est valide, la somme doit valoir 0."
    )
