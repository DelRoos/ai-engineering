"""Tests de l'exercice « Conditions et boucles en shell »."""

import pytest
from exercice import (
    audit_conditions_and_loops,
    build_check_pages_script,
    evaluate_shell_condition,
)


def test_evaluate_shell_condition():
    env = {
        "files": {
            "pages": {"type": "dir", "size": 0},
            "pages/huile.md": {"type": "file", "size": 240},
            "pages/savon.md": {"type": "file", "size": 0},
        },
        "vars": {
            "stock": 18,
            "statut": "pret",
            "vide": "",
            "fichier": "pages/huile.md",
        },
    }

    assert evaluate_shell_condition('[[ -d "pages" ]]', env) is True, (
        "-d doit renvoyer True pour un dossier existant."
    )
    assert evaluate_shell_condition('[[ -e "pages/savon.md" ]]', env) is True, (
        "-e doit renvoyer True pour un fichier existant même vide."
    )
    assert evaluate_shell_condition('[[ -e "pages/inconnu.md" ]]', env) is False, (
        "-e doit renvoyer False pour un chemin inexistant."
    )
    assert evaluate_shell_condition('[[ -d "pages/huile.md" ]]', env) is False, (
        "-d doit renvoyer False pour un fichier régulier."
    )
    assert evaluate_shell_condition('[[ -f "pages" ]]', env) is False, (
        "-f doit renvoyer False pour un dossier."
    )
    assert evaluate_shell_condition('[[ ! -f "pages/absent.md" ]]', env) is True, (
        "! -f doit renvoyer True pour un fichier absent."
    )
    assert evaluate_shell_condition('[[ -f "$fichier" && -s "$fichier" ]]', env) is True, (
        "pages/huile.md est un fichier non vide."
    )
    assert evaluate_shell_condition('[[ -f "pages/savon.md" && -s "pages/savon.md" ]]', env) is False, (
        "pages/savon.md est vide donc -f && -s doit renvoyer False."
    )
    assert evaluate_shell_condition('[[ -s "pages/savon.md" ]]', env) is False, (
        "Un fichier de taille 0 doit échouer au test -s."
    )
    assert evaluate_shell_condition('[[ "$stock" -lt 20 ]]', env) is True, (
        "18 est strictement inférieur à 20 (-lt)."
    )
    assert evaluate_shell_condition('[[ "$stock" -lt 18 ]]', env) is False, (
        "18 n'est pas strictement inférieur à 18 (-lt)."
    )
    assert evaluate_shell_condition('[[ "$stock" -eq 18 && "$stock" -le 18 ]]', env) is True, (
        "-eq et -le doivent être vrais pour 18 == 18."
    )
    assert evaluate_shell_condition('[[ "$stock" -ne 20 && "$stock" -gt 10 ]]', env) is True, (
        "-ne et -gt doivent être vrais pour 18 != 20 et 18 > 10."
    )
    assert evaluate_shell_condition('[[ "$stock" -ge 20 || "$statut" = "pret" ]]', env) is True, (
        "L'opérateur || doit réussir si la seconde branche est vraie."
    )
    assert evaluate_shell_condition('[[ "$fichier" = *.md ]]', env) is True, (
        "Un motif sans guillemets à droite de = dans [[ ... ]] doit être testé comme glob."
    )
    assert evaluate_shell_condition('[[ "$fichier" != *.txt ]]', env) is True, (
        "!= avec motif glob dans [[ ... ]] doit renvoyer True si ça ne correspond pas."
    )
    assert evaluate_shell_condition('[[ "$fichier" = "*.md" ]]', env) is False, (
        "Un motif entre guillemets doit être comparé littéralement."
    )
    assert evaluate_shell_condition('[ -z "$vide" ]', env) is True, (
        "-z doit renvoyer True sur une variable vide."
    )
    assert evaluate_shell_condition('[ -n "$statut" ]', env) is True, (
        "-n doit renvoyer True sur une variable non vide."
    )
    assert evaluate_shell_condition('[ "${statut}" = "pret" ]', env) is True, (
        "Les accolades ${statut} doivent être développées correctement."
    )

    for bad_expr in (
        "",
        "test -f pages/huile.md",
        "[ -f pages/huile.md]",
        "[-f pages/huile.md ]",
        "[[ -f pages/huile.md]]",
        "[[ -f pages/huile.md ]",
        '[ -f "pages/huile.md" && -s "pages/huile.md" ]',
        '[[ "$statut" -gt 5 ]]',
        '[[ -x "pages/huile.md" ]]',
        '[[ "$statut" =~ pret ]]',
    ):
        with pytest.raises(ValueError):
            evaluate_shell_condition(bad_expr, env)

    with pytest.raises(TypeError):
        evaluate_shell_condition('[[ -n "$statut" ]]', {"files": "bad", "vars": {}})


def test_audit_conditions_and_loops():
    script_bug = (
        "#!/usr/bin/env bash\n"
        "if [ -f pages/karite.md]; then\n"
        '  if [[ "10" > "2" ]]; then\n'
        '    echo "ok"\n'
        "  fi\n"
    )
    diags = audit_conditions_and_loops(script_bug)
    codes = {(d["line"], d["code"]) for d in diags}
    assert (2, "missing_bracket_space") in codes, (
        "L'absence d'espace avant ']' en ligne 2 doit être signalée."
    )
    assert (3, "string_op_for_number") in codes, (
        "L'opérateur '>' dans [[ ... ]] doit être signalé comme comparaison texte."
    )
    assert (0, "unclosed_if") in codes, (
        "Un bloc if sans fi correspondant doit être signalé."
    )

    script_boucle = "for f in *.md; do\n  echo \"$f\"\n"
    diags_boucle = audit_conditions_and_loops(script_boucle)
    assert (0, "unclosed_loop") in {(d["line"], d["code"]) for d in diags_boucle}, (
        "Une boucle for sans done doit signaler unclosed_loop."
    )

    with pytest.raises(ValueError):
        audit_conditions_and_loops("  \n ")


def test_build_check_pages_script():
    script = build_check_pages_script("coop_kara/pages", 30)
    assert audit_conditions_and_loops(script) == [], (
        f"Le script généré ne doit avoir aucune erreur de condition ou boucle : {audit_conditions_and_loops(script)}"
    )
    assert "coop_kara/pages" in script, "Le dossier pages_dir doit figurer dans le script."
    assert "-lt 30" in script, "Le seuil minimal de stock (30) doit être comparé avec -lt."
    assert "for fichier in" in script and "done" in script, (
        "Le script doit contenir une boucle for ... done."
    )
    assert "[[ -f" in script and "-s" in script, (
        "Le script doit tester -f et -s sur chaque fichier."
    )

    for bad_dir, bad_stock in [("", 10), ("pages", -1), ("pages", True)]:
        with pytest.raises(ValueError):
            build_check_pages_script(bad_dir, bad_stock)
