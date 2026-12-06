"""Solution de référence : valider et nettoyer une saisie utilisateur.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""


def parse_order_input(raw_input: str) -> str:
    """Nettoie et valide une saisie de commande au format 'produit : quantité'.

    Ne fait jamais appel à eval(). Vérifie que le texte n'est pas vide,
    contient un seul ':', un nom de produit non vide et une quantité entière > 0.

    Args:
        raw_input: texte saisi par l'utilisateur (ex. "  Beignet : 5 ").

    Returns:
        La commande normalisée au format "<produit> x<quantité>" (ex. "beignet x5").

    Raises:
        ValueError: si le format est invalide, le produit vide ou la quantité <= 0.
    """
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

    return f"{product} x{quantity}"


def ask_product_name(prompt: str = "Produit : ") -> str:
    """Demande un nom de produit à l'utilisateur via input() et le nettoie.

    Args:
        prompt: message affiché à l'utilisateur.

    Returns:
        Le nom du produit nettoyé et en minuscules.

    Raises:
        ValueError: si l'utilisateur valide une saisie vide.
    """
    raw = input(prompt)
    cleaned = raw.strip().lower()
    if len(cleaned) == 0:
        raise ValueError("Le nom du produit ne peut pas être vide.")
    return cleaned
