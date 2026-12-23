"""Exercice : premier script shell, shebang, mode strict et variables.

Complète les fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/02-outils/exercices/15-premier-script-et-variables
"""

from __future__ import annotations


def validate_script_header(script_text: str) -> dict[str, object]:
    """Vérifie le shebang, le mode strict `set -euo pipefail` et les commentaires d'un script."""
    raise NotImplementedError(
        "À toi de jouer : vérifie la ligne 1 (#!), la présence de `set -euo pipefail` et les commentaires."
    )


def diagnose_variable_issues(script_text: str) -> list[dict[str, object]]:
    """Repère les erreurs courantes de variables : espaces autour de `=`, guillemets manquants ou simples."""
    raise NotImplementedError(
        "À toi de jouer : détecte `assignment_spaces`, `unquoted_variable` et `single_quoted_variable`."
    )


def build_export_script(script_name: str, default_product: str, target_dir: str) -> str:
    """Construit un script bash propre avec shebang portable, mode strict et variables protégées."""
    raise NotImplementedError(
        "À toi de jouer : génère un script valide avec #!/usr/bin/env bash, set -euo pipefail et guillemets doubles."
    )
