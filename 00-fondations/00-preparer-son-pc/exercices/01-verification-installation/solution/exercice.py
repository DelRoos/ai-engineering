"""Solution de référence : la vérification de ton installation.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""

from pathlib import Path


def is_python_ready(version_info: tuple[int, int]) -> bool:
    """Indique si la version de Python atteint le minimum requis (3.11).

    Args:
        version_info: couple (majeur, mineur), par exemple (3, 12).

    Returns:
        True si la version est supérieure ou égale à (3, 11), False sinon.
    """
    # On compare directement le couple (majeur, mineur) au seuil (3, 11)
    return version_info >= (3, 11)


def missing_tools(
    required_tools: list[str], available_tools: set[str]
) -> list[str]:
    """Renvoie la liste triée des outils requis qui manquent sur le PC.

    Args:
        required_tools: noms des outils attendus (ex. ["git", "pytest"]).
        available_tools: ensemble des outils détectés dans le terminal.

    Returns:
        Liste triée par ordre alphabétique des outils absents.
    """
    # On garde chaque outil requis absent de l'ensemble disponible
    missing = [tool for tool in required_tools if tool not in available_tools]
    return sorted(missing)


def has_repo_files(repo_root: Path, expected_files: list[str]) -> bool:
    """Vérifie que tous les fichiers attendus existent dans le dépôt cloné.

    Args:
        repo_root: chemin du dossier racine du dépôt.
        expected_files: chemins relatifs attendus depuis repo_root.

    Returns:
        True si chaque fichier existe, False dès qu'un fichier manque.
    """
    # Chaque chemin relatif est combiné avec la racine du dépôt
    for relative_path in expected_files:
        if not (repo_root / relative_path).exists():
            return False
    return True


def extract_error_type(traceback_text: str) -> str:
    """Extrait le nom de l'erreur sur la dernière ligne non vide d'un traceback.

    Args:
        traceback_text: texte complet affiché par Python lors d'une erreur.

    Returns:
        Le type d'erreur (avant le symbole ':'), sans espaces autour.

    Raises:
        ValueError: si le texte ne contient aucune ligne non vide.
    """
    # On lit un traceback de bas en haut : on cherche la dernière ligne non vide
    lines = [line.strip() for line in traceback_text.splitlines() if line.strip()]
    if not lines:
        raise ValueError("le texte du traceback est vide")
    last_line = lines[-1]
    return last_line.split(":", maxsplit=1)[0].strip()
