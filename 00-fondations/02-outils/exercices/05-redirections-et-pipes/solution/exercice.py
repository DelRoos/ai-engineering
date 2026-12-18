"""Solution de référence : redirections et pipes du terminal.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""

from __future__ import annotations

from pathlib import Path


def _write_or_append(target_path: Path, text: str, append: bool) -> None:
    """Écrit ou ajoute `text` dans `target_path` selon `append`."""
    if append and target_path.exists():
        previous = target_path.read_text(encoding="utf-8")
        target_path.write_text(previous + text, encoding="utf-8")
    else:
        target_path.write_text(text, encoding="utf-8")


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
    if combine:
        combined = stdout_text + stderr_text
        if stdout_target is None:
            return stdout_text, stderr_text
        if stdout_target != "/dev/null":
            if workdir is None:
                raise ValueError("workdir est requis pour écrire dans un fichier.")
            _write_or_append(workdir / stdout_target, combined, stdout_append)
        return "", ""

    screen_stdout = stdout_text
    if stdout_target is not None:
        if stdout_target != "/dev/null":
            if workdir is None:
                raise ValueError("workdir est requis pour écrire dans un fichier.")
            _write_or_append(workdir / stdout_target, stdout_text, stdout_append)
        screen_stdout = ""

    screen_stderr = stderr_text
    if stderr_target is not None:
        if stderr_target != "/dev/null":
            if workdir is None:
                raise ValueError("workdir est requis pour écrire dans un fichier.")
            _write_or_append(workdir / stderr_target, stderr_text, stderr_append)
        screen_stderr = ""

    return screen_stdout, screen_stderr


def run_pipeline(
    lines: list[str],
    commands: list[tuple[str, str]],
    tee_file: Path | None = None,
    tee_append: bool = False,
) -> list[str]:
    """Enchaîne des commandes (`grep`, `grep_i`, `grep_v`, `head`) comme un pipe `|`, avec `tee` optionnel."""
    current = list(lines)
    for op, arg in commands:
        if op == "grep":
            current = [line for line in current if arg in line]
        elif op == "grep_i":
            needle = arg.lower()
            current = [line for line in current if needle in line.lower()]
        elif op == "grep_v":
            current = [line for line in current if arg not in line]
        elif op == "head":
            count = int(arg)
            if count < 0:
                raise ValueError("head attend un nombre positif ou nul.")
            current = current[:count]
        else:
            raise ValueError(f"Commande de pipeline inconnue : {op!r}")

    if tee_file is not None:
        payload = "\n".join(current) + ("\n" if current else "")
        _write_or_append(tee_file, payload, tee_append)

    return current
