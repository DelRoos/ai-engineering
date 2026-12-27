"""Tests des refus de la caisse d'entraide."""

import pytest
from savings import NotEnoughMoneyError, withdraw


def test_amount_must_be_positive():
    """Un montant nul ou négatif est refusé, pour cette raison."""
    fund = {"balance": 8_000, "withdrawals": []}
    # Le début du message est commun à deux refus : on cherche la raison.
    with pytest.raises(ValueError, match="plus grand que 0"):
        withdraw(fund, 0)


def test_amount_must_be_multiple_of_500():
    """Un montant qui n'est pas un multiple de 500 est refusé, pour cette raison."""
    fund = {"balance": 8_000, "withdrawals": []}
    with pytest.raises(ValueError, match="multiple de 500"):
        withdraw(fund, 1_250)


def test_not_enough_money():
    """Un retrait plus grand que le solde lève l'exception personnalisée."""
    fund = {"balance": 8_000, "withdrawals": []}
    with pytest.raises(NotEnoughMoneyError):
        withdraw(fund, 8_500)


def test_refused_withdrawal_changes_nothing():
    """Après un refus faute d'argent, le solde et la liste n'ont pas changé."""
    fund = {"balance": 8_000, "withdrawals": [1_500]}
    with pytest.raises(NotEnoughMoneyError):
        withdraw(fund, 8_500)
    # Ces lignes sont après le bloc : dedans, elles ne seraient jamais lues.
    assert fund["balance"] == 8_000
    assert fund["withdrawals"] == [1_500]
