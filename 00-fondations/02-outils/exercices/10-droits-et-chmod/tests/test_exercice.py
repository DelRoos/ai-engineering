"""Tests de l'exercice « Droits sur les fichiers et chmod »."""

import pytest
from exercice import apply_chmod, diagnose_permission_denied, parse_ls_permissions


def test_parse_ls_permissions():
    ligne_fichier = "-rw-r----- 1 koffi karite 420 Dec 23 09:10 tarifs.csv"
    res = parse_ls_permissions(ligne_fichier)
    assert res == {
        "type": "fichier",
        "u": "rw-",
        "g": "r--",
        "o": "---",
        "octal": "640",
    }, f"Analyse inattendue pour {ligne_fichier!r} : {res}"

    ligne_dossier = "drwxr-xr-x 2 aicha karite 4096 Dec 23 09:30 pages"
    res_dir = parse_ls_permissions(ligne_dossier)
    assert res_dir == {
        "type": "dossier",
        "u": "rwx",
        "g": "r-x",
        "o": "r-x",
        "octal": "755",
    }, f"Analyse inattendue pour un dossier : {res_dir}"

    ligne_lien = "lrwxrwxrwx 1 aicha karite 12 Dec 23 09:31 lien"
    assert parse_ls_permissions(ligne_lien)["type"] == "lien", (
        "Le préfixe 'l' doit être identifié comme 'lien'."
    )

    for invalide in ("", "-rw-r--", "xrw-r--r--", "-rw-z--r--"):
        with pytest.raises(ValueError):
            parse_ls_permissions(invalide)


def test_apply_chmod():
    # Mode symbolique combiné
    assert apply_chmod("640", "u+x,go-r") == "700", (
        "u+x,go-r sur 640 doit donner 700."
    )
    assert apply_chmod("644", "a+x") == "755", (
        "a+x sur 644 doit ajouter x à u, g et o (755)."
    )
    assert apply_chmod("754", "g=r,o=") == "740", (
        "g=r,o= sur 754 doit fixer g à r (4) et o à 0."
    )
    # Mode octal complet
    assert apply_chmod("600", "750") == "750", (
        "Un mode octal complet doit remplacer tous les droits."
    )

    for bad_octal, bad_mode in [("64", "u+x"), ("888", "u+x"), ("644", ""), ("644", "z+x"), ("644", "u+")]:
        with pytest.raises(ValueError):
            apply_chmod(bad_octal, bad_mode)


def test_diagnose_permission_denied():
    # Dossier sans bit x -> cd échoue
    diag_cd = diagnose_permission_denied("dossier", "644", "u", "cd")
    assert diag_cd == {
        "allowed": False,
        "missing_bit": "x",
        "suggested_chmod": "u+x",
    }, f"Un dossier en 644 doit bloquer cd faute de bit x : {diag_cd}"

    # Dossier en 711 : x sans r -> cd autorisé, ls refusé pour o
    assert diagnose_permission_denied("dossier", "711", "o", "cd") == {
        "allowed": True,
        "missing_bit": None,
        "suggested_chmod": None,
    }, "Avec x (1), cd dans un dossier doit être autorisé."
    assert diagnose_permission_denied("dossier", "711", "o", "ls") == {
        "allowed": False,
        "missing_bit": "r",
        "suggested_chmod": "o+r",
    }, "Sans r, ls sur un dossier doit être refusé."

    # Fichier : écriture pour le groupe en 640 -> refusée
    assert diagnose_permission_denied("fichier", "640", "g", "write") == {
        "allowed": False,
        "missing_bit": "w",
        "suggested_chmod": "g+w",
    }, "En 640, le groupe ne peut pas écrire."

    # Exécution autorisée pour u en 750
    assert diagnose_permission_denied("fichier", "750", "u", "execute")["allowed"] is True, (
        "En 750, le propriétaire doit pouvoir exécuter le fichier."
    )

    with pytest.raises(ValueError):
        diagnose_permission_denied("fichier", "644", "u", "cd")
    with pytest.raises(ValueError):
        diagnose_permission_denied("lien", "777", "u", "read")
