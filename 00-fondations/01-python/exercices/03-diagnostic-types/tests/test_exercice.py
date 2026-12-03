"""Tests de l'exercice « Vérifier le type d'une donnée »."""

from exercice import get_type_name, is_valid_price


def test_nom_type_entier():
    result = get_type_name(750)
    assert result == "int", (
        f"Pour 750, le nom du type attendu est 'int', tu as renvoyé {result!r}. "
        "Utilise type(value).__name__."
    )


def test_nom_type_flottant():
    result = get_type_name(12.5)
    assert result == "float", (
        f"Pour 12.5, le nom du type attendu est 'float', tu as renvoyé {result!r}."
    )


def test_nom_type_chaine():
    result = get_type_name("Dakar")
    assert result == "str", (
        f"Pour 'Dakar', le nom du type attendu est 'str', tu as renvoyé {result!r}."
    )


def test_nom_type_booleen():
    result = get_type_name(False)
    assert result == "bool", (
        f"Pour False, le nom du type attendu est 'bool', tu as renvoyé {result!r}."
    )


def test_prix_valide_entier():
    assert is_valid_price(450) is True, (
        "450 est un entier (int) : is_valid_price(450) doit renvoyer True."
    )


def test_prix_valide_flottant():
    assert is_valid_price(99.5) is True, (
        "99.5 est un flottant (float) : is_valid_price(99.5) doit renvoyer True."
    )


def test_prix_valide_zero():
    assert is_valid_price(0) is True, (
        "0 est un entier (int) : is_valid_price(0) doit renvoyer True."
    )


def test_prix_invalide_chaine():
    assert is_valid_price("450") is False, (
        "'450' est du texte (str), pas un nombre : is_valid_price('450') doit renvoyer False."
    )


def test_prix_invalide_booleen():
    assert is_valid_price(True) is False, (
        "True est un booléen : en Python isinstance(True, int) vaut True, "
        "mais un booléen n'est pas un prix valide. Pense à exclure bool."
    )
    assert is_valid_price(False) is False, (
        "False est un booléen : is_valid_price(False) doit renvoyer False."
    )


def test_prix_invalide_none():
    assert is_valid_price(None) is False, (
        "None n'est pas un nombre : is_valid_price(None) doit renvoyer False."
    )
