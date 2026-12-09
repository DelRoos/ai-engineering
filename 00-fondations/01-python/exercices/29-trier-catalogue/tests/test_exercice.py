"""Tests de l'exercice « Trier le catalogue et les ventes »."""

import pytest
from exercice import sort_amounts_desc, sort_by_name_length, top_n_sales


def test_sort_amounts_desc_nominal():
    original = [1200, 3500, 800, 2000]
    result = sort_amounts_desc(original)
    assert result == [3500, 2000, 1200, 800], (
        f"Pour {original}, attendu [3500, 2000, 1200, 800], obtenu {result!r}."
    )
    assert original == [1200, 3500, 800, 2000], (
        "La liste d'origine ne doit pas être modifiée (utilise sorted, pas .sort())."
    )
    assert sort_amounts_desc([]) == [], "Sur une liste vide, attendu []."


def test_sort_by_name_length_nominal():
    original = ["Gnamakoudji", "Mil", "Bissap", "Miel"]
    result = sort_by_name_length(original)
    assert result == ["Mil", "Miel", "Bissap", "Gnamakoudji"], (
        f"Pour {original}, attendu tri par longueur croissante, obtenu {result!r}."
    )
    assert original == ["Gnamakoudji", "Mil", "Bissap", "Miel"], (
        "La liste d'origine ne doit pas être modifiée."
    )


def test_sort_by_name_length_egalite_stable():
    names = ["Riz", "Thé", "Pain"]
    result = sort_by_name_length(names)
    assert result == ["Riz", "Thé", "Pain"], (
        f"À longueur égale ('Riz' et 'Thé'), l'ordre d'origine doit être conservé, obtenu {result!r}."
    )


def test_top_n_sales_nominal():
    amounts = [900, 4200, 1500, 3100]
    result = top_n_sales(amounts, 2)
    assert result == [4200, 3100], (
        f"Pour les 2 meilleures ventes de {amounts}, attendu [4200, 3100], obtenu {result!r}."
    )


def test_top_n_sales_limites():
    amounts = [1000, 2500]
    assert top_n_sales(amounts, 0) == [], "Pour n=0, attendu []."
    assert top_n_sales(amounts, 5) == [2500, 1000], (
        "Si n dépasse la taille de la liste, renvoie toute la liste triée."
    )
    assert top_n_sales([], 3) == [], "Sur une liste vide, attendu []."


def test_top_n_sales_n_negatif():
    with pytest.raises(ValueError):
        top_n_sales([1000, 2000], -1)
