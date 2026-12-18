"""Exercice : redirections et pipes du terminal.

Complète les fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/02-outils/exercices/05-redirections-et-pipes
"""

from __future__ import annotations

from pathlib import Path


def simulate_redirection(
    stdout_text: str,
    stderr_text: str,
    stdout_target: str | None = None,
    stdout_append: bool = False,
    stderr_target: str | None = None,
    stderr_append: bool = False,
    combine: bool = False,
    workdir: Path | None = None,
) -> tuple[str, str]:
    """Simule `>`, `>>`, `2>`, `2>>`, `&>` et `/dev/null`, puis renvoie `(ecran_stdout, ecran_stderr)`."""
    raise NotImplementedError(
        "À toi de jouer : gère combine (&>), /dev/null, écrasement (>) et ajout (>>)."
    )


def run_pipeline(
    lines: list[str],
    commands: list[tuple[str, str]],
    tee_file: Path | None = None,
    tee_append: bool = False,
) -> list[str]:
    """Enchaîne des commandes (`grep`, `grep_i`, `grep_v`, `head`) comme un pipe `|`, avec `tee` optionnel."""
    raise NotImplementedError(
        "À toi de jouer : applique chaque étape du pipeline sur les lignes, puis écris avec tee si demandé."
    )
