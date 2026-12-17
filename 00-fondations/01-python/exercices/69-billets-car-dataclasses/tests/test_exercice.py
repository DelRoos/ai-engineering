"""Tests de l'exercice « Billets de car et manifestes avec dataclasses »."""

from dataclasses import FrozenInstanceError, is_dataclass

import pytest
from exercice import BusTicket, TripManifest


def test_bus_ticket_dataclass_frozen_et_label():
    assert is_dataclass(BusTicket), "BusTicket doit être une dataclass."

    t1 = BusTicket("COT-014", "Cotonou-Lomé", 4500)
    t2 = BusTicket("COT-014", "Cotonou-Lomé", 4500, express=False)
    t3 = BusTicket("COT-015", "Cotonou-Lomé", 6000, express=True)

    assert t1 == t2, (
        "Deux BusTicket avec les mêmes valeurs doivent être égaux grâce à @dataclass."
    )
    assert t1 != t3, (
        "Deux BusTicket avec des valeurs différentes ne doivent pas être égaux."
    )
    assert t1.label() == "COT-014 - Cotonou-Lomé (4500 FCFA)", (
        f"Étiquette standard inattendue : {t1.label()!r}."
    )
    assert t3.label() == "[Express] COT-015 - Cotonou-Lomé (6000 FCFA)", (
        f"Étiquette express inattendue : {t3.label()!r}."
    )

    with pytest.raises(FrozenInstanceError):
        t1.price = 0  # type: ignore[misc]


def test_trip_manifest_default_factory_add_et_asdict():
    assert is_dataclass(TripManifest), "TripManifest doit être une dataclass."

    m1 = TripManifest("Sénamé", "Cotonou-Parakou")
    m2 = TripManifest("Kossi", "Lomé-Kara")

    assert m1.tickets == [] and m2.tickets == [], (
        "La liste tickets doit être vide par défaut."
    )

    t1 = BusTicket("PAR-01", "Cotonou-Parakou", 7500)
    t2 = BusTicket("PAR-02", "Cotonou-Parakou", 9000, express=True)
    m1.add_ticket(t1)
    m1.add_ticket(t2)

    assert m2.tickets == [], (
        "Ajouter un billet à m1 ne doit pas modifier m2.tickets (default_factory=list)."
    )
    assert m1.total_revenue() == 16_500, (
        f"Recette totale attendue 16500, obtenu {m1.total_revenue()!r}."
    )
    assert m2.total_revenue() == 0, (
        f"Un manifeste vide doit avoir une recette de 0, obtenu {m2.total_revenue()!r}."
    )

    export = m1.to_dict()
    assert export == {
        "driver": "Sénamé",
        "route": "Cotonou-Parakou",
        "tickets": [
            {"reference": "PAR-01", "route": "Cotonou-Parakou", "price": 7500, "express": False},
            {"reference": "PAR-02", "route": "Cotonou-Parakou", "price": 9000, "express": True},
        ],
    }, (
        f"to_dict() doit convertir le manifeste et ses billets avec asdict(), obtenu {export!r}."
    )

    with pytest.raises(TypeError):
        m1.add_ticket("pas un billet")  # type: ignore[arg-type]
