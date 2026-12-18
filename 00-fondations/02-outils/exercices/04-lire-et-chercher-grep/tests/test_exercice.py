"""Tests de l'exercice « Lire et filtrer des fichiers avec cat et grep »."""

from pathlib import Path

from exercice import grep_directory, grep_lines, number_lines


def test_number_lines():
    assert number_lines(["# Kara", "Beurre 2500 FCFA"]) == [
        "1: # Kara",
        "2: Beurre 2500 FCFA",
    ], "number_lines doit numéroter les lignes à partir de 1."

    assert number_lines([]) == [], "Une liste vide doit renvoyer []."


def test_grep_lines_options_et_regex():
    catalogue = [
        "# Catalogue Kara Karite",
        "- Beurre brut 1 kg : 2500 FCFA",
        "- Savon karite 100 g : 600 FCFA",
        "- Huile de karite 250 ml : 1800 FCFA",
        "- Baume levres : 1200 FCFA",
    ]

    assert grep_lines(catalogue, "karite", ignore_case=True, line_numbers=True) == [
        "1:# Catalogue Kara Karite",
        "3:- Savon karite 100 g : 600 FCFA",
        "4:- Huile de karite 250 ml : 1800 FCFA",
    ], "grep -in 'karite' doit ignorer la casse et préfixer par le numéro de ligne."

    assert grep_lines(catalogue, "karite", ignore_case=True, count_only=True) == 3, (
        "grep -ic 'karite' doit renvoyer le nombre total 3."
    )

    assert grep_lines(catalogue, "karite", ignore_case=True, invert=True) == [
        "- Beurre brut 1 kg : 2500 FCFA",
        "- Baume levres : 1200 FCFA",
    ], "grep -iv 'karite' doit renvoyer uniquement les lignes sans 'karite'."

    assert grep_lines(catalogue, "^#") == ["# Catalogue Kara Karite"], (
        "L'ancre '^' doit cibler le début de ligne."
    )

    assert grep_lines(catalogue, r"karite.*250.*FCFA$") == [
        "- Huile de karite 250 ml : 1800 FCFA",
    ], "Les symboles '.*' et '$' doivent fonctionner dans le motif."


def test_grep_directory_recursif(tmp_path: Path):
    (tmp_path / "sous").mkdir()
    (tmp_path / "accueil.md").write_text("# Cooperative de Kara\nBienvenue\n", encoding="utf-8")
    (tmp_path / "sous" / "contact.md").write_text("Lome et kara\n# Contact\n", encoding="utf-8")

    assert grep_directory(tmp_path, "^#") == [
        "accueil.md:1:# Cooperative de Kara",
        "sous/contact.md:2:# Contact",
    ], "grep -rn '^#' doit renvoyer chemin:numero:ligne triés par fichier."

    assert grep_directory(tmp_path, "kara", ignore_case=True) == [
        "accueil.md:1:# Cooperative de Kara",
        "sous/contact.md:1:Lome et kara",
    ], "grep_directory doit transmettre ignore_case=True."
