"""Tests de l'exercice « Organiser des dossiers avec os et shutil »."""

from pathlib import Path

from exercice import archive_and_clean, organize_by_extension


def test_organize_by_extension_copie_et_ignore_dossiers(tmp_path: Path):
    source = tmp_path / "telechargements_bamako"
    target = tmp_path / "trie"
    source.mkdir()

    (source / "prix_mil.CSV").write_text("produit;prix\nmil;350\n", encoding="utf-8")
    (source / "note_reunion.txt").write_text("Ordre du jour", encoding="utf-8")
    (source / "readme.MD").write_text("# Bamako", encoding="utf-8")
    (source / "recu.pdf").write_text("PDF factice", encoding="utf-8")
    # Un sous-dossier doit être ignoré par organize_by_extension.
    (source / "sous_dossier").mkdir()
    (source / "sous_dossier" / "interne.txt").write_text("Ignoré", encoding="utf-8")

    counts = organize_by_extension(source, target)
    assert counts == {"tableaux": 1, "textes": 2, "autres": 1}, (
        f"Compteurs attendus {{'tableaux': 1, 'textes': 2, 'autres': 1}}, obtenu {counts!r}."
    )

    assert (target / "tableaux" / "prix_mil.CSV").read_text(encoding="utf-8") == "produit;prix\nmil;350\n", (
        "Le fichier .CSV (majuscules) doit être copié dans le sous-dossier 'tableaux'."
    )
    assert (target / "textes" / "note_reunion.txt").exists(), (
        "Le fichier .txt doit être copié dans 'textes'."
    )
    assert (target / "textes" / "readme.MD").exists(), (
        "Le fichier .MD doit être copié dans 'textes'."
    )
    assert (target / "autres" / "recu.pdf").exists(), (
        "Le fichier .pdf doit être copié dans 'autres'."
    )
    # Les originaux doivent rester dans source (copie, pas déplacement).
    assert (source / "recu.pdf").exists(), (
        "organize_by_extension doit copier les fichiers sans supprimer les originaux."
    )

    vide = tmp_path / "source_vide"
    vide.mkdir()
    assert organize_by_extension(vide, tmp_path / "cible_vide") == {}, (
        "Un dossier source vide doit renvoyer {}."
    )


def test_archive_and_clean_remplace_archive_et_supprime_source(tmp_path: Path):
    folder = tmp_path / "brouillons"
    (folder / "janvier").mkdir(parents=True)
    (folder / "a.txt").write_text("A", encoding="utf-8")
    (folder / "janvier" / "b.txt").write_text("B", encoding="utf-8")
    (folder / "janvier" / "c.csv").write_text("C", encoding="utf-8")

    backup = tmp_path / "backup_bamako"
    backup.mkdir()
    (backup / "ancien.txt").write_text("À écraser", encoding="utf-8")

    total = archive_and_clean(folder, backup)
    assert total == 3, (
        f"Trois fichiers doivent être archivés (les sous-dossiers inclus), obtenu {total!r}."
    )
    assert not folder.exists(), (
        "Le dossier d'origine doit être supprimé après l'archivage."
    )
    assert not (backup / "ancien.txt").exists(), (
        "L'ancien contenu de backup_dir doit être remplacé."
    )
    assert (backup / "janvier" / "b.txt").read_text(encoding="utf-8") == "B", (
        "Le contenu des sous-dossiers doit être préservé dans backup_dir."
    )
