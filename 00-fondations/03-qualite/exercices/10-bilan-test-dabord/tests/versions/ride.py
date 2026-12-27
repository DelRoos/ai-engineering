"""Prend la place du ride.py de l'apprenante : la règle juste, et ses versions fausses.

« version » dit laquelle répond. Le plugin rejoue.py la change avant chaque test.
"""

version = "juste"


def round_up(distance_m):
    """Compte en entier tout kilomètre entamé."""
    return (distance_m + 999) // 1000


def is_night(start_hour):
    """Dit si la course part la nuit."""
    return start_hour >= 22 or start_hour < 5


def answer(
    distance_m,
    start_hour,
    base=150,
    per_km=100,
    extra=200,
    shortest=1,
    longest=15_000,
    count_km=round_up,
    night=is_night,
    error=ValueError,
):
    """Applique la règle. Chaque version fausse change une seule de ces valeurs."""
    if not shortest <= distance_m <= longest:
        raise error(f"distance refusée : {distance_m} m")
    fare = base + count_km(distance_m) * per_km
    return fare + extra if night(start_hour) else fare


CHANGES = {
    "juste": {},
    "prise_en_charge": {"base": 175},
    "prix_du_km": {"per_km": 110},
    "supplement": {"extra": 250},
    "km_entier_en_trop": {"count_km": lambda meters: meters // 1000 + 1},
    # Le premier mètre du kilomètre suivant est offert (jamais moins d'un kilomètre).
    "km_entame_oublie": {"count_km": lambda meters: max(1, (meters + 998) // 1000)},
    "nuit_trop_tot": {"night": lambda hour: hour >= 21 or hour < 5},
    "nuit_trop_tard": {"night": lambda hour: hour > 22 or hour < 5},
    "matin_trop_tot": {"night": lambda hour: hour >= 22 or hour < 4},
    "matin_trop_tard": {"night": lambda hour: hour >= 22 or hour <= 5},
    "plus_courte_refusee": {"shortest": 2},
    "trop_courte_acceptee": {"shortest": 0},
    "plus_longue_refusee": {"longest": 14_999},
    "trop_longue_acceptee": {"longest": 15_001},
    "autre_erreur": {"error": LookupError},
    "tout_faux": None,
}


def compute_fare(distance_m, start_hour):
    """Répond comme la version en cours."""
    if CHANGES[version] is None:
        return 0
    return answer(distance_m, start_hour, **CHANGES[version])
