"""Solution de l'exercice : Git dans VS Code (Source Control, diff et commit)."""

from __future__ import annotations

_VAGUE_MESSAGES = {
    "modif",
    "modifs",
    "test",
    "tests",
    "fix",
    "wip",
    "update",
    "changement",
    "changements",
}


def parse_source_control_status(porcelain_output: str) -> dict[str, object]:
    """Convertit une sortie `git status -s` en sections Source Control de VS Code."""
    if type(porcelain_output) is not str:
        raise ValueError("La sortie git status doit être une chaîne de caractères.")

    changes: list[dict[str, str]] = []
    staged_changes: list[dict[str, str]] = []

    for raw_line in porcelain_output.splitlines():
        if not raw_line.strip():
            continue
        if len(raw_line) < 4 or raw_line[2] != " ":
            raise ValueError(f"Ligne de statut Git invalide : {raw_line!r}")

        index_code = raw_line[0]
        worktree_code = raw_line[1]
        path = raw_line[3:].strip()
        if not path:
            raise ValueError(f"Chemin manquant dans la ligne : {raw_line!r}")

        if index_code == "?" and worktree_code == "?":
            changes.append({"path": path, "badge": "U"})
            continue

        if index_code != " ":
            staged_changes.append({"path": path, "badge": index_code})
        if worktree_code != " ":
            changes.append({"path": path, "badge": worktree_code})

    staged_paths = {item["path"] for item in staged_changes}
    change_paths = {item["path"] for item in changes}
    both_sections = sorted(staged_paths & change_paths)
    badge_count = len(staged_paths | change_paths)

    return {
        "changes": changes,
        "staged_changes": staged_changes,
        "both_sections": both_sections,
        "badge_count": badge_count,
    }


def validate_commit_message(message: str) -> dict[str, object]:
    """Vérifie la qualité de la première ligne d'un message de commit."""
    if not isinstance(message, str) or not message.strip():
        raise ValueError("Le message de commit ne peut pas être vide.")

    subject = message.splitlines()[0].strip()
    issues: list[str] = []

    if subject.lower() in _VAGUE_MESSAGES:
        issues.append("vague_message")
    if len(subject) < 10:
        issues.append("too_short")
    if len(subject) > 72:
        issues.append("too_long")
    if subject.endswith("."):
        issues.append("trailing_period")

    return {
        "subject": subject,
        "length": len(subject),
        "issues": issues,
        "valid": len(issues) == 0,
    }


def prepare_commit_plan(
    status_data: dict[str, object],
    files_to_stage: list[str],
    commit_message: str,
    discard_files: list[str] | None = None,
) -> dict[str, object]:
    """Simule Stage Changes (+), Discard Changes et Commit dans Source Control."""
    msg_check = validate_commit_message(commit_message)
    if not msg_check["valid"]:
        raise ValueError(f"Message de commit invalide : {msg_check['issues']}")

    raw_changes = status_data.get("changes", [])
    raw_staged = status_data.get("staged_changes", [])
    if type(raw_changes) is not list or type(raw_staged) is not list:
        raise ValueError("status_data doit contenir les listes 'changes' et 'staged_changes'.")

    changes_map = {item["path"]: item["badge"] for item in raw_changes}
    staged_map = {item["path"]: item["badge"] for item in raw_staged}
    to_discard = list(discard_files) if discard_files is not None else []

    overlap = set(files_to_stage) & set(to_discard)
    if overlap:
        raise ValueError(f"Impossible de stager et d'annuler le même fichier : {sorted(overlap)}")

    for path in files_to_stage:
        if path in changes_map:
            badge = changes_map.pop(path)
            staged_map[path] = "A" if badge == "U" else badge
        elif path not in staged_map:
            raise ValueError(f"Fichier introuvable dans Changes ou Staged Changes : {path!r}")

    discarded: list[str] = []
    for path in to_discard:
        if path not in changes_map:
            raise ValueError(f"Impossible d'annuler un fichier absent de Changes : {path!r}")
        changes_map.pop(path)
        discarded.append(path)

    if not staged_map:
        raise ValueError("Aucun fichier dans Staged Changes pour créer le commit.")

    return {
        "staged_files": sorted(staged_map),
        "remaining_changes": sorted(changes_map),
        "discarded_files": sorted(discarded),
        "commit_message": str(msg_check["subject"]),
    }
