"""Exercice : conditions et boucles en shell.

Complète les fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/02-outils/exercices/16-conditions-et-boucles-shell
"""

from __future__ import annotations


def evaluate_shell_condition(expr: str, env: dict[str, object] | None = None) -> bool:
    """Évalue une condition bash `[ ... ]` ou `[[ ... ]]` dans un environnement simulé."""
    raise NotImplementedError(
        "À toi de jouer : gère -e/-f/-d/-s, -z/-n, =/!=, -eq/-ne/-lt/-le/-gt/-ge, !, && et ||."
    )


def audit_conditions_and_loops(script_text: str) -> list[dict[str, object]]:
    """Détecte les erreurs de crochets, les opérateurs texte sur des nombres et les blocs non fermés."""
    raise NotImplementedError(
        "À toi de jouer : repère missing_bracket_space, string_op_for_number, unclosed_if et unclosed_loop."
    )


def build_check_pages_script(pages_dir: str, min_stock: int) -> str:
    """Construit un script bash de contrôle des fiches Markdown et du stock minimal."""
    raise NotImplementedError(
        "À toi de jouer : génère un script vérifiant le dossier, le stock avec -lt et les fichiers .md avec for."
    )
