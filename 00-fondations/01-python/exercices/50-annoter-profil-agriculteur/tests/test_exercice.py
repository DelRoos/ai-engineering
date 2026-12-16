"""Tests de l'exercice « Annoter un profil d'agriculteur »."""

import pytest
from exercice import build_farmer_profile, find_farmer_phone, summarize_harvests


def test_build_farmer_profile_nominal_et_erreurs():
    crops_src = ["Coton", "Sésame"]
    profile = build_farmer_profile("  Salif  ", crops_src, phone="+226 70 11 22 33")
    assert profile == {
        "name": "Salif",
        "crops": ["Coton", "Sésame"],
        "phone": "+226 70 11 22 33",
    }, f"Fiche inattendue : {profile!r}."

    # Vérifie que crops est copié et non partagé par référence
    crops_src.append("Maïs")
    assert profile["crops"] == ["Coton", "Sésame"], (
        "La fiche ne doit pas partager la liste d'origine par référence."
    )

    no_phone = build_farmer_profile("Aïcha", ["Maïs"])
    assert no_phone == {"name": "Aïcha", "crops": ["Maïs"], "phone": None}, (
        f"Sans téléphone, phone doit valoir None : {no_phone!r}."
    )

    with pytest.raises(TypeError):
        build_farmer_profile(name="Salif", crops=["Coton"])  # type: ignore[call-arg]
    with pytest.raises(TypeError):
        build_farmer_profile("Salif", ["Coton"], "+226 70 00 00 00")  # type: ignore[misc]

    with pytest.raises(ValueError):
        build_farmer_profile("   ", ["Coton"])
    with pytest.raises(ValueError):
        build_farmer_profile("Salif", [])


def test_summarize_harvests_nominal_et_erreurs():
    summary = summarize_harvests(
        {
            "Coton": [120.456, 79.544],
            "Karité": [0.0, 45.126],
        }
    )
    assert summary == {"Coton": 200.0, "Karité": 45.13}, (
        f"Résumé des récoltes inattendu : {summary!r}."
    )
    assert summarize_harvests({}) == {}, "Un dictionnaire vide doit renvoyer {}."

    with pytest.raises(ValueError):
        summarize_harvests({"Coton": []})
    with pytest.raises(ValueError):
        summarize_harvests({"Coton": [10.0, -0.5]})


def test_find_farmer_phone_nominal_et_absent():
    profiles = [
        {"name": "Salif", "crops": ["Coton"], "phone": "+226 70 11 22 33"},
        {"name": "Aïcha", "crops": ["Maïs"], "phone": None},
    ]
    assert find_farmer_phone(profiles, "  Salif ") == "+226 70 11 22 33", (
        "Doit retrouver le numéro de Salif même avec des espaces autour du nom."
    )
    assert find_farmer_phone(profiles, "Aïcha") is None, (
        "Aïcha n'a pas de numéro : doit renvoyer None."
    )
    assert find_farmer_phone(profiles, "Inconnu") is None, (
        "Un producteur absent doit renvoyer None."
    )
