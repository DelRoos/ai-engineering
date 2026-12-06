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
    raise NotImplementedError("À toi de jouer : vérifie startswith, endswith, 'in', count et len.")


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
    raise NotImplementedError("À toi de jouer : utilise 'in', find() et count().")
