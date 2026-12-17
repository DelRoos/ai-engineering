"""Suivi des expéditions et conversions de fuseaux horaires entre Dakar et Paris."""

from __future__ import annotations

from datetime import datetime


def estimate_delivery_date(shipped_iso: str, transit_days: int) -> str:
    """Calcule la date de livraison au format JJ/MM/AAAA depuis une date ISO."""
    raise NotImplementedError("À toi de jouer : calcule la date avec date.fromisoformat et timedelta.")


def parse_local_bordereau(
    raw_text: str, tz_name: str = "Africa/Dakar"
) -> datetime:
    """Analyse une date locale 'JJ/MM/AAAA HH:MM' et lui attache son fuseau horaire."""
    raise NotImplementedError("À toi de jouer : analyse avec strptime puis attache ZoneInfo.")


def convert_shipping_time(iso_timestamp: str, target_tz: str) -> str:
    """Convertit un horodatage ISO aware vers un autre fuseau horaire."""
    raise NotImplementedError("À toi de jouer : convertis avec astimezone(ZoneInfo(target_tz)).")


def transit_hours(departure_iso: str, arrival_iso: str) -> float:
    """Calcule la durée de transit en heures entre deux horodatages aware."""
    raise NotImplementedError("À toi de jouer : calcule la durée avec total_seconds() / 3600.")
