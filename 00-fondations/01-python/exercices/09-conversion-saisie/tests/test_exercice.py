"""Tests de l'exercice « Conversion de saisies et ticket »."""

import pytest
from exercice import format_line_total, parse_quantity


def test_parse_quantity_valide():
    result = parse_quantity("  18 ")
    assert result == 18 and isinstance(result, int), (
        f"Pour '  18 ', attendu l'entier 18, obtenu {result!r} ({type(result).__name__})."
    )


def test_parse_quantity_zero():
    assert parse_quantity("0") == 0, "La saisie '0' doit renvoyer 0."


def test_parse_quantity_invalide():
    for invalid in ["douze", "", "3.5", "-2"]:
        with pytest.raises(ValueError):
            parse_quantity(invalid)


def test_format_line_total_nominal():
    result = format_line_total(" 125.5 ", "4")
    assert result == "502.0" and isinstance(result, str), (
        f"Pour prix ' 125.5 ' et quantité '4', attendu '502.0', obtenu {result!r}."
    )


def test_format_line_total_arrondi():
    result = format_line_total("10.333", "3")
    assert result == "31.0", (
        f"Pour prix '10.333' et quantité '3', attendu '31.0', obtenu {result!r}."
    )


def test_format_line_total_prix_nul():
    result = format_line_total("0", "3")
    assert result == "0.0", (
        f"Pour un prix nul '0' et une quantité '3', attendu '0.0', obtenu {result!r}."
    )


def test_format_line_total_entrees_invalides():
    with pytest.raises(ValueError):
        format_line_total("abc", "2")
    with pytest.raises(ValueError):
        format_line_total("-50", "2")
    with pytest.raises(ValueError):
        format_line_total("100", "deux")
