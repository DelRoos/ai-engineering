"""Tests de l'exercice « Filtrer et chercher dans une boucle »."""

from exercice import find_first_invalid_char, sum_valid_amounts


def test_sum_valid_amounts_nominal():
    result = sum_valid_amounts("400, 1, 1250, 350")
    assert result == 2001, (
        f"Pour '400, 1, 1250, 350', attendu 2001, obtenu {result!r}."
    )


def test_sum_valid_amounts_ignore_vides_et_negatifs():
    result = sum_valid_amounts(" , 700, -200, 0,  , 300 ")
    assert result == 1000, (
        f"Les entrées vides, nulles ou négatives doivent être ignorées : attendu 1000, obtenu {result!r}."
    )


def test_sum_valid_amounts_stop():
    result = sum_valid_amounts("600, 400, stop, 5000")
    assert result == 1000, (
        f"La lecture doit s'arrêter à 'stop' : attendu 1000, obtenu {result!r}."
    )


def test_sum_valid_amounts_vide_ou_stop_seul():
    assert sum_valid_amounts("") == 0, "Pour une chaîne vide, attendu 0."
    assert sum_valid_amounts("STOP, 900") == 0, "Si STOP est en premier, attendu 0."


def test_find_first_invalid_char_valide():
    assert find_first_invalid_char("SANDAGA-2026") == "Code valide", (
        "'SANDAGA-2026' ne contient que des caractères autorisés."
    )
    assert find_first_invalid_char("") == "Code valide", (
        "Une chaîne vide ne contient aucun caractère interdit."
    )


def test_find_first_invalid_char_interdit():
    result = find_first_invalid_char("DAKAR 2026!")
    assert result == "Caractère interdit :  ", (
        f"Le premier caractère interdit dans 'DAKAR 2026!' est l'espace, obtenu {result!r}."
    )
    result2 = find_first_invalid_char("VIP@10")
    assert result2 == "Caractère interdit : @", (
        f"Dans 'VIP@10', attendu 'Caractère interdit : @', obtenu {result2!r}."
    )
