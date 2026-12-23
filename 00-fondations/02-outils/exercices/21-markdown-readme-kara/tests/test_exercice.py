"""Tests de l'exercice « README Markdown GFM pour Kara »."""

import pytest
from exercice import (
    build_kara_readme,
    build_price_table,
    validate_markdown_readme,
)


def test_validate_markdown_readme_valide():
    bon_readme = (
        "# Coopérative de Kara\n\n"
        "![Logo officiel de Kara](./assets/logo.svg)\n\n"
        "Voir le [guide des lots](docs/guide.md).\n\n"
        "## Tarifs\n\n"
        "| Produit | Prix |\n"
        "| :--- | ---: |\n"
        "| Huile | 4500 |\n\n"
        "```python\n"
        "print('Kara')\n"
        "```\n\n"
        "- [x] Publier les tarifs\n"
        "- [ ] Ajouter les photos\n"
    )
    res = validate_markdown_readme(bon_readme)
    assert res["valid"] is True, f"Un README GFM complet doit être valide : {res}"
    assert res["has_h1"] is True and res["has_h2"] is True, "Les titres H1 et H2 doivent être détectés."
    assert res["has_table"] is True, "Le tableau précédé d'une ligne vide doit être détecté."
    assert res["code_blocks"] == ["python"], f"Bloc python attendu : {res['code_blocks']}"
    assert res["tasks"] == {"done": 1, "todo": 1}, f"Tâches attendues : {res['tasks']}"


def test_validate_markdown_readme_pieges():
    mauvais_readme = (
        "#TitreSansEspace\n"
        "![](C:\\Users\\Awa\\logo.png)\n"
        "Voici les prix :\n"
        "| Produit | Prix |\n"
        "| --- | --- |\n"
        "| Beurre | 2500 |\n"
        "```\n"
        "# Ceci est un commentaire dans un bloc de code, pas un H1\n"
        "```\n"
    )
    res = validate_markdown_readme(mauvais_readme)
    assert res["valid"] is False, "Un README avec plusieurs erreurs GFM doit être refusé."
    for attendu in (
        "missing_h1",
        "missing_h2",
        "missing_table",
        "empty_alt_text",
        "missing_link",
        "unlabeled_code_block",
        "missing_task_list",
        "absolute_local_path",
    ):
        assert attendu in res["issues"], f"Problème {attendu!r} manquant dans {res['issues']}"

    with pytest.raises(ValueError):
        validate_markdown_readme("   \n")


def test_build_price_table():
    table = build_price_table(
        [
            {"name": "Beurre | Lot A", "unit": "5 kg", "price_fcfa": 12500},
            {"name": "Savon noir", "unit": "x10", "price_fcfa": 6000},
        ]
    )
    lignes = table.splitlines()
    assert len(lignes) == 4, f"4 lignes attendues (en-tête, séparateur, 2 produits) : {lignes}"
    assert "---:" in lignes[1], f"La colonne prix doit être alignée à droite (---:) : {lignes[1]}"
    assert r"Beurre \| Lot A" in lignes[2], (
        f"La barre verticale '|' dans le nom doit être échappée : {lignes[2]}"
    )

    for mauvais in ([], [{"name": "", "unit": "1 kg", "price_fcfa": 100}], [{"name": "A", "unit": "1 kg", "price_fcfa": -5}]):
        with pytest.raises(ValueError):
            build_price_table(mauvais)


def test_build_kara_readme():
    readme = build_kara_readme(
        project_title="Site Karité Kara",
        logo_path="./assets/logo-kara.svg",
        logo_alt="Logo de la coopérative de Kara",
        guide_path="docs/guide-import.md",
        products=[{"name": "Huile pure", "unit": "1 L", "price_fcfa": 4500}],
        run_command="python3 scripts/build_site.py",
        tasks=[("Créer le dépôt", True), ("Publier le site", False)],
    )
    audit = validate_markdown_readme(readme)
    assert audit["valid"] is True, f"Le README généré doit être 100 % valide : {audit}"
    assert audit["code_blocks"] == ["bash"], "Le bloc de commande doit être étiqueté bash."
    assert audit["tasks"] == {"done": 1, "todo": 1}, f"Tâches inattendues : {audit['tasks']}"

    with pytest.raises(ValueError):
        build_kara_readme(
            "Titre",
            "C:\\Users\\koffi\\logo.png",
            "Logo",
            "docs/guide.md",
            [{"name": "Huile", "unit": "1 L", "price_fcfa": 4500}],
            "python3 app.py",
            [("Tâche", False)],
        )
