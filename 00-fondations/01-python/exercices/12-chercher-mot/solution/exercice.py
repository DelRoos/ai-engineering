"""Solution de référence : chercher dans un texte et contrôler des étiquettes.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""


def is_valid_reference(reference: str) -> bool:
    """Vérifie si une référence produit de Sandaga respecte le format attendu.

    Une référence valide :
    - commence par "SND-" (startswith) ;
    - se termine par "-XOF" (endswith) ;
    - ne contient aucun espace (" " not in reference) ;
    - contient au moins 2 tirets "-" (count) et fait plus de 8 caractères.

    Args:
        reference: code de référence à contrôler (ex. "SND-BISSAP-XOF").

    Returns:
        True si la référence est valide, False sinon.
    """
    return (
        reference.startswith("SND-")
        and reference.endswith("-XOF")
        and " " not in reference
        and reference.count("-") >= 2
        and len(reference) > 8
    )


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
    if len(keyword) == 0:
        raise ValueError("Le mot-clé recherché ne peut pas être vide.")
    if keyword not in message:
        return "absent"
    # find() donne l'indice de la première apparition, count() le nombre total
    first_index = message.find(keyword)
    occurrences = message.count(keyword)
    return f"trouvé {occurrences} fois (indice {first_index})"
