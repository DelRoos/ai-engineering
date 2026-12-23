"""Tests de l'exercice « Processus, signaux et éditeur nano »."""

import pytest
from exercice import (
    choose_kill_command,
    find_heavy_processes,
    parse_ps_aux,
    resolve_editor_command,
)


def test_parse_ps_aux_et_find_heavy():
    sortie_ps = (
        "USER       PID %CPU %MEM    VSZ   RSS TTY      STAT START   TIME COMMAND\n"
        "koffi     2101  0.5  0.8  12300  4100 pts/0    S+   09:00   0:01 python3 -m http.server 8080\n"
        "aicha     3410 88.2  3.4  54200 18200 pts/1    R+   09:05   2:14 python3 sync_karite.py --full\n"
        "aicha     3520 62.0  1.1  32100  9100 pts/2    R    09:06   0:45 gzip -k export.tar\n"
    )
    procs = parse_ps_aux(sortie_ps)
    assert len(procs) == 3, f"3 processus attendus, obtenu {len(procs)}."
    assert procs[0] == {
        "user": "koffi",
        "pid": 2101,
        "cpu": 0.5,
        "mem": 0.8,
        "stat": "S+",
        "command": "python3 -m http.server 8080",
    }, f"Parsing incorrect sur le premier processus : {procs[0]}"

    lourds = find_heavy_processes(procs, min_cpu=60.0)
    assert [p["pid"] for p in lourds] == [3410, 3520], (
        "Les processus >= 60% CPU doivent être triés par CPU décroissant."
    )

    lourds_py = find_heavy_processes(procs, min_cpu=50.0, command_filter="python3")
    assert [p["pid"] for p in lourds_py] == [3410], (
        "Le filtre 'python3' ne doit garder que le PID 3410."
    )

    with pytest.raises(ValueError):
        parse_ps_aux("aicha 1234 10.0")


def test_choose_kill_command():
    premier_essai = choose_kill_command(3410, attempts_with_sigterm=0)
    assert premier_essai == {
        "signal": "SIGTERM",
        "signal_number": 15,
        "command": "kill 3410",
        "force": False,
    }, f"Premier essai doit utiliser SIGTERM (15) : {premier_essai}"

    dernier_recours = choose_kill_command(3410, attempts_with_sigterm=1)
    assert dernier_recours == {
        "signal": "SIGKILL",
        "signal_number": 9,
        "command": "kill -9 3410",
        "force": True,
    }, f"Après échec de SIGTERM, il faut utiliser SIGKILL (9) : {dernier_recours}"

    for bad_pid, bad_att in [(0, 0), (-5, 0), (100, -1)]:
        with pytest.raises(ValueError):
            choose_kill_command(bad_pid, bad_att)


def test_resolve_editor_command():
    assert resolve_editor_command("save_nano") == "Ctrl+O puis Entrée", (
        "Enregistrer dans nano demande Ctrl+O puis Entrée."
    )
    assert resolve_editor_command("quit_nano") == "Ctrl+X", (
        "Quitter nano utilise Ctrl+X."
    )
    assert resolve_editor_command("search_nano") == "Ctrl+W", (
        "Chercher dans nano utilise Ctrl+W."
    )
    assert resolve_editor_command("cut_line_nano") == "Ctrl+K", (
        "Couper une ligne dans nano utilise Ctrl+K."
    )
    assert resolve_editor_command("paste_nano") == "Ctrl+U", (
        "Coller dans nano utilise Ctrl+U."
    )
    assert resolve_editor_command("quit_vim_force") == "Échap puis :q! puis Entrée", (
        "Quitter Vim sans enregistrer utilise Échap puis :q! puis Entrée."
    )
    with pytest.raises(ValueError):
        resolve_editor_command("inconnu")
