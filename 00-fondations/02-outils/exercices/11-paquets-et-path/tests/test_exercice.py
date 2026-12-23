"""Tests de l'exercice « Paquets apt/pip et variable $PATH »."""

import pytest
from exercice import diagnose_apt_command, prepend_to_path, resolve_command_in_path


def test_resolve_command_in_path():
    exes = {
        "/home/aicha/.local/bin": {"karite-sync", "python3"},
        "/usr/local/bin": {"python3"},
        "/usr/bin": {"grep", "curl"},
    }
    path_env = "/home/aicha/.local/bin:/usr/local/bin:/usr/bin"

    # Priorité de gauche à droite
    res_py = resolve_command_in_path("python3", path_env, exes)
    assert res_py == {
        "found": True,
        "path": "/home/aicha/.local/bin/python3",
        "exit_code": 0,
        "searched_in_path": True,
    }, f"Le premier dossier de PATH doit gagner : {res_py}"

    # Commande absente -> code 127
    res_missing = resolve_command_in_path("jq", path_env, exes)
    assert res_missing == {
        "found": False,
        "path": None,
        "exit_code": 127,
        "searched_in_path": True,
    }, f"Une commande absente doit renvoyer exit_code=127 : {res_missing}"

    # Chemin contenant '/' -> ne cherche pas dans $PATH
    res_direct = resolve_command_in_path("/usr/bin/curl", "/home/aicha/.local/bin", exes)
    assert res_direct == {
        "found": True,
        "path": "/usr/bin/curl",
        "exit_code": 0,
        "searched_in_path": False,
    }, f"Un chemin avec '/' doit être résolu directement sans $PATH : {res_direct}"

    # Segment vide dans PATH = '.'
    res_dot = resolve_command_in_path("script.sh", ":/usr/bin", {".": {"script.sh"}})
    assert res_dot["found"] is True and res_dot["path"] == "./script.sh", (
        "Un segment vide dans PATH correspond au dossier courant '.'."
    )

    with pytest.raises(ValueError):
        resolve_command_in_path("", path_env, exes)


def test_prepend_to_path():
    assert prepend_to_path("/usr/bin:/bin", "/home/koffi/.local/bin") == (
        "/home/koffi/.local/bin:/usr/bin:/bin"
    ), "Le nouveau dossier doit être placé en tête sans perdre les anciens."

    assert prepend_to_path("", "/opt/outils") == "/opt/outils", (
        "Si PATH est vide, seul le nouveau dossier doit être renvoyé."
    )

    assert prepend_to_path("/usr/bin:/opt/outils:/bin", "/opt/outils") == (
        "/opt/outils:/usr/bin:/bin"
    ), "Un dossier déjà présent doit remonter en tête sans doublon."

    for bad in ("", "a:b"):
        with pytest.raises(ValueError):
            prepend_to_path("/usr/bin", bad)


def test_diagnose_apt_command():
    # apt install sans sudo
    d1 = diagnose_apt_command("apt install curl", index_updated=True)
    assert d1["ok"] is False and d1["suggestion"] == "sudo apt install curl", (
        f"apt install sans sudo doit être refusé : {d1}"
    )

    # apt install avec sudo mais index périmé
    d2 = diagnose_apt_command("sudo apt install curl", index_updated=False)
    assert d2["ok"] is False and d2["suggestion"] == "sudo apt update && sudo apt install curl", (
        f"Avec index_updated=False, il faut suggérer sudo apt update : {d2}"
    )

    # apt show sans sudo -> valide
    d3 = diagnose_apt_command("apt show curl", index_updated=False)
    assert d3["ok"] is True and d3["manager"] == "apt", (
        f"apt show ne nécessite pas sudo : {d3}"
    )

    # sudo pip -> interdit
    d4 = diagnose_apt_command("sudo pip install pytest")
    assert d4["ok"] is False and d4["manager"] == "pip" and d4["suggestion"] == "pip install pytest", (
        f"sudo pip doit être refusé : {d4}"
    )

    # pip sans sudo -> valide
    assert diagnose_apt_command("pip install pytest")["ok"] is True, (
        "pip sans sudo doit être accepté."
    )

    for bad in ("", "sudo", "brew install jq", "sudo apt foo"):
        with pytest.raises(ValueError):
            diagnose_apt_command(bad)
