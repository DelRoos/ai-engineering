"""Tests du tarif des bagages : à toi de les écrire.

Pour chaque test, choisis un poids d'après la règle de l'énoncé,
puis remplace la ligne « raise » par ta vérification.
"""

from luggage import luggage_fee


# Cas normaux : un poids loin des bords
def test_light_luggage_is_free():
    """Un bagage léger ordinaire est gratuit."""
    raise NotImplementedError("À toi de jouer : un cas normal, bagage gratuit.")


def test_medium_luggage_pays_the_standard_fee():
    """Un bagage moyen ordinaire paie le tarif standard."""
    raise NotImplementedError("À toi de jouer : un cas normal, tarif standard.")


def test_large_luggage_pays_the_heavy_fee():
    """Un bagage lourd ordinaire paie le tarif lourd."""
    raise NotImplementedError("À toi de jouer : un cas normal, tarif lourd.")


# Cas limites : les deux poids voisins de chaque bord
def test_last_free_weight():
    """Le plus grand poids gratuit ne paie rien."""
    raise NotImplementedError("À toi de jouer : le dernier poids gratuit.")


def test_first_weight_with_the_standard_fee():
    """Le plus petit poids payant paie le tarif standard."""
    raise NotImplementedError("À toi de jouer : le premier poids au tarif standard.")


def test_last_weight_with_the_standard_fee():
    """Le plus grand poids sous le tarif lourd paie encore le tarif standard."""
    raise NotImplementedError("À toi de jouer : le dernier poids au tarif standard.")


def test_first_weight_with_the_heavy_fee():
    """Le plus petit poids au tarif lourd paie le tarif lourd."""
    raise NotImplementedError("À toi de jouer : le premier poids au tarif lourd.")
