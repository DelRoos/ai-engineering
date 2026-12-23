"""Tests de l'exercice « Git dans VS Code »."""

import pytest
from exercice import (
    parse_source_control_status,
    prepare_commit_plan,
    validate_commit_message,
)


def test_parse_source_control_status():
    sortie = (
        " M docs/guide.md\n"
        "MM README.md\n"
        "?? tarifs_decembre.md\n"
        " D ancien_logo.png\n"
        "A  scripts/export.py\n"
    )
    res = parse_source_control_status(sortie)
    assert res["changes"] == [
        {"path": "docs/guide.md", "badge": "M"},
        {"path": "README.md", "badge": "M"},
        {"path": "tarifs_decembre.md", "badge": "U"},
        {"path": "ancien_logo.png", "badge": "D"},
    ], f"Section Changes inattendue : {res['changes']}"
    assert res["staged_changes"] == [
        {"path": "README.md", "badge": "M"},
        {"path": "scripts/export.py", "badge": "A"},
    ], f"Section Staged Changes inattendue : {res['staged_changes']}"
    assert res["both_sections"] == ["README.md"], (
        f"README.md modifié après staging doit figurer dans both_sections : {res}"
    )
    assert res["badge_count"] == 5, (
        f"Le badge doit compter 5 fichiers distincts, obtenu : {res['badge_count']}"
    )

    vide = parse_source_control_status("")
    assert vide == {
        "changes": [],
        "staged_changes": [],
        "both_sections": [],
        "badge_count": 0,
    }, f"Un dépôt propre doit renvoyer des listes vides : {vide}"

    # Ligne minimale de 4 caractères (" M a")
    court = parse_source_control_status(" M a\n")
    assert court["changes"] == [{"path": "a", "badge": "M"}], f"Ligne courte mal lue : {court}"

    for invalide in ("X", " M  "):
        with pytest.raises(ValueError):
            parse_source_control_status(invalide)


def test_validate_commit_message():
    ok = validate_commit_message("Fix karite price rounding in prix.py\n\nDetail du calcul")
    assert ok == {
        "subject": "Fix karite price rounding in prix.py",
        "length": 36,
        "issues": [],
        "valid": True,
    }, f"Un message clair et concis doit être valide : {ok}"

    vague = validate_commit_message("modifs")
    assert vague["valid"] is False, "Un message vague doit être refusé."
    assert "vague_message" in vague["issues"], f"vague_message attendu : {vague}"
    assert "too_short" in vague["issues"], f"too_short attendu : {vague}"

    trop_long = validate_commit_message("A" * 73 + ".")
    assert trop_long["valid"] is False, "Un sujet > 72 caractères avec point final doit échouer."
    assert "too_long" in trop_long["issues"], f"too_long attendu : {trop_long}"
    assert "trailing_period" in trop_long["issues"], f"trailing_period attendu : {trop_long}"

    # Bornes exactes : 10 et 72 caractères valides, 9 caractères trop court
    assert validate_commit_message("A" * 10)["valid"] is True, "10 caractères doivent être valides."
    assert validate_commit_message("A" * 72)["valid"] is True, "72 caractères doivent être valides."
    assert "too_short" in validate_commit_message("A" * 9)["issues"], "9 caractères doivent être too_short."

    with pytest.raises(ValueError):
        validate_commit_message("   \n  ")


def test_prepare_commit_plan():
    status = parse_source_control_status(
        " M calcul_lots.py\n"
        "?? contacts_kara.md\n"
        " M brouillon.md\n"
    )
    plan = prepare_commit_plan(
        status,
        files_to_stage=["contacts_kara.md"],
        commit_message="Add Kara cooperative contacts page",
        discard_files=["brouillon.md"],
    )
    assert plan == {
        "staged_files": ["contacts_kara.md"],
        "remaining_changes": ["calcul_lots.py"],
        "discarded_files": ["brouillon.md"],
        "commit_message": "Add Kara cooperative contacts page",
    }, f"Plan de commit inattendu : {plan}"

    # Erreur si message invalide
    with pytest.raises(ValueError):
        prepare_commit_plan(status, ["calcul_lots.py"], "test")

    # Erreur si fichier dans stage et discard à la fois
    with pytest.raises(ValueError):
        prepare_commit_plan(
            status,
            ["calcul_lots.py"],
            "Update lot calculation script",
            discard_files=["calcul_lots.py"],
        )

    # Erreur si rien n'est stagé
    with pytest.raises(ValueError):
        prepare_commit_plan(status, [], "Update lot calculation script")

    # Erreur si status_data invalide, fichier introuvable, ou discard absent de Changes
    with pytest.raises(ValueError):
        prepare_commit_plan({"changes": "invalide"}, ["calcul_lots.py"], "Update lot calculation script")
    with pytest.raises(ValueError):
        prepare_commit_plan(status, ["inconnu.py"], "Update lot calculation script")
    with pytest.raises(ValueError):
        prepare_commit_plan(
            status,
            ["calcul_lots.py"],
            "Update lot calculation script",
            discard_files=["absent.md"],
        )
