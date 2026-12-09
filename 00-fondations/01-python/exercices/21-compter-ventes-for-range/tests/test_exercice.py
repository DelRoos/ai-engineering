"""Tests de l'exercice « Compter les ventes avec for et range »."""

from exercice import count_digits_in_receipt, sum_even_tickets


def test_sum_even_tickets_pair():
    result = sum_even_tickets(8)
    assert result == 20, (
        f"Pour max_ticket=8 (2+4+6+8), attendu 20, obtenu {result!r}. "
        "Pense à inclure max_ticket avec range(2, max_ticket + 1, 2)."
    )


def test_sum_even_tickets_impair():
    result = sum_even_tickets(7)
    assert result == 12, (
        f"Pour max_ticket=7 (2+4+6), attendu 12, obtenu {result!r}."
    )


def test_sum_even_tickets_limites():
    assert sum_even_tickets(2) == 2, "Pour max_ticket=2, attendu 2."
    assert sum_even_tickets(1) == 0, "Pour max_ticket=1, attendu 0."
    assert sum_even_tickets(0) == 0, "Pour max_ticket=0, attendu 0."
    assert sum_even_tickets(-4) == 0, "Pour max_ticket=-4, attendu 0."


def test_count_digits_in_receipt_nominal():
    result = count_digits_in_receipt("Ticket #42 : 5 beignets = 500 FCFA")
    assert result == 6, (
        f"Dans 'Ticket #42 : 5 beignets = 500 FCFA', il y a 6 chiffres, obtenu {result!r}."
    )


def test_count_digits_in_receipt_cas_limites():
    assert count_digits_in_receipt("") == 0, "Une chaîne vide contient 0 chiffre."
    assert count_digits_in_receipt("Sandaga Dakar") == 0, "Sans chiffres, attendu 0."
    assert count_digits_in_receipt("019") == 3, "Pour '019', attendu 3 chiffres."
