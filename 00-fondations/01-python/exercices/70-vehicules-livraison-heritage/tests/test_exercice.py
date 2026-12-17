"""Tests de l'exercice « Véhicules de livraison et héritage »."""

import pytest
from exercice import DeliveryVehicle, Motorbike, RefrigeratedVan


def test_delivery_vehicle_base():
    assert issubclass(Motorbike, DeliveryVehicle), (
        "Motorbike doit hériter de DeliveryVehicle."
    )
    assert issubclass(RefrigeratedVan, DeliveryVehicle), (
        "RefrigeratedVan doit hériter de DeliveryVehicle."
    )

    with pytest.raises(ValueError):
        DeliveryVehicle("AB-100-CI", 0)
    with pytest.raises(ValueError):
        DeliveryVehicle("AB-100-CI", -50)

    light = DeliveryVehicle("AB-101-CI", 1)
    assert light.max_load_kg == 1, "Une charge maximale de 1 kg doit être acceptée."

    truck = DeliveryVehicle("AB-204-CI", 800)
    assert truck.plate == "AB-204-CI", f"Plaque attendue 'AB-204-CI', obtenu {truck.plate!r}."
    assert truck.max_load_kg == 800, f"Charge max attendue 800, obtenu {truck.max_load_kg!r}."
    assert truck.deliveries == [], "La liste deliveries doit être vide à la création."

    assert truck.can_carry(0) is True, "Un colis de 0 kg doit être accepté."
    assert truck.can_carry(800) is True, (
        "Un colis égal à la charge maximale (800 kg) doit être accepté."
    )
    assert truck.can_carry(801) is False, (
        "Un colis dépassant la charge maximale (801 kg) doit être refusé."
    )
    with pytest.raises(ValueError):
        truck.can_carry(-1)

    assert truck.delivery_fee(0) == 500, (
        f"Pour 0 km, le tarif de base attendu est 500, obtenu {truck.delivery_fee(0)!r}."
    )
    assert truck.delivery_fee(4.5) == 1175, (
        f"Pour 4.5 km, le tarif attendu est 1175, obtenu {truck.delivery_fee(4.5)!r}."
    )
    with pytest.raises(ValueError):
        truck.delivery_fee(-2)

    truck.register_delivery("  Cocody Angré  ")
    assert truck.deliveries == ["Cocody Angré"], (
        f"Destination nettoyée attendue ['Cocody Angré'], obtenu {truck.deliveries!r}."
    )
    with pytest.raises(ValueError):
        truck.register_delivery("   ")


def test_motorbike_heritage_et_tarif():
    moto = Motorbike("MC-512-CI", 120)
    moto_no_helmet = Motorbike("MC-513-CI", 90, helmet_included=False)

    assert isinstance(moto, DeliveryVehicle), (
        "Une instance de Motorbike doit aussi être une instance de DeliveryVehicle."
    )
    assert moto.helmet_included is True, "helmet_included doit valoir True par défaut."
    assert moto_no_helmet.helmet_included is False, (
        "helmet_included doit conserver False lorsqu'il est passé explicitement."
    )
    assert moto.can_carry(120) is True, "Motorbike doit hériter de can_carry()."
    assert moto.can_carry(121) is False, "Motorbike doit refuser au-delà de 120 kg."

    assert moto.delivery_fee(0) == 300, (
        f"Pour 0 km, le tarif moto attendu est 300, obtenu {moto.delivery_fee(0)!r}."
    )
    assert moto.delivery_fee(6.5) == 950, (
        f"Pour 6.5 km, le tarif moto attendu est 950, obtenu {moto.delivery_fee(6.5)!r}."
    )
    with pytest.raises(ValueError):
        moto.delivery_fee(-0.5)

    moto.register_delivery("Yopougon")
    assert moto.deliveries == ["Yopougon"], (
        "Motorbike doit hériter de register_delivery() et conserver sa propre liste."
    )
    assert moto_no_helmet.deliveries == [], (
        "Les instances de Motorbike ne doivent pas partager la même liste deliveries."
    )


def test_refrigerated_van_super_et_chain_froid():
    van = RefrigeratedVan("FR-880-CI", 1500, -4.5)
    assert isinstance(van, DeliveryVehicle), (
        "Une instance de RefrigeratedVan doit être une instance de DeliveryVehicle."
    )
    assert van.min_temp_c == -4.5, f"Température attendue -4.5, obtenu {van.min_temp_c!r}."
    assert van.delivery_fee(0) == 1500, (
        f"Pour 0 km, le tarif réfrigéré attendu est 1500 (500 + 1000), obtenu {van.delivery_fee(0)!r}."
    )
    assert van.delivery_fee(10) == 3000, (
        f"Pour 10 km, le tarif réfrigéré attendu est 3000 (2000 + 1000), obtenu {van.delivery_fee(10)!r}."
    )
    with pytest.raises(ValueError):
        van.delivery_fee(-1)
