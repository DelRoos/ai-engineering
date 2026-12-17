"""Suivi des expéditions et conversions de fuseaux horaires entre Dakar et Paris."""

from __future__ import annotations

from datetime import date, datetime, timedelta
from zoneinfo import ZoneInfo


def estimate_delivery_date(shipped_iso: str, transit_days: int) -> str:
    """Calcule la date de livraison au format JJ/MM/AAAA depuis une date ISO."""
    if transit_days < 0:
        raise ValueError("Le délai de transit doit être positif ou nul.")
    shipped_on = date.fromisoformat(shipped_iso)
    delivered_on = shipped_on + timedelta(days=transit_days)
    return delivered_on.strftime("%d/%m/%Y")


def parse_local_bordereau(
    raw_text: str, tz_name: str = "Africa/Dakar"
) -> datetime:
    """Analyse une date locale 'JJ/MM/AAAA HH:MM' et lui attache son fuseau horaire."""
    naive_dt = datetime.strptime(raw_text, "%d/%m/%Y %H:%M")
    # replace() attache le fuseau d'origine sans décaler l'heure locale
    return naive_dt.replace(tzinfo=ZoneInfo(tz_name))


def convert_shipping_time(iso_timestamp: str, target_tz: str) -> str:
    """Convertit un horodatage ISO aware vers un autre fuseau horaire."""
    dt = datetime.fromisoformat(iso_timestamp)
    if dt.utcoffset() is None:
        raise ValueError("L'horodatage doit contenir un fuseau horaire (objet aware).")
    return dt.astimezone(ZoneInfo(target_tz)).isoformat()


def transit_hours(departure_iso: str, arrival_iso: str) -> float:
    """Calcule la durée de transit en heures entre deux horodatages aware."""
    departure = datetime.fromisoformat(departure_iso)
    arrival = datetime.fromisoformat(arrival_iso)
    if departure.utcoffset() is None or arrival.utcoffset() is None:
        raise ValueError("Les deux horodatages doivent être aware.")
    duration = arrival - departure
    hours = duration.total_seconds() / 3600
    if hours < 0:
        raise ValueError("L'arrivée ne peut pas être antérieure au départ.")
    return round(hours, 2)
