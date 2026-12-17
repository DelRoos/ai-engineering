"""Tests de l'exercice « Journal de caisse avec else et finally »."""

from pathlib import Path

import pytest
from exercice import execute_with_cleanup, process_daily_file


def test_execute_with_cleanup_succes_erreur_et_propagation():
    log_ok: list[str] = []
    res_ok = execute_with_cleanup(lambda: 4250, log_ok)
    assert res_ok == ("ok", 4250), (
        f"En cas de succès, execute_with_cleanup doit renvoyer ('ok', 4250), obtenu {res_ok!r}."
    )
    assert log_ok == ["succes", "nettoyage"], (
        f"En cas de succès, cleanup_log doit contenir ['succes', 'nettoyage'] dans cet ordre, "
        f"obtenu {log_ok!r}."
    )

    log_val: list[str] = []
    def _bad_value() -> int:
        raise ValueError("montant illisible")

    res_val = execute_with_cleanup(_bad_value, log_val)
    assert res_val == ("erreur", None), (
        f"Sur ValueError, execute_with_cleanup doit renvoyer ('erreur', None), obtenu {res_val!r}."
    )
    assert log_val == ["nettoyage"], (
        f"Sur ValueError, 'succes' ne doit pas être ajouté et 'nettoyage' doit l'être ; "
        f"obtenu {log_val!r}."
    )

    log_zero: list[str] = []
    res_zero = execute_with_cleanup(lambda: 100 // 0, log_zero)
    assert res_zero == ("erreur", None), (
        f"Sur ZeroDivisionError, execute_with_cleanup doit renvoyer ('erreur', None), "
        f"obtenu {res_zero!r}."
    )
    assert log_zero == ["nettoyage"], (
        f"Sur ZeroDivisionError, cleanup_log doit valoir ['nettoyage'], obtenu {log_zero!r}."
    )

    log_prop: list[str] = []
    def _fatal() -> int:
        raise RuntimeError("panne réseau")

    with pytest.raises(RuntimeError):
        execute_with_cleanup(_fatal, log_prop)
    assert log_prop == ["nettoyage"], (
        f"Même si une exception non attrapée (RuntimeError) est propagée, finally doit "
        f"ajouter 'nettoyage' à cleanup_log ; obtenu {log_prop!r}."
    )


def test_process_daily_file_valide_absent_et_corrompu(tmp_path: Path):
    fichier_ok = tmp_path / "abidjan_lundi.txt"
    fichier_ok.write_text("1500\n\n2750\n750\n", encoding="utf-8")

    log_ok: list[str] = []
    total = process_daily_file(fichier_ok, log_ok)
    assert total == 5000, (
        f"La somme de 1500 + 2750 + 750 doit valoir 5000, obtenu {total!r}."
    )
    assert log_ok == ["valide", "termine"], (
        f"Pour un fichier valide, status_log doit valoir ['valide', 'termine'], obtenu {log_ok!r}."
    )

    log_absent: list[str] = []
    res_absent = process_daily_file(tmp_path / "inconnu.txt", log_absent)
    assert res_absent == -1, (
        f"Pour un fichier absent (FileNotFoundError), le retour doit être -1, obtenu {res_absent!r}."
    )
    assert log_absent == ["echec", "termine"], (
        f"Pour un fichier absent, status_log doit valoir ['echec', 'termine'], obtenu {log_absent!r}."
    )

    fichier_ko = tmp_path / "corrompu.txt"
    fichier_ko.write_text("1000\ncinq_cents\n", encoding="utf-8")
    log_ko: list[str] = []
    res_ko = process_daily_file(fichier_ko, log_ko)
    assert res_ko == -1, (
        f"Pour une ligne non numérique (ValueError), le retour doit être -1, obtenu {res_ko!r}."
    )
    assert log_ko == ["echec", "termine"], (
        f"Pour une ligne invalide, status_log doit valoir ['echec', 'termine'], obtenu {log_ko!r}."
    )
