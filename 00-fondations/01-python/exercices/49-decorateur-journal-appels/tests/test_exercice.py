"""Tests de l'exercice « Compter et valider des appels avec des décorateurs »."""

import pytest
from exercice import apply_transfer_fee, count_calls, ensure_positive_amount


def test_count_calls_nominal_et_wraps():
    @count_calls
    def greet(name: str) -> str:
        """Salue un client."""
        return f"Bonjour {name}"

    assert greet.__name__ == "greet", (
        f"functools.wraps doit conserver __name__ ('greet'), obtenu {greet.__name__!r}."
    )
    assert greet.calls == 0, f"Avant tout appel, .calls doit valoir 0, obtenu {greet.calls!r}."
    assert greet("Saliou") == "Bonjour Saliou", (
        "La fonction décorée doit renvoyer 'Bonjour Saliou'."
    )
    assert greet("Nadia") == "Bonjour Nadia", (
        "La fonction décorée doit renvoyer 'Bonjour Nadia'."
    )
    assert greet.calls == 2, f"Après 2 appels, .calls doit valoir 2, obtenu {greet.calls!r}."


def test_ensure_positive_amount_nominal_et_erreurs():
    @ensure_positive_amount
    def double_amount(amount: float, bonus: float = 0.0) -> float:
        """Double le montant et ajoute un bonus."""
        return amount * 2 + bonus

    assert double_amount.__name__ == "double_amount", (
        f"functools.wraps doit conserver __name__, obtenu {double_amount.__name__!r}."
    )
    assert double_amount(500.0, bonus=50.0) == 1050.0, (
        "Le décorateur doit transmettre *args et **kwargs."
    )
    assert double_amount(0.5) == 1.0, "0.5 est strictement positif et doit être accepté."

    with pytest.raises(ValueError):
        double_amount()
    with pytest.raises(ValueError):
        double_amount(0.0)
    with pytest.raises(ValueError):
        double_amount(-250.0)


def test_apply_transfer_fee_combinaison():
    initial_calls = apply_transfer_fee.calls
    assert apply_transfer_fee(10000.0) == 10200.0, (
        "10000.0 avec 2 % de frais doit donner 10200.0."
    )
    assert apply_transfer_fee(5000.0, rate=0.0) == 5000.0, (
        "Un taux de 0.0 doit être accepté et renvoyer 5000.0."
    )
    assert apply_transfer_fee(100.0, rate=0.01556) == 101.56, (
        "Le montant avec frais doit être arrondi à 2 décimales."
    )
    assert apply_transfer_fee.calls == initial_calls + 3, (
        f"Le compteur .calls doit avoir augmenté de 3, obtenu {apply_transfer_fee.calls - initial_calls}."
    )

    with pytest.raises(ValueError):
        apply_transfer_fee(0.0)
    with pytest.raises(ValueError):
        apply_transfer_fee(1000.0, rate=-0.01)
