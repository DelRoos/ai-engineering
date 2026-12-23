"""Solution de référence : processus, signaux (SIGTERM/SIGKILL) et raccourcis nano.

N'ouvre ce fichier qu'après avoir réussi l'exercice, pour comparer.
"""

from __future__ import annotations

_EDITOR_SHORTCUTS = {
    "save_nano": "Ctrl+O puis Entrée",
    "quit_nano": "Ctrl+X",
    "search_nano": "Ctrl+W",
    "cut_line_nano": "Ctrl+K",
    "paste_nano": "Ctrl+U",
    "quit_vim_force": "Échap puis :q! puis Entrée",
}


def parse_ps_aux(ps_output: str) -> list[dict[str, object]]:
    """Analyse la sortie texte de `ps aux` en liste de dictionnaires."""
    processes: list[dict[str, object]] = []
    for raw_line in ps_output.splitlines():
        line = raw_line.strip()
        if not line:
            continue
        fields = line.split(None, 10)
        if fields[0] == "USER" and len(fields) >= 2 and fields[1] == "PID":
            continue
        if len(fields) < 11:
            raise ValueError(f"Ligne ps aux incomplète ({len(fields)} colonnes) : {line!r}.")
        processes.append(
            {
                "user": fields[0],
                "pid": int(fields[1]),
                "cpu": float(fields[2]),
                "mem": float(fields[3]),
                "stat": fields[7],
                "command": fields[10],
            }
        )
    return processes


def find_heavy_processes(
    processes: list[dict[str, object]],
    min_cpu: float = 50.0,
    command_filter: str | None = None,
) -> list[dict[str, object]]:
    """Filtre les processus avec `%CPU >= min_cpu` et tri décroissant par CPU."""
    filtered = [
        proc
        for proc in processes
        if float(proc["cpu"]) >= min_cpu
        and (command_filter is None or command_filter in str(proc["command"]))
    ]
    return sorted(filtered, key=lambda p: (-float(p["cpu"]), int(p["pid"])))


def choose_kill_command(pid: int, attempts_with_sigterm: int = 0) -> dict[str, object]:
    """Choisit `kill <PID>` (SIGTERM) d'abord, puis `kill -9 <PID>` (SIGKILL) si bloqué."""
    if pid <= 0:
        raise ValueError(f"Le PID doit être strictement positif, pas {pid}.")
    if attempts_with_sigterm < 0:
        raise ValueError(f"Le nombre de tentatives ne peut pas être négatif : {attempts_with_sigterm}.")

    if attempts_with_sigterm == 0:
        return {
            "signal": "SIGTERM",
            "signal_number": 15,
            "command": f"kill {pid}",
            "force": False,
        }
    return {
        "signal": "SIGKILL",
        "signal_number": 9,
        "command": f"kill -9 {pid}",
        "force": True,
    }


def resolve_editor_command(action: str) -> str:
    """Renvoie la séquence clavier exacte pour une action dans `nano` ou `Vim`."""
    if action not in _EDITOR_SHORTCUTS:
        raise ValueError(f"Action d'éditeur inconnue : {action!r}.")
    return _EDITOR_SHORTCUTS[action]
