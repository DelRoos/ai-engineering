"""Version fausse : une erreur différente selon le test qui l'appelle.

Un seul lancement de pytest suffit ainsi pour juger les quatre tests, et chaque test
ne peut devenir rouge que grâce au comportement qu'il doit surveiller.
"""

import os
from datetime import date

FREE_DAYS = 2
FINE_PER_DAY = 200
MAX_FINE = 5_000


def get_today():
    """Renvoie la date du jour, lue sur le PC."""
    return date.today()


def compute_fine(due_date):
    """Renvoie l'amende, avec l'erreur que le test en cours doit repérer."""
    test_id = os.environ.get("PYTEST_CURRENT_TEST", "")
    late_days = (get_today() - due_date).days
    if "test_early_return_is_free" in test_id and late_days < 0:
        # Les jours d'avance sont payés comme des jours de retard.
        return min(MAX_FINE, -late_days * FINE_PER_DAY)
    if "test_last_free_day" in test_id and late_days == FREE_DAYS:
        # Le dernier jour de tolérance est payé.
        return late_days * FINE_PER_DAY
    if late_days <= FREE_DAYS:
        return 0
    if "test_every_late_day_counts" in test_id:
        # Les jours de tolérance sont retirés du calcul.
        return min(MAX_FINE, (late_days - FREE_DAYS) * FINE_PER_DAY)
    if "test_fine_has_a_maximum" in test_id:
        # L'amende n'a pas de maximum.
        return late_days * FINE_PER_DAY
    return min(MAX_FINE, late_days * FINE_PER_DAY)
