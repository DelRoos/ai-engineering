"""Exercice : droits sur les fichiers, chmod et diagnostic Permission denied.

Complète les fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/02-outils/exercices/10-droits-et-chmod
"""

from __future__ import annotations


def parse_ls_permissions(ls_line: str) -> dict[str, str]:
    """Analyse les droits d'une ligne `ls -l` (type, blocs u/g/o et mode octal)."""
    raise NotImplementedError(
        "À toi de jouer : extrais le type (-/d/l), les blocs u/g/o et le mode octal sur 3 chiffres."
    )


def apply_chmod(current_octal: str, mode: str) -> str:
    """Applique un mode `chmod` octal ('755') ou symbolique ('u+x,go-w') à un mode octal."""
    raise NotImplementedError(
        "À toi de jouer : gère les modes octaux (3 chiffres) et symboliques (u/g/o/a avec +/-/=)."
    )


def diagnose_permission_denied(
    entry_type: str,
    octal_mode: str,
    relation: str,
    action: str,
) -> dict[str, object]:
    """Vérifie si une action est autorisée et propose le `chmod` correctif si besoin."""
    raise NotImplementedError(
        "À toi de jouer : vérifie le bit r/w/x requis selon entry_type, relation et action."
    )
