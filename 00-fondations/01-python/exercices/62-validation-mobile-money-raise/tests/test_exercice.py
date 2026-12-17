"""Tests de l'exercice « Validation de paiements Mobile Money »."""

import pytest
from exercice import (
    InsufficientBalanceError,
    InvalidAmountError,
    PaymentError,
    debit_account,
    parse_fcfa_amount,
)


def test_parse_fcfa_amount_valides_et_chainage():
    assert issubclass(PaymentError, Exception), (
        "PaymentError doit hériter d'Exception."
    )
    assert issubclass(InvalidAmountError, PaymentError), (
        "InvalidAmountError doit hériter de PaymentError."
    )
    assert issubclass(InsufficientBalanceError, PaymentError), (
        "InsufficientBalanceError doit hériter de PaymentError."
    )

    assert parse_fcfa_amount(" 3500 ") == 3500, (
        "parse_fcfa_amount(' 3500 ') doit renvoyer 3500."
    )
    assert parse_fcfa_amount("1") == 1, (
        "Un montant de 1 FCFA (strictement positif) doit être accepté et renvoyer 1."
    )
    assert parse_fcfa_amount(1250) == 1250, (
        "parse_fcfa_amount(1250) doit renvoyer 1250."
    )

    with pytest.raises(InvalidAmountError) as exc_info:
        parse_fcfa_amount("mille")
    assert isinstance(exc_info.value.__cause__, ValueError), (
        "Sur 'mille', InvalidAmountError doit être chaînée à ValueError via `raise ... from err` "
        "(attribut __cause__)."
    )

    with pytest.raises(InvalidAmountError) as exc_none:
        parse_fcfa_amount(None)
    assert isinstance(exc_none.value.__cause__, TypeError), (
        "Sur None, InvalidAmountError doit être chaînée à TypeError via `raise ... from err`."
    )

    with pytest.raises(InvalidAmountError):
        parse_fcfa_amount("0")

    with pytest.raises(InvalidAmountError):
        parse_fcfa_amount("-500")


def test_debit_account_succes_egalite_et_solde_insuffisant():
    nouveau_solde = debit_account(15000, "4500")
    assert nouveau_solde == 10500, (
        f"15000 - 4500 doit donner 10500, obtenu {nouveau_solde!r}."
    )

    solde_zero = debit_account(2000, "2000")
    assert solde_zero == 0, (
        f"Un débit exactement égal au solde (2000 sur 2000) doit réussir et renvoyer 0, "
        f"obtenu {solde_zero!r}."
    )

    with pytest.raises(InsufficientBalanceError):
        debit_account(0, "100")

    with pytest.raises(InsufficientBalanceError):
        debit_account(1000, "1001")

    with pytest.raises(InvalidAmountError):
        debit_account(-100, "500")

    with pytest.raises(InvalidAmountError):
        debit_account(5000, "invalide")
