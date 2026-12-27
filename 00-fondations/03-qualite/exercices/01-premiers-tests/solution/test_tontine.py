"""Tests de tontine.py : les montants attendus sont calculés à la main."""

from tontine import compute_payout


def test_usual_payout():
    """Cagnotte ordinaire : l'organisatrice garde 2 %."""
    # Préparer : 12 x 5 000 = 60 000 FCFA, dont 2 % font 1 200
    members = 12
    contribution = 5_000

    # Agir
    payout = compute_payout(members, contribution)

    # Vérifier : 60 000 - 1 200
    assert payout == 58_800


def test_small_pot():
    """Petite cagnotte, moins de 20 000 FCFA : l'organisatrice ne garde rien."""
    # 6 x 2 500 = 15 000 FCFA, remis en entier
    assert compute_payout(6, 2_500) == 15_000


def test_fee_cap():
    """Grosse cagnotte : la retenue s'arrête à 5 000 FCFA."""
    # 40 x 10 000 = 400 000 FCFA ; 2 % feraient 8 000, la retenue reste à 5 000
    assert compute_payout(40, 10_000) == 395_000
