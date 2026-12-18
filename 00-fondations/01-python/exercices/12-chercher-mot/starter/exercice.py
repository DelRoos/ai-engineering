"""Exercice : chercher dans un texte et contrôler des étiquettes.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/12-chercher-mot
"""


def is_valid_reference(reference: str) -> bool:
    """Vérifie si une référence produit de Sandaga respecte le format attendu.

    Une référence valide :
    - commence par "SND-" ;
    - se termine par "-XOF" ;
    - ne contient aucun espace ;
    - contient au moins 2 tirets "-" et fait strictement plus de 8 caractères.

    Args:
        reference: code de référence à contrôler (ex. "SND-BISSAP-XOF").

    Returns:
        True si la référence est valide, False sinon.
    """
    # Remplace chaque None par une vérification sur le texte.
    starts_ok = None
    ends_ok = None
    spaces = None  # Nombre d’espaces
    dashes = None  # Nombre de tirets
    size = None  # Longueur
    if None in (starts_ok, ends_ok, spaces, dashes, size):
        raise NotImplementedError("Complète les cinq vérifications.")
    return starts_ok and ends_ok and spaces == 0 and dashes >= 2 and size > 8


def analyze_message(message: str, keyword: str) -> str:
    """Recherche un mot-clé dans un message et indique ses occurrences.

    Args:
        message: texte du message reçu.
        keyword: mot-clé recherché (non vide).

    Returns:
        "absent" si le mot-clé n'est pas dans le message, sinon
        "trouvé <N> fois (indice <I>)" avec N le nombre d'occurrences
        et I la position de la première occurrence.

    Raises:
        ValueError: si le mot-clé est vide.
    """
    if not keyword:
        raise ValueError("Le mot-clé est vide.")
    if keyword not in message:
        return "absent"
    # À toi de trouver la position, le nombre et de préparer le texte.
    raise NotImplementedError("Utilise find() et count().")
