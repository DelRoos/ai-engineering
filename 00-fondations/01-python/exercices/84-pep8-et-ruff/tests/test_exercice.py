"""Tests de l'exercice « Style PEP 8 et formatage façon ruff »."""

import pytest
from exercice import (
    check_line_lengths,
    check_pep8_names,
    clean_whitespace,
    find_trailing_whitespace,
)


def test_check_line_lengths():
    with pytest.raises(ValueError):
        check_line_lengths("a = 1", max_length=0)
    with pytest.raises(ValueError):
        check_line_lengths("a = 1", max_length=-5)

    code = "x = 1\n" + ("a" * 88) + "\n" + ("b" * 89) + "\ny = 2\n"
    assert check_line_lengths(code) == [3], (
        "Seule la ligne 3 (89 caractères) dépasse la limite par défaut de 88."
    )
    assert check_line_lengths("court\nplus long", max_length=5) == [2], (
        "Avec max_length=5, 'court' (5) passe et 'plus long' (9) est signalé."
    )
    assert check_line_lengths("a\nab", max_length=1) == [2], (
        "max_length=1 doit être accepté et signaler uniquement la ligne de longueur 2."
    )
    assert check_line_lengths("") == [], (
        "Un texte vide ne doit signaler aucune ligne."
    )


def test_find_trailing_whitespace():
    code = "nom = 'Nadia' \nprenom = 'Douala'\t\nville = 'Yaounde'\n"
    assert find_trailing_whitespace(code) == [1, 2], (
        "Les lignes 1 (espace) et 2 (tabulation) doivent être détectées."
    )
    assert find_trailing_whitespace("propre\nsans_espace\n") == [], (
        "Un code sans espaces en fin de ligne doit renvoyer une liste vide."
    )


def test_clean_whitespace():
    assert clean_whitespace("") == "", (
        "Une chaîne vide doit rester vide."
    )
    brut = "def calc():  \n\treturn 42\t\n\t\tx = 1   "
    attendu = "def calc():\n    return 42\n        x = 1\n"
    assert clean_whitespace(brut) == attendu, (
        f"Formatage attendu {attendu!r}, obtenu {clean_whitespace(brut)!r}."
    )
    assert clean_whitespace("a = 1\n") == "a = 1\n", (
        "Un texte déjà propre ne doit pas gagner un double saut de ligne."
    )


def test_check_pep8_names():
    noms = [
        "total_fcfa",
        "_cache",
        "ClientBoutique",
        "V2",
        "monClient",
        "Client_Boutique",
        "2eme_vente",
        "",
    ]
    result = check_pep8_names(noms)
    assert result == {
        "snake_case": ["total_fcfa", "_cache"],
        "pascal_case": ["ClientBoutique", "V2"],
        "invalid": ["monClient", "Client_Boutique", "2eme_vente", ""],
    }, f"Classification PEP 8 inattendue : {result!r}."
