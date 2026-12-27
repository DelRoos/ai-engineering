"""Un test par plainte : il échoue sur le code de départ, et réussit après la correction."""

from shop import build_ticket, compute_credit, find_winner


def test_complaint_1_credit():
    """Hanta paie 10 000 ariary et reçoit son bonus."""
    assert compute_credit(10_000) == 11_000


def test_complaint_2_ticket():
    """Le ticket de Voahirana ne contient pas l'option du client précédent."""
    build_ticket("Famille", ["radio"])
    assert build_ticket("Famille", []) == ["appels", "SMS"]


def test_complaint_3_winner():
    """Naivo gagne : sa recharge est plus grosse que celle de Mamy."""
    assert find_winner(["Mamy;9000", "Naivo;15000"]) == "Naivo"
