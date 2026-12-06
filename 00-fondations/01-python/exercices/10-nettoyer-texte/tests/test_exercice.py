"""Tests de l'exercice « Nettoyer du texte et créer un code »."""

import pytest
from exercice import clean_product_name, make_code


def test_clean_product_name_nominal():
    result = clean_product_name("  Jus_BISSAP  ")
    assert result == "jus bissap", (
        f"Pour '  Jus_BISSAP  ', attendu 'jus bissap', obtenu {result!r}. "
        "Pense à enchaîner strip(), replace('_', ' ') et lower()."
    )


def test_clean_product_name_deja_propre():
    result = clean_product_name("arachide")
    assert result == "arachide", (
        f"Pour 'arachide', attendu 'arachide', obtenu {result!r}."
    )


def test_clean_product_name_plusieurs_tirets():
    result = clean_product_name("\tPiment_Rouge_Sec\n")
    assert result == "piment rouge sec", (
        f"Pour '\\tPiment_Rouge_Sec\\n', attendu 'piment rouge sec', obtenu {result!r}."
    )


def test_make_code_nominal():
    result = make_code("  mangue ")
    assert result == "ME-6", (
        f"Pour '  mangue ', attendu 'ME-6', obtenu {result!r}. "
        "Vérifie strip(), upper(), les indices [0] et [-1], et len()."
    )


def test_make_code_un_caractere():
    result = make_code("k")
    assert result == "KK-1", (
        f"Pour un seul caractère 'k', attendu 'KK-1', obtenu {result!r}."
    )


def test_make_code_vide():
    for empty in ["", "   ", "\t\n"]:
        with pytest.raises(ValueError):
            make_code(empty)
