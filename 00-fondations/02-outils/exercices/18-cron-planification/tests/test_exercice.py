"""Tests de l'exercice « Planifier des tâches avec cron »."""

import pytest
from exercice import (
    audit_crontab_line,
    build_crontab_entry,
    parse_cron_schedule,
)


def test_parse_cron_schedule():
    parsed = parse_cron_schedule("*/15 8-18 1,15 * 1-5")
    assert parsed["minute"] == [0, 15, 30, 45], (
        f"*/15 doit produire [0, 15, 30, 45], obtenu {parsed['minute']}"
    )
    assert parsed["hour"] == list(range(8, 19)), (
        f"8-18 doit inclure 8 à 18, obtenu {parsed['hour']}"
    )
    assert parsed["day_of_month"] == [1, 15], (
        f"1,15 doit produire [1, 15], obtenu {parsed['day_of_month']}"
    )
    assert parsed["month"] == list(range(1, 13)), (
        f"* pour month doit produire 1..12, obtenu {parsed['month']}"
    )
    assert parsed["day_of_week"] == [1, 2, 3, 4, 5], (
        f"1-5 doit produire [1, 2, 3, 4, 5], obtenu {parsed['day_of_week']}"
    )

    dimanche = parse_cron_schedule("0 8-8/1 * * 7")
    assert dimanche["day_of_week"] == [7], "Le chiffre 7 (dimanche) doit être accepté."
    assert dimanche["hour"] == [8], "Une plage 8-8/1 doit renvoyer [8]."

    for bad_expr in (
        "",
        "   ",
        "0 2 * *",
        "60 2 * * *",
        "0 24 * * *",
        "0 2 0 * *",
        "0 2 * 13 *",
        "0 2 * * 8",
        "*/0 * * * *",
        "0 18-8 * * *",
        "0 8/2 * * *",
    ):
        with pytest.raises(ValueError):
            parse_cron_schedule(bad_expr)


def test_audit_crontab_line():
    bonne_ligne = "30 7 * * 1 /home/koffi/scripts/rapport.sh >> /home/koffi/logs/rapport.log 2>&1"
    res_ok = audit_crontab_line(bonne_ligne)
    assert res_ok["valid"] is True, f"Une ligne conforme doit être valide : {res_ok}"
    assert res_ok["issues"] == [], f"Aucun problème attendu : {res_ok['issues']}"

    ligne_redir_simple = "0 3 * * * /bin/true > /tmp/ok.log 2>&1"
    assert audit_crontab_line(ligne_redir_simple)["valid"] is True, (
        "Une redirection > avec 2>&1 après doit être valide."
    )

    ligne_pieges = "0 2 * * * ./backup.sh # sauvegarde"
    res_pieges = audit_crontab_line(ligne_pieges)
    assert res_pieges["valid"] is False, "Une ligne avec pièges ne doit pas être valide."
    assert set(res_pieges["issues"]) == {
        "relative_path",
        "missing_log_redirect",
        "missing_stderr_redirect",
        "inline_comment",
    }, f"Pièges attendus : {res_pieges['issues']}"

    # 2>&1 avant >> ne redirige pas stderr vers le fichier
    ordre_inverse = "0 2 * * * /usr/bin/python3 ./sync.py 2>&1 >> /home/aicha/logs/sync.log"
    res_ordre = audit_crontab_line(ordre_inverse)
    assert "relative_path" in res_ordre["issues"], (
        "Un script argument './sync.py' est un chemin relatif."
    )
    assert "missing_stderr_redirect" in res_ordre["issues"], (
        "2>&1 placé avant >> laisse stderr hors du fichier de log."
    )

    for bad_line in ("", "# commentaire", "0 2 * * *", "75 2 * * * /bin/true"):
        with pytest.raises(ValueError):
            audit_crontab_line(bad_line)


def test_build_crontab_entry():
    entry = build_crontab_entry(
        "*/15",
        "8-18",
        "*",
        "*",
        "1-5",
        "/usr/bin/python3 /home/aicha/coop/sync.py",
        "/home/aicha/logs/sync.log",
    )
    assert entry.endswith("\n"), "La ligne crontab doit se terminer par un retour à la ligne."
    assert entry.strip() == (
        "*/15 8-18 * * 1-5 /usr/bin/python3 /home/aicha/coop/sync.py >> /home/aicha/logs/sync.log 2>&1"
    ), f"Format de ligne crontab inattendu : {entry!r}"
    assert audit_crontab_line(entry)["valid"] is True, (
        "La ligne générée doit passer audit_crontab_line sans erreur."
    )

    for bad_args in (
        ("0", "2", "*", "*", "*", "./backup.sh", "/tmp/b.log"),
        ("0", "2", "*", "*", "*", "/home/koffi/b.sh", "logs/b.log"),
        ("0", "2", "*", "*", "*", "/home/koffi/b.sh # test", "/tmp/b.log"),
        ("99", "2", "*", "*", "*", "/home/koffi/b.sh", "/tmp/b.log"),
    ):
        with pytest.raises(ValueError):
            build_crontab_entry(*bad_args)
