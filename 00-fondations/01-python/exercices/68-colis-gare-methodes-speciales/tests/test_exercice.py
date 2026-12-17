"""Tests de l'exercice « Colis de gare et méthodes spéciales »."""

import pytest
from exercice import Parcel, ParcelBatch


def test_parcel_init_et_validation():
    colis = Parcel("  Bouaké  ", 2500)
    assert colis.city == "Bouaké", (
        f"La ville doit être nettoyée avec strip(), obtenu {colis.city!r}."
    )
    assert colis.fee == 2500, (
        f"Le tarif attendu est 2500, obtenu {colis.fee!r}."
    )

    colis_min = Parcel("Dabou", 1)
    assert colis_min.fee == 1, (
        f"Un tarif de 1 FCFA doit être accepté, obtenu {colis_min.fee!r}."
    )

    with pytest.raises(ValueError):
        Parcel("   ", 2500)
    with pytest.raises(ValueError):
        Parcel("Korhogo", 0)
    with pytest.raises(ValueError):
        Parcel("Korhogo", -500)


def test_parcel_str_repr_et_eq():
    p1 = Parcel("Korhogo", 3500)
    p2 = Parcel("Korhogo", 3500)
    p3 = Parcel("Daloa", 3500)
    p4 = Parcel("Korhogo", 4000)

    assert repr(p1) == "Parcel('Korhogo', 3500)", (
        f"repr(p1) attendu \"Parcel('Korhogo', 3500)\", obtenu {repr(p1)!r}."
    )
    assert str(p1) == "Colis vers Korhogo (3500 FCFA)", (
        f"str(p1) attendu 'Colis vers Korhogo (3500 FCFA)', obtenu {str(p1)!r}."
    )
    assert p1 == p2, (
        "Deux colis avec la même ville et le même tarif doivent être égaux (==)."
    )
    assert p1 != p3, (
        "Deux colis vers des villes différentes ne doivent pas être égaux."
    )
    assert p1 != p4, (
        "Deux colis avec des tarifs différents ne doivent pas être égaux."
    )
    assert p1.__eq__("Korhogo") is NotImplemented, (
        "Parcel.__eq__ doit renvoyer NotImplemented si l'autre objet n'est pas un Parcel."
    )
    assert (p1 == "Korhogo") is False, (
        "Comparer un Parcel à une chaîne avec == doit renvoyer False sans planter."
    )


def test_parcel_batch_len_add_total_et_str():
    with pytest.raises(ValueError):
        ParcelBatch("   ")

    lot_vide = ParcelBatch("  Kouassi  ")
    assert lot_vide.driver == "Kouassi", (
        f"Le nom du chauffeur doit être nettoyé, obtenu {lot_vide.driver!r}."
    )
    assert len(lot_vide) == 0, (
        f"Un lot vide doit avoir une longueur de 0, obtenu {len(lot_vide)!r}."
    )
    assert bool(lot_vide) is False, (
        "Un lot vide (len == 0) doit être évalué comme False dans un test booléen."
    )
    assert lot_vide.total_fees() == 0, (
        f"Total des frais d'un lot vide attendu 0, obtenu {lot_vide.total_fees()!r}."
    )
    assert str(lot_vide) == "Lot de Kouassi : 0 colis (0 FCFA)", (
        f"str(lot_vide) inattendu : {str(lot_vide)!r}."
    )

    p1 = Parcel("Bouaké", 2500)
    p2 = Parcel("Yamoussoukro", 2000)
    initial = [p1]
    lot = ParcelBatch("Amina", initial)
    initial.append(p2)
    assert len(lot) == 1, (
        "ParcelBatch doit copier la liste initiale pour éviter les modifications externes."
    )

    lot.add(p2)
    assert len(lot) == 2, (
        f"Après ajout d'un second colis, len(lot) attendu 2, obtenu {len(lot)!r}."
    )
    assert lot.total_fees() == 4500, (
        f"Total attendu 4500, obtenu {lot.total_fees()!r}."
    )
    assert str(lot) == "Lot de Amina : 2 colis (4500 FCFA)", (
        f"str(lot) inattendu : {str(lot)!r}."
    )

    with pytest.raises(TypeError):
        lot.add("pas un colis")  # type: ignore[arg-type]
