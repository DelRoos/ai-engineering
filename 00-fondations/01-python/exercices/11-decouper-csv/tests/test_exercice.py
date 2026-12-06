"""Tests de l'exercice « Découper et recomposer une ligne CSV »."""

import pytest
from exercice import format_sale_summary, normalize_csv_line


def test_normalize_csv_line_nominal():
    result = normalize_csv_line("  mangue ; 250 ; 8  ")
    assert result == "mangue,250,8", (
        f"Pour '  mangue ; 250 ; 8  ', attendu 'mangue,250,8', obtenu {result!r}. "
        "Pense à découper avec split(';') et recoller avec ','.join(...)."
    )


def test_normalize_csv_line_sans_espaces():
    result = normalize_csv_line("arachide;300;5")
    assert result == "arachide,300,5", (
        f"Pour 'arachide;300;5', attendu 'arachide,300,5', obtenu {result!r}."
    )


def test_normalize_csv_line_invalide():
    for bad in ["mangue;250", "mangue;250;8;extra", " ;250;8", "mangue;;8", ""]:
        with pytest.raises(ValueError):
            normalize_csv_line(bad)


def test_format_sale_summary_nominal():
    result = format_sale_summary("  bissap ; 500 ; 6 ")
    assert result == "bissap | 500 | 6 | 3000", (
        f"Pour '  bissap ; 500 ; 6 ', attendu 'bissap | 500 | 6 | 3000', obtenu {result!r}."
    )


def test_format_sale_summary_zero():
    result_price = format_sale_summary("gingembre;0;4")
    assert result_price == "gingembre | 0 | 4 | 0", (
        f"Pour 'gingembre;0;4', attendu 'gingembre | 0 | 4 | 0', obtenu {result_price!r}."
    )
    result_qty = format_sale_summary("gingembre;500;0")
    assert result_qty == "gingembre | 500 | 0 | 0", (
        f"Pour 'gingembre;500;0', attendu 'gingembre | 500 | 0 | 0', obtenu {result_qty!r}."
    )


def test_format_sale_summary_invalide():
    for bad in ["bissap;500", ";500;2", "bissap;abc;2", "bissap;500;deux", "bissap;-100;2", "bissap;100;-2"]:
        with pytest.raises(ValueError):
            format_sale_summary(bad)
