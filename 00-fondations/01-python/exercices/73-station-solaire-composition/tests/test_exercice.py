"""Tests de l'exercice « Station solaire et composition d'objets »."""

import pytest
from exercice import Battery, SolarPanel, SolarStation


def test_solar_panel_production_et_limites():
    with pytest.raises(ValueError):
        SolarPanel("P0", 0)
    with pytest.raises(ValueError):
        SolarPanel("P0", -150)

    min_panel = SolarPanel("P-min", 1)
    assert min_panel.watt_peak == 1, "Un panneau de 1 Wc doit être accepté."

    panel = SolarPanel("Toit-Nord", 350)
    assert panel.label == "Toit-Nord", f"Nom attendu 'Toit-Nord', obtenu {panel.label!r}."
    assert panel.watt_peak == 350, f"Puissance attendue 350, obtenu {panel.watt_peak!r}."
    assert panel.produce_wh(0) == 0.0, (
        f"Production pour 0h attendue 0.0, obtenu {panel.produce_wh(0)!r}."
    )
    assert panel.produce_wh(5.0) == 1400.0, (
        f"Production attendue 1400.0 Wh, obtenu {panel.produce_wh(5.0)!r}."
    )
    assert panel.produce_wh(4.0, efficiency=1.0) == 1400.0, (
        "Un rendement de 1.0 doit être accepté."
    )
    rounded = SolarPanel("P-precis", 100).produce_wh(1.111, efficiency=0.777)
    assert rounded == 86.32, (
        f"La production doit être arrondie à 2 décimales (86.32), obtenu {rounded!r}."
    )

    with pytest.raises(ValueError):
        panel.produce_wh(-1.0)
    with pytest.raises(ValueError):
        panel.produce_wh(4.0, efficiency=0.0)
    with pytest.raises(ValueError):
        panel.produce_wh(4.0, efficiency=1.1)


def test_battery_charge_consume_et_niveau():
    with pytest.raises(ValueError):
        Battery(0)
    with pytest.raises(ValueError):
        Battery(1000, charge_wh=-1)
    with pytest.raises(ValueError):
        Battery(1000, charge_wh=1001)

    default_bat = Battery(1.0)
    assert default_bat.charge_wh == 0.0, (
        f"La charge par défaut doit être 0.0, obtenu {default_bat.charge_wh!r}."
    )
    full_bat = Battery(10.0, charge_wh=10.0)
    assert full_bat.charge_wh == 10.0, (
        "Une batterie initialisée à pleine capacité doit être acceptée."
    )

    bat = Battery(2000.0, charge_wh=500.0)
    assert bat.level_percent == 25.0, (
        f"Niveau attendu 25.0 %, obtenu {bat.level_percent!r}."
    )
    assert bat.charge(0.0) == 0.0, "Charger 0.0 Wh doit être accepté et renvoyer 0.0."

    # Arrondi à 2 décimales lors de la charge et de la consommation, et à 1 décimale pour level_percent
    precis_bat = Battery(300.0, charge_wh=0.111)
    stored_precis = precis_bat.charge(10.126)
    assert stored_precis == 10.13, (
        f"La charge stockée doit être arrondie à 2 décimales (10.13), obtenu {stored_precis!r}."
    )
    assert precis_bat.charge_wh == 10.24, (
        f"La charge totale doit être arrondie à 2 décimales (10.24), obtenu {precis_bat.charge_wh!r}."
    )
    assert precis_bat.consume(0.004) == 10.24, (
        "La charge après consommation doit être arrondie à 2 décimales (10.24)."
    )
    assert Battery(300.0, charge_wh=100.0).level_percent == 33.3, (
        "level_percent doit être arrondi à 1 décimale (33.3)."
    )

    # Plafonnement à la capacité maximale
    stored = bat.charge(1800.0)
    assert stored == 1500.0, f"Énergie stockée attendue 1500.0, obtenu {stored!r}."
    assert bat.charge_wh == 2000.0, f"Charge attendue 2000.0, obtenu {bat.charge_wh!r}."
    assert bat.level_percent == 100.0, (
        f"Niveau attendu 100.0 %, obtenu {bat.level_percent!r}."
    )

    with pytest.raises(ValueError):
        bat.charge(-10.0)

    remaining = bat.consume(750.0)
    assert remaining == 1250.0, f"Charge restante attendue 1250.0, obtenu {remaining!r}."
    assert bat.consume(0.0) == 1250.0, "Consommer 0.0 Wh doit être accepté sans modifier la charge."
    assert bat.level_percent == 62.5, (
        f"Niveau attendu 62.5 %, obtenu {bat.level_percent!r}."
    )

    # Consommation exacte du reste (1250.0) doit réussir
    assert bat.consume(1250.0) == 0.0, "Consommer exactement la charge restante doit donner 0.0."
    assert bat.level_percent == 0.0, (
        f"Niveau attendu 0.0 %, obtenu {bat.level_percent!r}."
    )

    with pytest.raises(ValueError):
        bat.consume(-5.0)
    with pytest.raises(ValueError):
        bat.consume(1.0)


def test_solar_station_composition_et_run_day():
    with pytest.raises(TypeError):
        SolarStation("CSPS", "pas une batterie")  # type: ignore[arg-type]

    bat = Battery(3000.0, charge_wh=200.0)
    station = SolarStation("CSPS Gounghin", bat)

    assert not isinstance(station, Battery), (
        "SolarStation doit utiliser la composition, pas hériter de Battery."
    )
    assert not isinstance(station, SolarPanel), (
        "SolarStation doit utiliser la composition, pas hériter de SolarPanel."
    )
    assert station.name == "CSPS Gounghin", (
        f"Nom de station attendu 'CSPS Gounghin', obtenu {station.name!r}."
    )
    assert station.battery is bat, "station.battery doit référencer l'objet Battery fourni."
    assert station.total_watt_peak() == 0, (
        f"Puissance crête initiale attendue 0, obtenu {station.total_watt_peak()!r}."
    )

    with pytest.raises(TypeError):
        station.add_panel("pas un panneau")  # type: ignore[arg-type]

    station.add_panel(SolarPanel("P1", 300))
    station.add_panel(SolarPanel("P2", 450))
    assert station.total_watt_peak() == 750, (
        f"Puissance crête totale attendue 750 Wc, obtenu {station.total_watt_peak()!r}."
    )

    # 750 Wc * 5h * 0.8 = 3000 Wh produits ; capacité 3000 - 200 = 2800 Wh stockés
    # Puis consommation de 900 Wh -> reste 2100 Wh sur 3000 Wh = 70.0 %
    report = station.run_day(sun_hours=5.0, consumption_wh=900.0)
    assert report == {
        "produced_wh": 3000.0,
        "stored_wh": 2800.0,
        "battery_level_percent": 70.0,
    }, f"Rapport journalier inattendu : {report!r}."
