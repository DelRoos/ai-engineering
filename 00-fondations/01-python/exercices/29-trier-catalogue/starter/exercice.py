"""Exercice : trier le catalogue et les ventes avec sorted.

Complète les fonctions ci-dessous, puis lance les tests :
    python outils/check.py 00-fondations/01-python/exercices/29-trier-catalogue
"""


def sort_amounts_desc(amounts: list[int]) -> list[int]:
    """Renvoie une nouvelle liste des montants triés du plus grand au plus petit.

    Args:
        amounts: liste de montants en FCFA.

    Returns:
        Une nouvelle liste triée par ordre décroissant.
    """
    raise NotImplementedError("À toi de jouer : utilise sorted avec reverse=True.")


def sort_by_name_length(names: list[str]) -> list[str]:
    """Trie des noms de produits par longueur croissante sans modifier l'originale.

    Args:
        names: liste des noms d'articles.

    Returns:
        Une nouvelle liste triée du nom le plus court au plus long.
    """
    raise NotImplementedError("À toi de jouer : utilise sorted avec key=len.")


def top_n_sales(amounts: list[int], n: int) -> list[int]:
    """Renvoie les n plus grosses ventes dans l'ordre décroissant.

    Args:
        amounts: liste des montants de ventes en FCFA.
        n: nombre de ventes à retenir (>= 0).

    Returns:
        Les n plus grands montants (ou tous si n dépasse la taille de la liste).

    Raises:
        ValueError: si n est strictement négatif.
    """
    # Contrôles fournis. Garde ces lignes.
    if n < 0:
        raise ValueError("Le nombre n doit être positif ou nul.")
    # À toi de compléter la suite.
    raise NotImplementedError("À toi de jouer : trie par ordre décroissant puis tranche [:n].")
