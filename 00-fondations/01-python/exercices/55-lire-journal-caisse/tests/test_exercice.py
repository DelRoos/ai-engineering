"""Tests de l'exercice « Lire un journal de caisse en UTF-8 »."""

from pathlib import Path

from exercice import compute_cash_total, count_keyword_entries, read_lines_utf8


def _write_sample(tmp_path: Path, name: str, content: str) -> Path:
    path = tmp_path / name
    path.write_text(content, encoding="utf-8")
    return path


def test_read_lines_utf8_ignore_vides_et_commentaires(tmp_path: Path):
    journal = _write_sample(
        tmp_path,
        "caisse.txt",
        "# Journal de Saint-Louis\n"
        "\n"
        "  Achat café Touba | 1500  \n"
        "   # Ligne commentée avec espaces\n"
        "   \n"
        "Livraison Médina | 3250\n",
    )

    lignes = read_lines_utf8(journal)
    assert lignes == [
        "Achat café Touba | 1500",
        "Livraison Médina | 3250",
    ], (
        f"Les lignes vides et commentaires '#' doivent être ignorés et les accents conservés ; "
        f"obtenu {lignes!r}."
    )

    vide = _write_sample(tmp_path, "vide.txt", "\n# Rien ici\n  \n")
    assert read_lines_utf8(vide) == [], (
        "Un fichier ne contenant que des lignes vides et des commentaires doit renvoyer []."
    )


def test_compute_cash_total_additionne_montants(tmp_path: Path):
    journal = _write_sample(
        tmp_path,
        "ventes.txt",
        "# Ventes du mardi à Dakar\n"
        "Épicerie Plateau | 4500\n"
        "\n"
        "Thé vert | 750\n"
        "Transport colis | 2250\n",
    )

    total = compute_cash_total(journal)
    assert total == 7500, (
        f"La somme attendue est 7500 FCFA (4500 + 750 + 2250), obtenu {total!r}. "
        "Vérifie le découpage avec split('|')."
    )

    vide = _write_sample(tmp_path, "aucune_vente.txt", "# Aucune vente\n")
    assert compute_cash_total(vide) == 0, (
        "Un journal sans entrée valide doit donner un total de 0."
    )


def test_count_keyword_entries_sans_casse_et_limite_libelle(tmp_path: Path):
    journal = _write_sample(
        tmp_path,
        "mots.txt",
        "Café Touba Grand Format | 2000\n"
        "Sucre en poudre | 1200\n"
        "Livraison café bureau | 3500\n"
        "# café en commentaire | 9999\n"
        "Pain | 500\n",
    )

    nb_cafe = count_keyword_entries(journal, "CAFÉ")
    assert nb_cafe == 2, (
        f"Avec keyword='CAFÉ' (insensible à la casse), attendu 2 entrées, obtenu {nb_cafe!r}."
    )

    nb_absent = count_keyword_entries(journal, "mil")
    assert nb_absent == 0, (
        f"Pour un mot-clé absent ('mil'), attendu 0, obtenu {nb_absent!r}."
    )

    nb_vide = count_keyword_entries(journal, "   ")
    assert nb_vide == 0, (
        "Un mot-clé vide ou composé uniquement d'espaces doit renvoyer 0."
    )

    # Le mot-clé ne doit pas matcher le montant si on cherche un chiffre.
    nb_montant = count_keyword_entries(journal, "1200")
    assert nb_montant == 0, (
        "La recherche doit porter uniquement sur le libellé avant '|', pas sur le montant."
    )
