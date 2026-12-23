"""Tests de l'exercice « Nettoyer et transformer du texte avec sed »."""

from pathlib import Path

import pytest
from exercice import sed_delete, sed_in_place_backup, sed_print_range, sed_substitute


def test_sed_substitute_flags_g_et_i():
    lignes = [
        "Lot 1 : karite brut (karite pur) - 2500 fcfa",
        "Lot 2 : savon au Karite (KARITE bio) - 1500 FCFA",
    ]
    # Sans g ni I : seule la première occurrence en minuscules change.
    un_seul = sed_substitute(lignes, "karite", "karité")
    assert un_seul == [
        "Lot 1 : karité brut (karite pur) - 2500 fcfa",
        "Lot 2 : savon au Karite (KARITE bio) - 1500 FCFA",
    ], "Sans global_replace ni ignore_case, seule la 1re occurrence exacte doit changer."

    # Avec g et I : toutes les occurrences changent quelle que soit la casse.
    tous = sed_substitute(lignes, "karite", "karité", global_replace=True, ignore_case=True)
    assert tous == [
        "Lot 1 : karité brut (karité pur) - 2500 fcfa",
        "Lot 2 : savon au karité (karité bio) - 1500 FCFA",
    ], "Avec global_replace=True et ignore_case=True, toutes les casses doivent être remplacées."

    # URL avec slashs (équivalent de s|http://|https://|g)
    liens = ["Site : http://coop-kara.tg (miroir : http://coop-kara.tg)"]
    assert sed_substitute(liens, r"http://coop-kara\.tg", "https://coop-kara.tg", global_replace=True) == [
        "Site : https://coop-kara.tg (miroir : https://coop-kara.tg)",
    ], "Les deux URL http:// doivent passer en https://."


def test_sed_delete_et_print_range():
    catalogue = [
        "# Catalogue Kara",
        "Lot 1 : beurre 2500 FCFA",
        "BROUILLON : test interne",
        "Lot 2 : savon 1500 FCFA",
        "# TODO verifier stock",
    ]
    assert sed_delete(catalogue, pattern=r"BROUILLON|# TODO") == [
        "# Catalogue Kara",
        "Lot 1 : beurre 2500 FCFA",
        "Lot 2 : savon 1500 FCFA",
    ], "sed '/motif/d' doit supprimer toutes les lignes correspondant au motif."

    assert sed_delete(catalogue, line_range=(2, 4)) == [
        "# Catalogue Kara",
        "# TODO verifier stock",
    ], "sed '2,4d' doit supprimer les lignes 2 à 4 incluses."

    assert sed_print_range(catalogue, 2, 3) == [
        "Lot 1 : beurre 2500 FCFA",
        "BROUILLON : test interne",
    ], "sed -n '2,3p' doit extraire uniquement les lignes 2 à 3 incluses."

    with pytest.raises(ValueError):
        sed_delete(catalogue)

    with pytest.raises(ValueError):
        sed_print_range(catalogue, 0, 2)

    with pytest.raises(ValueError):
        sed_print_range(catalogue, 4, 2)


def test_sed_in_place_backup(tmp_path: Path):
    page = tmp_path / "page.md"
    contenu_initial = "Lien : http://coop-kara.tg\nMiroir : http://coop-kara.tg\n"
    page.write_text(contenu_initial, encoding="utf-8")

    bak = sed_in_place_backup(page, r"http://", "https://", backup_ext=".bak")
    assert bak == tmp_path / "page.md.bak", "Le fichier de sauvegarde doit s'appeler page.md.bak."
    assert bak.read_text(encoding="utf-8") == contenu_initial, (
        "La sauvegarde .bak doit conserver le contenu original intact."
    )
    assert page.read_text(encoding="utf-8") == (
        "Lien : https://coop-kara.tg\nMiroir : https://coop-kara.tg\n"
    ), "Le fichier cible doit être mis à jour sur place avec toutes les occurrences remplacées."

    with pytest.raises(ValueError):
        sed_in_place_backup(page, "a", "b", backup_ext="")
