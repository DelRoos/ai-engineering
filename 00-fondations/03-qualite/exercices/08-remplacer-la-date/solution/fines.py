"""Amendes d'une bibliothèque de quartier (règle fictive)."""

from datetime import date

FREE_DAYS = 2
FINE_PER_DAY = 200
MAX_FINE = 5_000


def get_today():
    """Renvoie la date du jour, lue sur le PC."""
    return date.today()


def compute_fine(due_date):
    """Renvoie l'amende, en francs congolais, pour un livre rendu aujourd'hui.

    due_date est la date de retour prévue.
    """
    # Ce nombre est négatif si le livre revient avant la date prévue.
    late_days = (get_today() - due_date).days
    if late_days <= FREE_DAYS:
        return 0
    return min(MAX_FINE, late_days * FINE_PER_DAY)
