"""Exercice : planification de tâches avec cron.

Complète les fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/02-outils/exercices/18-cron-planification
"""

from __future__ import annotations


def parse_cron_schedule(expr: str) -> dict[str, list[int]]:
    """Analyse les 5 champs horaires d'une expression cron."""
    raise NotImplementedError(
        "À toi de jouer : valide minute, hour, day_of_month, month et day_of_week (*, */N, A-B, A,B)."
    )


def audit_crontab_line(line: str) -> dict[str, object]:
    """Audite une ligne crontab et signale les pièges classiques (chemins, logs, commentaires)."""
    raise NotImplementedError(
        "À toi de jouer : détecte relative_path, missing_log_redirect, missing_stderr_redirect et inline_comment."
    )


def build_crontab_entry(
    minute: str,
    hour: str,
    day_of_month: str,
    month: str,
    day_of_week: str,
    command: str,
    log_path: str,
) -> str:
    """Construit une ligne crontab sûre avec chemins absolus, redirection des logs et saut de ligne."""
    raise NotImplementedError(
        "À toi de jouer : assemble les 5 champs, la commande absolue et `>> log_path 2>&1\\n`."
    )
