"""Solution de référence : valider une saisie utilisateur en boucle.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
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
    if max_quantity < 1:
        raise ValueError("max_quantity doit être supérieur ou égal à 1.")

    while True:
        raw = input(f"Quantité (1 à {max_quantity}) : ").strip()
        if raw.isdigit():
            quantity = int(raw)
            if 1 <= quantity <= max_quantity:
                return quantity
        print(f"Saisie invalide : entre un entier entre 1 et {max_quantity}.")


def ask_yes_no(prompt: str = "Continuer (o/n) ? ") -> str:
    """Demande en boucle une confirmation par 'o' ou 'n' (casse et espaces tolérés).

    Args:
        prompt: message affiché à l'utilisateur.

    Returns:
        "o" ou "n".
    """
    while True:
        answer = input(prompt).strip().lower()
        if answer in ("o", "n"):
            return answer
        print("Réponds par 'o' ou 'n'.")
