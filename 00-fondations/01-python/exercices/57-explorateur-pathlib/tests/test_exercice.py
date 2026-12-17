"""Tests de l'exercice « Explorateur de rapports avec pathlib »."""

from pathlib import Path

from exercice import list_txt_stems, merge_txt_files


def test_list_txt_stems_recursif_et_filtre_fichiers(tmp_path: Path):
    (tmp_path / "bilan_yaounde.txt").write_text("OK", encoding="utf-8")
    (tmp_path / "notes.csv").write_text("a;b", encoding="utf-8")
    sous_dossier = tmp_path / "secteur_nord"
    sous_dossier.mkdir()
    (sous_dossier / "analyse_garoua.txt").write_text("OK", encoding="utf-8")
    # Un dossier nommé piege.txt ne doit pas être compté comme un fichier.
    (sous_dossier / "piege.txt").mkdir()

    stems = list_txt_stems(tmp_path)
    assert stems == ["analyse_garoua", "bilan_yaounde"], (
        f"Attendu ['analyse_garoua', 'bilan_yaounde'] (triés, sans extension et fichiers uniquement), "
        f"obtenu {stems!r}."
    )

    dossier_vide = tmp_path / "vide"
    dossier_vide.mkdir()
    assert list_txt_stems(dossier_vide) == [], (
        "Un dossier sans fichier .txt doit renvoyer une liste vide []."
    )


def test_merge_txt_files_cree_parents_et_ignore_vides(tmp_path: Path):
    source = tmp_path / "rapports"
    source.mkdir()
    (source / "02_douala.txt").write_text("  Port de Douala : 42 conteneurs  \n", encoding="utf-8")
    (source / "03_vide.txt").write_text("   \n  ", encoding="utf-8")
    sous = source / "ouest"
    sous.mkdir()
    (sous / "01_bafoussam.txt").write_text("Café arabica : récolte stable", encoding="utf-8")
    (sous / "ignore.md").write_text("Ne pas inclure", encoding="utf-8")

    output_file = tmp_path / "archives" / "2026" / "resume.txt"
    nb = merge_txt_files(source, output_file)

    assert nb == 2, (
        f"Deux fichiers .txt non vides doivent être fusionnés, obtenu {nb!r}."
    )
    assert output_file.exists(), (
        "Le fichier de sortie et ses dossiers parents doivent être créés automatiquement."
    )
    contenu = output_file.read_text(encoding="utf-8")
    attendu = "Port de Douala : 42 conteneurs\nCafé arabica : récolte stable\n"
    assert contenu == attendu, (
        f"Le contenu fusionné attendu est {attendu!r}, obtenu {contenu!r}."
    )


def test_merge_txt_files_aucun_fichier_valide(tmp_path: Path):
    source = tmp_path / "rien"
    source.mkdir()
    (source / "blanc.txt").write_text("   \n", encoding="utf-8")

    output_file = tmp_path / "sortie" / "vide.txt"
    nb = merge_txt_files(source, output_file)
    assert nb == 0, f"Aucun fichier non vide à fusionner : attendu 0, obtenu {nb!r}."
    assert output_file.read_text(encoding="utf-8") == "", (
        "Si aucun fichier non vide n'est fusionné, le fichier de sortie doit être vide."
    )

    # Le dossier parent existe déjà lors d'un deuxième appel (exist_ok=True).
    (source / "nouveau.txt").write_text("Douala", encoding="utf-8")
    nb_2 = merge_txt_files(source, output_file)
    assert nb_2 == 1, "Un deuxième appel sur un dossier parent déjà existant doit réussir."
