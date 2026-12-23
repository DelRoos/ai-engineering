"""Exercice : processus, signaux (SIGTERM/SIGKILL) et raccourcis nano.

Complète les fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/02-outils/exercices/13-processus-et-signaux
"""

from __future__ import annotations


def parse_ps_aux(ps_output: str) -> list[dict[str, object]]:
    """Analyse la sortie texte de `ps aux` en liste de dictionnaires."""
    raise NotImplementedError(
        "À toi de jouer : ignore l'en-tête et extrais user, pid, cpu, mem, stat et command."
    )


def find_heavy_processes(
    processes: list[dict[str, object]],
    min_cpu: float = 50.0,
    command_filter: str | None = None,
) -> list[dict[str, object]]:
    """Filtre les processus avec `%CPU >= min_cpu` et tri décroissant par CPU."""
    raise NotImplementedError(
        "À toi de jouer : filtre selon min_cpu et command_filter, puis trie par cpu décroissant."
    )


def choose_kill_command(pid: int, attempts_with_sigterm: int = 0) -> dict[str, object]:
    """Choisit `kill <PID>` (SIGTERM) d'abord, puis `kill -9 <PID>` (SIGKILL) si bloqué."""
    raise NotImplementedError(
        "À toi de jouer : utilise SIGTERM (15) au premier essai, puis SIGKILL (9) ensuite."
    )


def resolve_editor_command(action: str) -> str:
    """Renvoie la séquence clavier exacte pour une action dans `nano` ou `Vim`."""
    raise NotImplementedError(
        "À toi de jouer : associe chaque action nano/Vim à sa séquence clavier exacte."
    )
