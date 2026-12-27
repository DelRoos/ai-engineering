"""Tests de tontine.py : à toi de les écrire.

Remplace chaque « raise NotImplementedError » par ton test.
Garde le nom des trois fonctions.
"""

# Écris ici la ligne qui importe compute_payout depuis tontine.py.


def test_usual_payout():
    """Cagnotte ordinaire : l'organisatrice garde 2 %."""
    raise NotImplementedError("À toi de jouer : écris le test de la retenue de 2 %")


def test_small_pot():
    """Petite cagnotte, moins de 20 000 FCFA : l'organisatrice ne garde rien."""
    raise NotImplementedError("À toi de jouer : écris le test de la petite cagnotte")


def test_fee_cap():
    """Grosse cagnotte : la retenue s'arrête à 5 000 FCFA."""
    raise NotImplementedError("À toi de jouer : écris le test du maximum")
