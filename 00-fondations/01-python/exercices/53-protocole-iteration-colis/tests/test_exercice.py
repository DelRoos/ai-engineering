"""Tests de l'exercice « Protocole d'itération pour les colis à Bobo-Dioulasso »."""

import pytest
from exercice import OrderBook, ParcelIterator


def test_parcel_iterator_nominal_et_protocole():
    it = ParcelIterator(101, 104)
    assert iter(it) is it, (
        "La méthode __iter__ de ParcelIterator doit renvoyer self."
    )

    assert next(it) == 101, "Le premier numéro de colis doit être 101."
    assert next(it) == 102, "Le deuxième numéro de colis doit être 102."
    assert list(it) == [103, 104], (
        "La fin du parcours doit produire [103, 104] (borne end incluse)."
    )

    with pytest.raises(StopIteration):
        next(it)


def test_parcel_iterator_cas_limites():
    # Cas start == end : un seul élément.
    single = ParcelIterator(5, 5)
    assert list(single) == [5], (
        "Quand start == end (5, 5), on attend exactement [5]."
    )

    # Cas start > end : itérateur vide dès le début.
    empty = ParcelIterator(10, 8)
    with pytest.raises(StopIteration):
        next(empty)
    assert list(empty) == [], (
        "Quand start > end, ParcelIterator doit être vide []."
    )


def test_order_book_reiterable_et_nettoyage():
    raw = ["  Mil 50kg ", "", "   ", "Sorgho 25kg", "Karité 10kg  "]
    book = OrderBook(raw)

    # Modifier la liste d'origine ne doit pas affecter le carnet.
    raw.append("Sésame 5kg")

    premier_tour = list(book)
    assert premier_tour == ["Mil 50kg", "Sorgho 25kg", "Karité 10kg"], (
        f"Attendu les commandes nettoyées sans lignes vides, obtenu {premier_tour!r}."
    )

    # Un objet itérable (non-itérateur) doit pouvoir être parcouru plusieurs fois.
    deuxieme_tour = list(book)
    assert deuxieme_tour == ["Mil 50kg", "Sorgho 25kg", "Karité 10kg"], (
        f"OrderBook doit être réutilisable sur un second parcours, obtenu {deuxieme_tour!r}."
    )

    assert list(OrderBook(["", "   "])) == [], (
        "Un carnet ne contenant que des chaînes vides doit produire []."
    )
