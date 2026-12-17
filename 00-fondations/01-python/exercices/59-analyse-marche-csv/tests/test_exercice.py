"""Tests de l'exercice « Analyse des prix de marché en CSV »."""

import csv
from pathlib import Path

from exercice import (
    average_price_by_product,
    export_expensive_products,
    load_market_prices,
)


def _write_csv(tmp_path: Path, name: str, content: str) -> Path:
    path = tmp_path / name
    path.write_text(content, encoding="utf-8")
    return path


def test_load_market_prices_types_et_accents(tmp_path: Path):
    csv_file = _write_csv(
        tmp_path,
        "marche_abidjan.csv",
        "product;market;price;quantity_kg\n"
        " Banane plantain ; Adjamé ; 450 ; 12.5\n"
        "Igname Kponan;Yopougon;800;5.0\n",
    )

    rows = load_market_prices(csv_file)
    assert rows == [
        {"product": "Banane plantain", "market": "Adjamé", "price": 450, "quantity_kg": 12.5},
        {"product": "Igname Kponan", "market": "Yopougon", "price": 800, "quantity_kg": 5.0},
    ], (
        f"Les lignes chargées doivent avoir les bons types (int, float) et espaces nettoyés ; "
        f"obtenu {rows!r}."
    )
    assert isinstance(rows[0]["price"], int), "price doit être un int."
    assert isinstance(rows[0]["quantity_kg"], float), "quantity_kg doit être un float."

    vide = _write_csv(tmp_path, "vide.csv", "product;market;price;quantity_kg\n")
    assert load_market_prices(vide) == [], (
        "Un CSV avec uniquement l'en-tête doit renvoyer une liste vide []."
    )


def test_export_expensive_products_borne_incluse_et_en_tete(tmp_path: Path):
    src = _write_csv(
        tmp_path,
        "releve.csv",
        "product;market;price;quantity_kg\n"
        "Manioc;Cocody;350;8.0\n"
        "Riz local;Treichville;600;25.0\n"
        "Attiéké;Abobo;500;4.5\n",
    )
    out = tmp_path / "exports" / "2026" / "chers.csv"

    nb = export_expensive_products(src, out, min_price=500)
    assert nb == 2, (
        f"Avec min_price=500 (borne incluse), 2 produits doivent être exportés, obtenu {nb!r}."
    )
    assert out.exists(), "Le fichier CSV de sortie et ses dossiers parents doivent être créés."

    with open(out, "r", encoding="utf-8", newline="") as file:
        reader = list(csv.DictReader(file, delimiter=";"))
    assert [r["product"] for r in reader] == ["Riz local", "Attiéké"], (
        f"Le fichier exporté doit contenir Riz local (600) et Attiéké (500) avec en-tête ; "
        f"obtenu {reader!r}."
    )

    # Deuxième export dans le même dossier déjà existant (exist_ok=True).
    out_2 = tmp_path / "exports" / "2026" / "tres_chers.csv"
    nb_2 = export_expensive_products(src, out_2, min_price=600)
    assert nb_2 == 1, (
        f"Un deuxième export dans un dossier existant doit réussir et renvoyer 1, obtenu {nb_2!r}."
    )


def test_average_price_by_product_calcul_et_arrondi(tmp_path: Path):
    src = _write_csv(
        tmp_path,
        "moyennes.csv",
        "product;market;price;quantity_kg\n"
        "Igname;Adjamé;700;3.0\n"
        "Igname;Abobo;800;2.0\n"
        "Igname;Cocody;850;1.5\n"
        "Gombo;Yopougon;400;1.0\n",
    )

    moyennes = average_price_by_product(src)
    assert moyennes == {"Igname": 783.33, "Gombo": 400.0}, (
        f"Moyennes attendues {{'Igname': 783.33, 'Gombo': 400.0}}, obtenu {moyennes!r}."
    )

    vide = _write_csv(tmp_path, "aucun.csv", "product;market;price;quantity_kg\n")
    assert average_price_by_product(vide) == {}, (
        "Un CSV sans donnée doit renvoyer {}."
    )
