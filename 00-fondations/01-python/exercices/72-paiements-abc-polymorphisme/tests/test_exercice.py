"""Tests de l'exercice « Moyens de paiement, classes abstraites et polymorphisme »."""

import pytest
from exercice import (
    CashPayment,
    MobileMoneyPayment,
    PaymentMethod,
    PrepaidCardPayment,
    collect_payments,
)


def test_classe_abstraite_et_contrat():
    with pytest.raises(TypeError):
        PaymentMethod()  # type: ignore[abstract]

    class IncompletePayment(PaymentMethod):
        def fee(self, amount: int) -> int:
            return 0

    with pytest.raises(TypeError):
        IncompletePayment()  # type: ignore[abstract]

    class MinimalPayment(PaymentMethod):
        def fee(self, amount: int) -> int:
            return 5

        def pay(self, amount: int) -> str:
            return f"ok {amount}"

    minimal = MinimalPayment()
    assert minimal.total_to_charge(1) == 6, (
        f"total_to_charge(1) attendu 6, obtenu {minimal.total_to_charge(1)!r}."
    )
    with pytest.raises(ValueError):
        minimal.total_to_charge(0)
    with pytest.raises(ValueError):
        minimal.total_to_charge(-10)


def test_methodes_paiement_concretes():
    cash = CashPayment()
    assert cash.fee(1) == 0, f"Frais espèces pour 1 FCFA attendus 0, obtenu {cash.fee(1)!r}."
    assert cash.fee(4000) == 0, f"Frais espèces attendus 0, obtenu {cash.fee(4000)!r}."
    assert cash.total_to_charge(4000) == 4000, (
        f"Total espèces attendu 4000, obtenu {cash.total_to_charge(4000)!r}."
    )
    assert cash.pay(4000) == "Paiement espèces : 4000 FCFA", (
        f"Reçu espèces inattendu : {cash.pay(4000)!r}."
    )
    with pytest.raises(ValueError):
        cash.fee(0)
    with pytest.raises(ValueError):
        cash.pay(-500)

    momo = MobileMoneyPayment("Orange Money", "+237690001122")
    assert momo.fee(1) == 0, f"Frais 1.5% sur 1 FCFA attendus 0, obtenu {momo.fee(1)!r}."
    assert momo.fee(10_000) == 150, (
        f"Frais 1.5% sur 10000 attendus 150, obtenu {momo.fee(10_000)!r}."
    )
    assert momo.total_to_charge(10_000) == 10_150, (
        f"Total Mobile Money attendu 10150, obtenu {momo.total_to_charge(10_000)!r}."
    )
    assert momo.pay(10_000) == "Orange Money (+237690001122) : 10150 FCFA", (
        f"Reçu Mobile Money inattendu : {momo.pay(10_000)!r}."
    )
    with pytest.raises(ValueError):
        momo.fee(0)
    with pytest.raises(ValueError):
        momo.total_to_charge(0)

    with pytest.raises(ValueError):
        PrepaidCardPayment("CARD-01", -1)

    empty_card = PrepaidCardPayment("CARD-00", 0)
    assert empty_card.balance == 0, "Un solde initial de 0 doit être accepté."

    card = PrepaidCardPayment("CARD-99", 5200)
    assert card.fee(1) == 200, f"Frais carte pour 1 FCFA attendus 200, obtenu {card.fee(1)!r}."
    assert card.fee(3000) == 200, f"Frais carte attendus 200, obtenu {card.fee(3000)!r}."
    receipt = card.pay(3000)
    assert receipt == "Carte CARD-99 : 3200 FCFA (reste 2000 FCFA)", (
        f"Reçu carte inattendu : {receipt!r}."
    )
    assert card.balance == 2000, f"Solde restant attendu 2000, obtenu {card.balance!r}."
    with pytest.raises(ValueError):
        card.fee(0)

    # Solde exactement égal au total (1800 + 200 = 2000) doit passer
    exact_receipt = card.pay(1800)
    assert exact_receipt == "Carte CARD-99 : 2000 FCFA (reste 0 FCFA)", (
        f"Reçu carte à solde exact inattendu : {exact_receipt!r}."
    )
    assert card.balance == 0, f"Solde restant attendu 0, obtenu {card.balance!r}."

    with pytest.raises(ValueError):
        card.pay(100)


def test_collect_payments_polymorphisme():
    class VoucherPayment(PaymentMethod):
        def fee(self, amount: int) -> int:
            return 50

        def pay(self, amount: int) -> str:
            return f"Bon d'achat : {self.total_to_charge(amount)} FCFA"

    cash = CashPayment()
    momo = MobileMoneyPayment("MTN MoMo", "+237677889900")
    card = PrepaidCardPayment("CARD-77", 10_000)
    voucher = VoucherPayment()

    summary = collect_payments(
        [
            (cash, 2500),
            (momo, 2000),
            (card, 5000),
            (voucher, 1000),
        ]
    )

    assert summary == {
        "receipts": [
            "Paiement espèces : 2500 FCFA",
            "MTN MoMo (+237677889900) : 2030 FCFA",
            "Carte CARD-77 : 5200 FCFA (reste 4800 FCFA)",
            "Bon d'achat : 1050 FCFA",
        ],
        "total_collected": 10_780,
    }, f"Résumé polymorphe inattendu : {summary!r}."

    empty_summary = collect_payments([])
    assert empty_summary == {"receipts": [], "total_collected": 0}, (
        f"Résumé vide inattendu : {empty_summary!r}."
    )

    with pytest.raises(TypeError):
        collect_payments([("pas_un_paiement", 1000)])  # type: ignore[list-item]
