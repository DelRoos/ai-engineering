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
    # Contrôles fournis. Garde ces lignes.
    cleaned = raw_input.strip()
    parts = cleaned.split(":")
    if len(parts) != 2:
        raise ValueError(f"Format attendu 'produit : quantité', reçu {raw_input!r}")

    product = parts[0].strip().lower()
    if len(product) == 0:
        raise ValueError("Le nom du produit ne peut pas être vide.")

    try:
        quantity = int(parts[1].strip())
    except ValueError as exc:
        raise ValueError(f"La quantité doit être un entier valide, reçu {parts[1]!r}") from exc

    if quantity <= 0:
        raise ValueError(f"La quantité doit être strictement positive, reçu {quantity}")
    # À toi de compléter la suite.
    raise NotImplementedError("À toi de jouer : assemble product et quantity au format demandé.")


def ask_product_name(prompt: str = "Produit : ") -> str:
    """Demande un nom de produit à l'utilisateur via input() et le nettoie.

    Args:
        prompt: message affiché à l'utilisateur.

    Returns:
        Le nom du produit nettoyé et en minuscules.

    Raises:
        ValueError: si l'utilisateur valide une saisie vide.
    """
    # Remplace None par la saisie du nom, nettoyée et en minuscules.
    cleaned = None
    if cleaned is None:
        raise NotImplementedError("Utilise input avec le message fourni.")
    if not cleaned:
        raise ValueError("Le nom du produit est vide.")
    return cleaned
