"""Tests de l'exercice « Portefeuille mobile, variables de classe et convention _ »."""

import pytest
from exercice import MobileWallet


def test_creation_et_validation():
    w = MobileWallet("  Awa Traoré  ", initial_balance=12_000)
    assert w.owner == "Awa Traoré", (
        f"Le nom du titulaire doit être nettoyé avec strip(), obtenu {w.owner!r}."
    )
    assert w.balance() == 12_000, (
        f"Le solde initial attendu est 12000, obtenu {w.balance()!r}."
    )
    assert w.history() == [], (
        f"L'historique initial doit être vide, obtenu {w.history()!r}."
    )
    assert w._balance == 12_000, (
        "L'attribut interne doit s'appeler _balance."
    )

    w_defaut = MobileWallet("Koffi")
    assert w_defaut.balance() == 0, (
        f"Sans solde initial, le défaut doit être 0, obtenu {w_defaut.balance()!r}."
    )

    with pytest.raises(ValueError):
        MobileWallet("   ", 1000)
    with pytest.raises(ValueError):
        MobileWallet("Awa", -1)


def test_depot_retrait_et_copie_historique():
    w = MobileWallet("Moussa", 20_000)
    solde_1 = w.deposit(5_000)
    assert solde_1 == 25_000 and w.balance() == 25_000, (
        f"Après dépôt de 5000 sur 20000, attendu 25000, obtenu {solde_1!r}."
    )

    # Retrait de 10 000 avec fee_rate=0.02 -> frais 200, total 10 200 -> solde 14 800
    solde_2 = w.withdraw(10_000)
    assert solde_2 == 14_800 and w.balance() == 14_800, (
        f"Après retrait de 10000 (frais 2%), solde attendu 14800, obtenu {solde_2!r}."
    )

    hist = w.history()
    assert hist == [5_000, -10_200], (
        f"Historique attendu [5000, -10200], obtenu {hist!r}."
    )
    # Modifier la liste renvoyée par history() ne doit pas altérer l'attribut interne
    hist.append(999_999)
    assert w.history() == [5_000, -10_200], (
        "history() doit renvoyer une copie de _history, pas la liste interne."
    )

    with pytest.raises(ValueError):
        w.deposit(0)
    with pytest.raises(ValueError):
        w.deposit(-500)
    with pytest.raises(ValueError):
        w.withdraw(0)
    with pytest.raises(ValueError):
        w.withdraw(-200)
    with pytest.raises(ValueError):
        # 14 600 + int(14 600 * 0.02) = 14 892 > 14 800
        w.withdraw(14_600)

    assert w.balance() == 14_800, (
        "Un retrait refusé ne doit pas modifier le solde."
    )

    # Cas limites : dépôt de 1, retrait de 1, retrait du solde exact
    w_lim = MobileWallet("Binta", 10_000)
    assert w_lim.deposit(1) == 10_001, "Un dépôt de 1 FCFA doit être accepté."
    assert w_lim.withdraw(1) == 10_000, "Un retrait de 1 FCFA (frais 0) doit être accepté."
    w_exact = MobileWallet("Salif", 10_200)
    assert w_exact.withdraw(10_000) == 0, (
        "Retirer exactement le solde disponible (10000 + 200 de frais = 10200) doit réussir."
    )


def test_variable_classe_et_masquage_instance():
    rate_initial = MobileWallet.fee_rate
    try:
        w1 = MobileWallet("Sénamé", 10_000)
        w2 = MobileWallet("Aïssatou", 10_000)

        # Deux instances ont des historiques indépendants
        w1.deposit(1_000)
        assert w2.history() == [], (
            f"Les historiques doivent être propres à chaque instance, obtenu {w2.history()!r}."
        )

        # Changement global sur la classe : les deux instances sans taux local suivent
        MobileWallet.fee_rate = 0.05
        assert w1.fee_rate == 0.05 and w2.fee_rate == 0.05, (
            "Modifier MobileWallet.fee_rate doit s'appliquer aux instances sans taux local."
        )

        # Masquage local sur w2 uniquement
        w2.fee_rate = 0.01
        MobileWallet.fee_rate = 0.04
        assert w1.fee_rate == 0.04, (
            f"w1 doit suivre la variable de classe (0.04), obtenu {w1.fee_rate!r}."
        )
        assert w2.fee_rate == 0.01, (
            f"w2 doit garder son taux local (0.01), obtenu {w2.fee_rate!r}."
        )

        # withdraw utilise self.fee_rate (donc 1% pour w2 et 4% pour w1)
        w2.withdraw(5_000)
        assert w2.balance() == 4_950, (
            f"Avec taux local 0.01, retirer 5000 de 10000 doit laisser 4950, obtenu {w2.balance()!r}."
        )
        w1.withdraw(5_000)
        assert w1.balance() == 5_800, (
            f"Avec taux classe 0.04, retirer 5000 de 11000 doit laisser 5800, obtenu {w1.balance()!r}."
        )
    finally:
        MobileWallet.fee_rate = rate_initial
