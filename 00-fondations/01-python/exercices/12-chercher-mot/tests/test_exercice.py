"""Tests de l'exercice « Chercher dans un texte et contrôler des étiquettes »."""

import pytest
from exercice import analyze_message, is_valid_reference


def test_is_valid_reference_valides():
    assert is_valid_reference("SND-MANGUE-XOF") is True, (
        "Pour 'SND-MANGUE-XOF', attendu True."
    )
    assert is_valid_reference("SND-1-XOF") is True, (
        "Pour 'SND-1-XOF' (9 caractères), attendu True."
    )


def test_is_valid_reference_invalides():
    invalid_refs = [
        "DKR-MANGUE-XOF",  # mauvais préfixe
        "SND-MANGUE-EUR",  # mauvais suffixe
        "SND-MAN GUE-XOF",  # contient un espace
        "SND--XOF",  # trop court (<= 8 caractères)
        "SND-XOF",  # pas assez de caractères
    ]
    for ref in invalid_refs:
        assert is_valid_reference(ref) is False, (
            f"Pour la référence invalide {ref!r}, attendu False."
        )


def test_analyze_message_present_plusieurs_fois():
    msg = "Livraison bissap demain, stock bissap prêt"
    result = analyze_message(msg, "bissap")
    assert result == "trouvé 2 fois (indice 10)", (
        f"Pour {msg!r} et 'bissap', attendu 'trouvé 2 fois (indice 10)', obtenu {result!r}."
    )


def test_analyze_message_present_au_debut():
    result = analyze_message("farine livrée ce matin", "farine")
    assert result == "trouvé 1 fois (indice 0)", (
        f"Attendu 'trouvé 1 fois (indice 0)', obtenu {result!r}. "
        "Attention : l'indice 0 est bien une position valide !"
    )


def test_analyze_message_absent():
    result = analyze_message("Commande de mangues prête", "beignet")
    assert result == "absent", (
        f"Quand le mot-clé est absent, attendu 'absent', obtenu {result!r}."
    )


def test_analyze_message_mot_cle_vide():
    with pytest.raises(ValueError):
        analyze_message("Bonjour Fatou", "")
