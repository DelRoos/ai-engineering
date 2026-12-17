"""Tests de l'exercice « Expéditions de bissap : dates, heures et fuseaux »."""

from datetime import datetime
from zoneinfo import ZoneInfo

import pytest
from exercice import (
    convert_shipping_time,
    estimate_delivery_date,
    parse_local_bordereau,
    transit_hours,
)


def test_estimate_delivery_date_et_bissextile():
    with pytest.raises(ValueError):
        estimate_delivery_date("2026-04-10", -1)
    with pytest.raises(ValueError):
        estimate_delivery_date("10/04/2026", 3)

    assert estimate_delivery_date("2026-04-10", 0) == "10/04/2026", (
        "Un transit de 0 jour doit renvoyer la date d'expédition au format JJ/MM/AAAA."
    )
    assert estimate_delivery_date("2024-02-27", 3) == "01/03/2024", (
        "En année bissextile (2024), 2024-02-27 + 3 jours doit donner 01/03/2024."
    )
    assert estimate_delivery_date("2026-12-29", 5) == "03/01/2027", (
        "Le passage d'année (2026-12-29 + 5 jours) doit donner 03/01/2027."
    )


def test_parse_local_bordereau():
    with pytest.raises(ValueError):
        parse_local_bordereau("2026-07-15 14:00")

    dt = parse_local_bordereau("18/07/2026 09:45", tz_name="Africa/Abidjan")
    assert isinstance(dt, datetime), "Le résultat doit être un objet datetime."
    assert dt.utcoffset() is not None, (
        "L'objet datetime retourné doit être aware (utcoffset() non nul)."
    )
    assert dt.tzinfo == ZoneInfo("Africa/Abidjan"), (
        "Le fuseau horaire doit correspondre à Africa/Abidjan."
    )
    assert (dt.year, dt.month, dt.day, dt.hour, dt.minute) == (2026, 7, 18, 9, 45), (
        "L'heure locale ne doit pas être modifiée lors de l'attachement du fuseau."
    )


def test_convert_shipping_time_et_erreurs():
    with pytest.raises(ValueError):
        convert_shipping_time("2026-07-15T14:00:00", "Europe/Paris")

    # En juillet, Paris est à UTC+2 et Dakar à UTC+0
    converted = convert_shipping_time("2026-07-18T11:30:00+00:00", "Europe/Paris")
    assert converted == "2026-07-18T13:30:00+02:00", (
        f"11:30 UTC en juillet doit devenir 13:30+02:00 à Paris, obtenu {converted!r}."
    )

    # En janvier, Paris est à UTC+1
    winter = convert_shipping_time("2026-01-20T16:15:00+01:00", "Africa/Dakar")
    assert winter == "2026-01-20T15:15:00+00:00", (
        f"16:15+01:00 en janvier doit devenir 15:15+00:00 à Dakar, obtenu {winter!r}."
    )


def test_transit_hours_entre_fuseaux():
    with pytest.raises(ValueError):
        transit_hours("2026-07-18T10:00:00", "2026-07-18T12:00:00+00:00")
    with pytest.raises(ValueError):
        transit_hours("2026-07-18T10:00:00+00:00", "2026-07-18T12:00:00")
    with pytest.raises(ValueError):
        transit_hours("2026-07-18T14:00:00+00:00", "2026-07-18T12:00:00+00:00")

    # Même instant (0 heure) et durée avec plus de 2 décimales (20 min = 0.33 h)
    assert transit_hours("2026-07-18T09:00:00+00:00", "2026-07-18T09:00:00+00:00") == 0.0, (
        "Un départ et une arrivée au même instant doivent donner 0.0 heure."
    )
    twenty_min = transit_hours("2026-07-18T09:00:00+00:00", "2026-07-18T09:20:00+00:00")
    assert twenty_min == 0.33, (
        f"20 minutes doivent s'arrondir à 2 décimales (0.33 h), obtenu {twenty_min}."
    )

    # Départ 09:00 UTC, arrivée 17:30 à Paris en juillet (15:30 UTC) -> 6.5 h
    hours = transit_hours("2026-07-18T09:00:00+00:00", "2026-07-18T17:30:00+02:00")
    assert hours == 6.5, f"Durée attendue 6.5 heures, obtenu {hours}."

    # Durée supérieure à 24 h : vérifie l'usage de total_seconds() et non .seconds
    long_hours = transit_hours(
        "2026-07-18T08:00:00+00:00", "2026-07-19T14:15:00+00:00"
    )
    assert long_hours == 30.25, (
        f"Pour 1 jour et 6h15, transit_hours doit renvoyer 30.25, obtenu {long_hours}."
    )
