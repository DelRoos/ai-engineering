"""Exercice : réglages VS Code et extensions de l'espace de travail.

Complète les fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/02-outils/exercices/19-vscode-reglages-et-workspace
"""

from __future__ import annotations


def audit_extensions_config(extensions_json: str) -> dict[str, object]:
    """Vérifie `.vscode/extensions.json` : extensions requises et absence d'ajouts lourds."""
    raise NotImplementedError(
        "À toi de jouer : parse le JSON et vérifie les extensions requises et les extensions lourdes."
    )


def resolve_python_formatting(
    user_settings_json: str,
    workspace_settings_json: str,
) -> dict[str, object]:
    """Calcule la configuration Python effective selon les priorités de VS Code."""
    raise NotImplementedError(
        "À toi de jouer : applique la priorité utilisateur -> workspace -> [python] et repère les clés risquées."
    )


def build_workspace_configs(
    tab_size: int = 4,
    extra_recommendations: list[str] | None = None,
) -> dict[str, str]:
    """Génère `.vscode/settings.json` et `.vscode/extensions.json` pour le projet."""
    raise NotImplementedError(
        "À toi de jouer : génère settings_json et extensions_json valides pour VS Code."
    )
