"""Solution de l'exercice : planification de tâches avec cron."""

from __future__ import annotations

_FIELD_SPECS = (
    ("minute", 0, 59),
    ("hour", 0, 23),
    ("day_of_month", 1, 31),
    ("month", 1, 12),
    ("day_of_week", 0, 7),
)


def _parse_cron_field(token: str, name: str, min_val: int, max_val: int) -> list[int]:
    """Analyse un champ horaire crontab (liste, plage, pas `*/N` ou entier)."""
    if not token:
        raise ValueError(f"Champ cron {name} vide.")

    values: set[int] = set()
    for part in token.split(","):
        if not part:
            raise ValueError(f"Virgule mal placée dans le champ {name} : {token!r}")

        if "/" in part:
            pieces = part.split("/")
            if len(pieces) != 2:
                raise ValueError(f"Pas invalide dans {name} : {part!r}")
            base, step_str = pieces
            try:
                step = int(step_str)
            except ValueError as exc:
                raise ValueError(f"Pas non entier dans {name} : {step_str!r}") from exc
            if step <= 0:
                raise ValueError(f"Le pas doit être >= 1 dans {name} : {step}")

            if base == "*":
                start, end = min_val, max_val
            elif "-" in base:
                start, end = _parse_range(base, name, min_val, max_val)
            else:
                raise ValueError(f"Base invalide avant '/' dans {name} : {part!r}")
            values.update(range(start, end + 1, step))
        elif part == "*":
            values.update(range(min_val, max_val + 1))
        elif "-" in part:
            start, end = _parse_range(part, name, min_val, max_val)
            values.update(range(start, end + 1))
        else:
            val = _parse_int_in_range(part, name, min_val, max_val)
            values.add(val)

    return sorted(values)


def _parse_int_in_range(text: str, name: str, min_val: int, max_val: int) -> int:
    """Convertit un entier et vérifie qu'il reste dans `[min_val, max_val]`."""
    try:
        val = int(text)
    except ValueError as exc:
        raise ValueError(f"Valeur non entière dans {name} : {text!r}") from exc
    if not (min_val <= val <= max_val):
        raise ValueError(
            f"Valeur {val} hors plage [{min_val}, {max_val}] pour {name}."
        )
    return val


def _parse_range(text: str, name: str, min_val: int, max_val: int) -> tuple[int, int]:
    """Analyse une plage `A-B` dans `[min_val, max_val]`."""
    pieces = text.split("-")
    if len(pieces) != 2:
        raise ValueError(f"Plage invalide dans {name} : {text!r}")
    start = _parse_int_in_range(pieces[0], name, min_val, max_val)
    end = _parse_int_in_range(pieces[1], name, min_val, max_val)
    if start > end:
        raise ValueError(f"Début > fin dans la plage {text!r} pour {name}.")
    return start, end


def parse_cron_schedule(expr: str) -> dict[str, list[int]]:
    """Analyse les 5 champs horaires d'une expression cron."""
    if not isinstance(expr, str) or not expr.strip():
        raise ValueError("L'expression cron ne peut pas être vide.")

    fields = expr.strip().split()
    if len(fields) != 5:
        raise ValueError(
            f"Une expression cron doit contenir exactement 5 champs, pas {len(fields)}."
        )

    result: dict[str, list[int]] = {}
    for token, (name, min_v, max_v) in zip(fields, _FIELD_SPECS):
        result[name] = _parse_cron_field(token, name, min_v, max_v)
    return result


def audit_crontab_line(line: str) -> dict[str, object]:
    """Audite une ligne crontab et signale les pièges classiques (chemins, logs, commentaires)."""
    if not isinstance(line, str) or not line.strip():
        raise ValueError("La ligne crontab ne peut pas être vide.")

    stripped = line.strip()
    if stripped.startswith("#"):
        raise ValueError("Une ligne de commentaire n'est pas une tâche crontab.")

    parts = stripped.split(None, 5)
    if len(parts) < 6:
        raise ValueError("La ligne doit contenir 5 champs horaires suivis d'une commande.")

    schedule_expr = " ".join(parts[:5])
    command_part = parts[5].strip()
    schedule = parse_cron_schedule(schedule_expr)

    issues: list[str] = []
    cmd_tokens = command_part.split()
    executable = cmd_tokens[0]
    if not executable.startswith("/"):
        issues.append("relative_path")
    else:
        for tok in cmd_tokens[1:]:
            if tok in {">>", ">", "2>&1"}:
                break
            if tok.startswith(("./", "~/")):
                issues.append("relative_path")
                break

    idx_append = command_part.find(">>")
    idx_redir = idx_append if idx_append != -1 else command_part.find(">")
    idx_err = command_part.find("2>&1")

    if idx_redir == -1:
        issues.append("missing_log_redirect")
        issues.append("missing_stderr_redirect")
    else:
        if idx_err == -1 or idx_err < idx_redir:
            issues.append("missing_stderr_redirect")

    if "#" in command_part:
        issues.append("inline_comment")

    return {
        "schedule": schedule,
        "command": command_part,
        "issues": issues,
        "valid": len(issues) == 0,
    }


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
    schedule_expr = f"{minute} {hour} {day_of_month} {month} {day_of_week}"
    parse_cron_schedule(schedule_expr)

    if not isinstance(command, str) or not command.strip():
        raise ValueError("La commande ne peut pas être vide.")
    if not isinstance(log_path, str) or not log_path.strip():
        raise ValueError("Le chemin du fichier log ne peut pas être vide.")

    cmd = command.strip()
    log = log_path.strip()
    if "#" in cmd or "#" in log:
        raise ValueError("Aucun commentaire '#' n'est autorisé sur une ligne de commande cron.")
    if not cmd.split()[0].startswith("/"):
        raise ValueError("La commande doit commencer par un chemin absolu ('/').")
    if not log.startswith("/"):
        raise ValueError("Le fichier de log doit être un chemin absolu ('/').")

    return f"{schedule_expr} {cmd} >> {log} 2>&1\n"
