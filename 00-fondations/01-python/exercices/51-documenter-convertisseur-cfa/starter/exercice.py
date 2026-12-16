"""Exercice : documenter et écrire un convertisseur FCFA.

Complète le code ET les docstrings (Args:, Returns:, Raises:) des fonctions ci-dessous,
puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/51-documenter-convertisseur-cfa
"""


def convert_xof_to_eur(amount_xof: int, *, rate: float = 655.957) -> float:
    """À documenter."""
    # Contrôles fournis. Garde ces lignes.
    if amount_xof < 0:
        raise ValueError("Le montant en XOF ne peut pas être négatif.")
    if rate <= 0:
        raise ValueError("Le taux de change doit être strictement positif.")
    # À toi de compléter la suite et la docstring.
    raise NotImplementedError("À toi de jouer : renvoie round(amount_xof / rate, 2).")


def allocate_budget(total_xof: int, ratios: dict[str, float]) -> dict[str, int]:
    """À documenter."""
    # Contrôles fournis. Garde ces lignes.
    if total_xof < 0:
        raise ValueError("Le budget total ne peut pas être négatif.")
    if not ratios:
        raise ValueError("Le dictionnaire des proportions ne peut pas être vide.")
    for label, ratio in ratios.items():
        if ratio < 0:
            raise ValueError(f"La proportion pour '{label}' ne peut pas être négative.")
    if round(sum(ratios.values()), 6) != 1.0:
        raise ValueError("La somme des proportions doit être égale à 1.0.")
    # À toi de compléter la suite et la docstring.
    raise NotImplementedError("À toi de jouer : répartis total_xof selon ratios.")


def format_fcfa(amount: int, currency: str = "XOF") -> str:
    """À documenter."""
    # Contrôles fournis. Garde ces lignes.
    if amount < 0:
        raise ValueError("Le montant ne peut pas être négatif.")
    cleaned_currency = currency.strip()
    if not cleaned_currency:
        raise ValueError("La devise ne peut pas être vide.")
    # À toi de compléter la suite et la docstring.
    raise NotImplementedError("À toi de jouer : formate amount avec des espaces et la devise.")
