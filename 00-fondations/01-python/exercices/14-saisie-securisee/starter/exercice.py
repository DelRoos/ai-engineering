"""Exercice : saisie utilisateur sécurisée.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/14-saisie-securisee
"""


def parse_order_input(raw_input: str) -> str:
    """Nettoie et valide une saisie de commande au format 'produit : quantité'.

    Ne fais jamais appel à eval(). Vérifie que le texte n'est pas vide,
    contient un seul ':', un nom de produit non vide et une quantité entière > 0.

    Args:
        raw_input: texte saisi par l'utilisateur (ex. "  Beignet : 5 ").

    Returns:
        La commande normalisée au format "<produit> x<quantité>" (ex. "beignet x5").

    Raises:
        ValueError: si le format est invalide, le produit vide ou la quantité <= 0.
    """
    raise NotImplementedError("À toi de jouer : nettoie et valide la saisie sans eval().")


def ask_product_name(prompt: str = "Produit : ") -> str:
    """Demande un nom de produit à l'utilisateur via input() et le nettoie.

    Args:
        prompt: message affiché à l'utilisateur.

    Returns:
        Le nom du produit nettoyé et en minuscules.

    Raises:
        ValueError: si l'utilisateur valide une saisie vide.
    """
    raise NotImplementedError("À toi de jouer : appelle input(prompt), nettoie et valide.")
