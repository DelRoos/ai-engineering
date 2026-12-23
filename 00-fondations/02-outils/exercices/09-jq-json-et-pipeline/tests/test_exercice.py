"""Tests de l'exercice « Lire du JSON avec jq et enchaîner un pipeline »."""

import json
from pathlib import Path

import pytest
from exercice import jq_extract, jq_select, process_cooperative_pipeline


def test_jq_extract_raw_et_null():
    lots = [
        {"lot": "KAR-01", "produit": "beurre de karité", "poids_kg": 25},
        {"lot": "KAR-02", "produit": "huile de karité", "poids_kg": 60},
    ]

    # Sans -r, les chaînes gardent leurs guillemets JSON.
    assert jq_extract(lots, "produit", raw_output=False) == [
        '"beurre de karité"',
        '"huile de karité"',
    ], "Sans raw_output, jq doit garder les guillemets JSON autour des chaînes."

    # Avec -r, les guillemets disparaissent.
    assert jq_extract(lots, "produit", raw_output=True) == [
        "beurre de karité",
        "huile de karité",
    ], "Avec raw_output=True (-r), jq doit retirer les guillemets."

    # Clé absente -> "null", indice hors limites -> "null"
    assert jq_extract(lots, "prix", index=0) == "null", (
        "Une clé absente doit renvoyer 'null' comme jq."
    )
    assert jq_extract(lots, "lot", index=99) == "null", (
        "Un indice hors limites doit renvoyer 'null' comme jq."
    )
    assert jq_extract(lots, "lot", index=-1, raw_output=True) == "KAR-02", (
        "L'indice -1 doit renvoyer le dernier élément."
    )

    with pytest.raises(ValueError):
        jq_extract({"lot": "KAR-01"}, "lot", index=0)


def test_jq_select_et_erreurs():
    lots = [
        {"lot": "K-1", "ville": "Kara", "poids_kg": 15},
        {"lot": "K-2", "ville": "Kara", "poids_kg": 50},
        {"lot": "S-1", "ville": "Sokodé", "poids_kg": 80},
    ]
    assert jq_select(lots, "poids_kg", min_value=50) == [
        {"lot": "K-2", "ville": "Kara", "poids_kg": 50},
        {"lot": "S-1", "ville": "Sokodé", "poids_kg": 80},
    ], "select(.poids_kg >= 50) doit inclure 50 et 80."

    assert jq_select(lots, "ville", equals_value="Kara") == [
        {"lot": "K-1", "ville": "Kara", "poids_kg": 15},
        {"lot": "K-2", "ville": "Kara", "poids_kg": 50},
    ], "select(.ville == 'Kara') doit ne garder que les lots de Kara."

    with pytest.raises(ValueError):
        jq_select(lots, "ville")


def test_process_cooperative_pipeline(tmp_path: Path):
    donnees = [
        {"lot": "KAR-03", "produit": "savon", "poids_kg": 30, "ville": "Kara"},
        {"lot": "KAR-01", "produit": "beurre", "poids_kg": 25, "ville": "Kara"},
        {"lot": "KAR-02", "produit": "beurre", "poids_kg": 10, "ville": "Kara"},
        {"lot": "SOK-01", "produit": "beurre", "poids_kg": 60, "ville": "Sokodé"},
    ]
    fichier = tmp_path / "lots.json"
    fichier.write_text(json.dumps(donnees, ensure_ascii=False), encoding="utf-8")

    bilan = process_cooperative_pipeline(fichier, ville="Kara", min_poids=20)
    assert bilan == {
        "total_lots": 2,
        "poids_total": 55.0,
        "codes": ["KAR-01", "KAR-03"],
        "produits": {"beurre": 1, "savon": 1},
    }, f"Bilan inattendu pour Kara >= 20 kg : {bilan}"

    # Cas sans résultat
    vide = process_cooperative_pipeline(fichier, ville="Lomé", min_poids=1)
    assert vide == {
        "total_lots": 0,
        "poids_total": 0.0,
        "codes": [],
        "produits": {},
    }, "Une ville absente doit renvoyer un bilan vide."
