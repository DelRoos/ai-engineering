"""Solution de référence : documenter et écrire un convertisseur FCFA.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""


def convert_xof_to_eur(amount_xof: int, *, rate: float = 655.957) -> float:
    """Convertit un montant en francs CFA (XOF) vers l'euro (EUR).

    Args:
        amount_xof: montant en XOF (entier positif ou nul).
        rate: taux de change XOF pour 1 EUR (strictement positif).

    Returns:
        Montant en euros arrondi à 2 décimales.

    Raises:
        ValueError: si amount_xof < 0 ou si rate <= 0.
    """
    if amount_xof < 0:
        raise ValueError("Le montant en XOF ne peut pas être négatif.")
    if rate <= 0:
        raise ValueError("Le taux de change doit être strictement positif.")
    return round(amount_xof / rate, 2)


def allocate_budget(total_xof: int, ratios: dict[str, float]) -> dict[str, int]:
    """Répartit un budget en XOF selon des proportions par poste de dépense.

    Args:
        total_xof: budget total en XOF (positif ou nul).
        ratios: dictionnaire {poste: proportion} dont la somme vaut 1.0.

    Returns:
        Dictionnaire {poste: montant_arrondi_en_XOF}.

    Raises:
        ValueError: si total_xof < 0, ratios est vide, une proportion < 0 ou la somme != 1.
    """
    if total_xof < 0:
        raise ValueError("Le budget total ne peut pas être négatif.")
    if not ratios:
        raise ValueError("Le dictionnaire des proportions ne peut pas être vide.")
    for label, ratio in ratios.items():
        if ratio < 0:
            raise ValueError(f"La proportion pour '{label}' ne peut pas être négative.")
    if round(sum(ratios.values()), 6) != 1.0:
        raise ValueError("La somme des proportions doit être égale à 1.0.")

    return {label: round(total_xof * ratio) for label, ratio in ratios.items()}


def format_fcfa(amount: int, currency: str = "XOF") -> str:
    """Formate un montant entier avec des espaces comme séparateurs de milliers.

    Args:
        amount: montant entier positif ou nul.
        currency: code de la devise (par défaut 'XOF').

    Returns:
        Chaîne formatée, par exemple '15 000 XOF'.

    Raises:
        ValueError: si amount < 0 ou si currency est vide.
    """
    if amount < 0:
        raise ValueError("Le montant ne peut pas être négatif.")
    cleaned_currency = currency.strip()
    if not cleaned_currency:
        raise ValueError("La devise ne peut pas être vide.")
    formatted_number = f"{amount:,}".replace(",", " ")
    return f"{formatted_number} {cleaned_currency}"
