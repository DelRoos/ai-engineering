"""Tests des refus de la caisse d'entraide."""

# Écris tes imports ici.


def test_amount_must_be_positive():
    """Un montant nul ou négatif est refusé, pour cette raison."""
    raise NotImplementedError("À toi de jouer : vérifie le type et la raison du refus")


def test_amount_must_be_multiple_of_500():
    """Un montant qui n'est pas un multiple de 500 est refusé, pour cette raison."""
    raise NotImplementedError("À toi de jouer : vérifie le type et la raison du refus")


def test_not_enough_money():
    """Un retrait plus grand que le solde lève l'exception personnalisée."""
    raise NotImplementedError("À toi de jouer : vérifie le type de l'erreur")


def test_refused_withdrawal_changes_nothing():
    """Après un refus faute d'argent, le solde et la liste n'ont pas changé."""
    raise NotImplementedError("À toi de jouer : vérifie la caisse après le refus")
