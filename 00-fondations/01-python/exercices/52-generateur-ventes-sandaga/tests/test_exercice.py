"""Tests de l'exercice « Itérateurs et générateurs au marché de Sandaga »."""

import inspect

import pytest
from exercice import stream_valid_sales, sum_discounted_sales, take_first_items


def test_take_first_items_nominal_et_limites():
    result = take_first_items([1200, 3500, 800, 2100], 2)
    assert result == [1200, 3500], (
        f"Attendu [1200, 3500] pour les 2 premiers éléments, obtenu {result!r}."
    )

    # Fonctionne aussi sur un itérateur / générateur déjà créé.
    gen = (x * 10 for x in range(1, 6))
    first_three = take_first_items(gen, 3)
    assert first_three == [10, 20, 30], (
        f"Attendu [10, 20, 30] depuis un générateur, obtenu {first_three!r}."
    )
    # L'itérateur n'a été consommé que de 3 éléments : il reste 40 et 50.
    remaining = list(gen)
    assert remaining == [40, 50], (
        f"Le générateur devait conserver [40, 50], obtenu {remaining!r}. Utilise iter() et next()."
    )

    # Si count dépasse la taille de l'itérable, on s'arrête proprement sans StopIteration.
    short = take_first_items([500, 750], 5)
    assert short == [500, 750], (
        f"Si count > taille, on attend toute la séquence [500, 750], obtenu {short!r}."
    )

    # Cas count == 0 et itérable vide.
    assert take_first_items([100, 200], 0) == [], (
        "Avec count=0, la fonction doit renvoyer une liste vide []."
    )
    assert take_first_items([], 3) == [], (
        "Sur un itérable vide, la fonction doit renvoyer []."
    )

    with pytest.raises(ValueError):
        take_first_items([100, 200], -1)


def test_stream_valid_sales_est_generateur_et_filtre():
    assert inspect.isgeneratorfunction(stream_valid_sales), (
        "stream_valid_sales doit être une fonction génératrice utilisant yield."
    )

    flux = stream_valid_sales([0, -200, 1500, 400, 2800], min_amount=500)
    assert iter(flux) is flux, "stream_valid_sales doit renvoyer un générateur (itérateur)."

    premier = next(flux)
    assert premier == 1500, (
        f"Le premier montant > 500 attendu est 1500, obtenu {premier!r}."
    )
    reste = list(flux)
    assert reste == [2800], (
        f"Le reste des montants > 500 attendu est [2800], obtenu {reste!r}."
    )

    # Borne stricte : égalité à min_amount exclue, par défaut min_amount=0.
    par_defaut = list(stream_valid_sales([-100, 0, 1, 250]))
    assert par_defaut == [1, 250], (
        f"Avec min_amount=0 par défaut, 0 doit être exclu : attendu [1, 250], obtenu {par_defaut!r}."
    )
    assert list(stream_valid_sales([500, 500], min_amount=500)) == [], (
        "Un montant égal à min_amount ne doit pas être produit (strictement supérieur)."
    )


def test_sum_discounted_sales_nominal_et_erreurs():
    total = sum_discounted_sales([1000, -500, 99, 100, 2000], 0.1)
    assert total == 2790, (
        f"Pour [1000, -500, 99, 100, 2000] avec 10 % de remise (99 exclu, 100 inclus), attendu 2790, obtenu {total!r}."
    )

    # Fonctionne aussi sur un itérateur consommable une seule fois.
    gen = (v for v in [1500, 2500])
    total_gen = sum_discounted_sales(gen, 0.0)
    assert total_gen == 4000, (
        f"Avec remise 0.0 sur [1500, 2500], attendu 4000, obtenu {total_gen!r}."
    )

    # Arrondi correct sur un montant impair.
    arrondi = sum_discounted_sales([333], 0.15)
    assert arrondi == 283, (
        f"round(333 * 0.85) doit donner 283, obtenu {arrondi!r}."
    )

    assert sum_discounted_sales([], 0.2) == 0, (
        "Une liste vide doit donner un total de 0."
    )

    with pytest.raises(ValueError):
        sum_discounted_sales([1000], -0.05)
    with pytest.raises(ValueError):
        sum_discounted_sales([1000], 1.0)
    with pytest.raises(ValueError):
        sum_discounted_sales([1000], 1.2)
