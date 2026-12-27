"""Tests des relevés du forage : à toi de les écrire.

Commence par tes imports, juste sous ce texte. Puis, pour chaque test :
ajoute la fixture dont tu as besoin entre les parenthèses, et remplace
la ligne « raise » par ta vérification.
"""


def test_read_readings():
    """Tous les relevés du fichier sont lus, avec leurs accents."""
    raise NotImplementedError("À toi de jouer : prépare un fichier, puis fais-le lire")


def test_unreadable_meter():
    """Un compteur illisible lève une ValueError."""
    raise NotImplementedError("À toi de jouer : prépare un fichier avec une erreur")


def test_write_report():
    """Le bilan écrit contient le nombre de relevés et l'eau pompée."""
    raise NotImplementedError("À toi de jouer : fais écrire le bilan, puis relis-le")


def test_normal_volume():
    """Un volume normal s'affiche sur la sortie normale, et là seulement."""
    raise NotImplementedError("À toi de jouer : lis ce que la fonction affiche")


def test_alert():
    """Une alerte part sur la sortie d'erreur, et là seulement."""
    raise NotImplementedError("À toi de jouer : lis ce que la fonction affiche")
