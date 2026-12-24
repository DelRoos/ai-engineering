"""Exercice : marquer et gérer les versions avec git tag.

Complète les fonctions ci-dessous puis lance les tests :
    python outils/check.py 00-fondations/02-outils/exercices/26-tags-de-version
"""

from __future__ import annotations

from pathlib import Path


def create_release_tag(
    repo_dir: Path | str,
    tag_name: str,
    message: str | None = None,
    target_commit: str | None = None,
) -> dict[str, object]:
    """Crée un tag léger (message=None) ou annoté (message fourni) sur un commit."""
    raise NotImplementedError(
        "À toi de jouer : crée un tag léger ou annoté (-a -m) sur target_commit puis inspecte-le avec git show."
    )


def list_and_filter_tags(
    repo_dir: Path | str,
    pattern: str | None = None,
) -> list[str]:
    """Liste les tags locaux, éventuellement filtrés par `pattern` (avec `-l`)."""
    raise NotImplementedError(
        "À toi de jouer : appelle git tag (ou git tag -l <pattern>) et renvoie la liste triée."
    )


def delete_local_tag(repo_dir: Path | str, tag_name: str) -> dict[str, object]:
    """Supprime un tag local avec `git tag -d` et renvoie la liste restante."""
    raise NotImplementedError(
        "À toi de jouer : supprime tag_name avec git tag -d et renvoie les tags restants."
    )
