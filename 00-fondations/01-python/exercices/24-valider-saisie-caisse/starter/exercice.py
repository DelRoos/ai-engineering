"""Exercice : valider une saisie utilisateur en boucle.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/24-valider-saisie-caisse
"""


def ask_positive_quantity(max_quantity: int = 50) -> int:
    """Demande en boucle une quantité entière comprise entre 1 et max_quantity.

    Ne fait jamais appel à eval(). Redemande tant que la saisie n'est pas
    un entier valide dans l'intervalle [1, max_quantity].

    Args:
        max_quantity: quantité maximale autorisée (au moins 1, 50 par défaut).

    Returns:
        La quantité entière validée.

    Raises:
        ValueError: si max_quantity < 1.
    """
    # Contrôles fournis. Garde ces lignes.
    if max_quantity < 1:
        raise ValueError("max_quantity doit être supérieur ou égal à 1.")
    # À toi de compléter la suite.
    raise NotImplementedError("À toi de jouer : redemande la quantité tant qu'elle est invalide.")


def ask_yes_no(prompt: str = "Continuer (o/n) ? ") -> str:
    """Demande en boucle une confirmation par 'o' ou 'n' (casse et espaces tolérés).

    Args:
        prompt: message affiché à l'utilisateur.

    Returns:
        "o" ou "n".
    """
    raise NotImplementedError("À toi de jouer : redemande tant que la réponse n'est pas 'o' ou 'n'.")
