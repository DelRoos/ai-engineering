"""Exercice : valider et générer un README.md GFM pour Kara.

Complète les fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/02-outils/exercices/21-markdown-readme-kara
"""

from __future__ import annotations


def validate_markdown_readme(markdown_text: str) -> dict[str, object]:
    """Vérifie la structure GFM complète d'un fichier README.md."""
    raise NotImplementedError(
        "À toi de jouer : vérifie titres, tableau (ligne vide avant), liens, images avec alt, bloc de code étiqueté et tâches."
    )


def build_price_table(products: list[dict[str, object]]) -> str:
    """Construit un tableau GFM de tarifs avec prix alignés à droite."""
    raise NotImplementedError(
        "À toi de jouer : construis le tableau Markdown avec | :--- | :--- | ---: | et échappe les |."
    )


def build_kara_readme(
    project_title: str,
    logo_path: str,
    logo_alt: str,
    guide_path: str,
    products: list[dict[str, object]],
    run_command: str,
    tasks: list[tuple[str, bool]],
) -> str:
    """Génère un README.md GFM complet pour la coopérative de Kara."""
    raise NotImplementedError(
        "À toi de jouer : assemble toutes les sections GFM pour obtenir un README valide."
    )
