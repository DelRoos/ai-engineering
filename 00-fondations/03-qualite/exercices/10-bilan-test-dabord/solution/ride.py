"""Prix d'une course de moto-taxi à Cotonou (tarif fictif)."""

MAX_DISTANCE = 15_000  # en mètres
BASE_FARE = 150
FARE_PER_KM = 100
NIGHT_EXTRA = 200
NIGHT_START = 22
NIGHT_END = 5


def compute_fare(distance_m, start_hour):
    """Renvoie le prix, en FCFA, d'une course de distance_m mètres."""
    if distance_m < 1 or distance_m > MAX_DISTANCE:
        raise ValueError(f"distance refusée : {distance_m} m")
    # On ajoute 999 pour compter en entier un kilomètre entamé.
    started_km = (distance_m + 999) // 1000
    fare = BASE_FARE + started_km * FARE_PER_KM
    # La nuit passe par minuit : le soir, ou bien le matin tôt.
    if start_hour >= NIGHT_START or start_hour < NIGHT_END:
        fare += NIGHT_EXTRA
    return fare
