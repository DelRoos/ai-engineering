"""Exercice : fonctions shell et accès distant SSH.

Complète les fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/02-outils/exercices/17-fonctions-shell-et-ssh
"""

from __future__ import annotations


def parse_ssh_config(config_text: str) -> dict[str, dict[str, object]]:
    """Analyse le contenu d'un fichier `~/.ssh/config` en dictionnaire indexé par `Host`."""
    raise NotImplementedError(
        "À toi de jouer : extrais chaque bloc Host avec hostname, user et port (22 par défaut)."
    )


def build_transfer_command(
    tool: str,
    source: str,
    target_path: str,
    host_alias: str,
    host_config: dict[str, object] | None = None,
    use_alias: bool = True,
    recursive: bool = False,
) -> str:
    """Construit une commande `scp` ou `rsync` avec ou sans raccourci `~/.ssh/config`."""
    raise NotImplementedError(
        "À toi de jouer : gère scp (-P, -r) et rsync (-avz, -e \"ssh -p ...\"), avec ou sans alias."
    )


def audit_shell_functions(script_text: str) -> list[dict[str, object]]:
    """Audite les fonctions bash : accolades, `local` et arguments de `return`."""
    raise NotImplementedError(
        "À toi de jouer : détecte missing_brace_space, global_var_in_function et non_numeric_return."
    )
