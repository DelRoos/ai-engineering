"""Tests de l'exercice « Écrire des reçus de boutique »."""

from pathlib import Path

from exercice import append_sale_log, count_logged_sales, write_receipt


def test_write_receipt_cree_et_ecrase_avec_accents(tmp_path: Path):
    receipt_path = tmp_path / "recu_kossi.txt"
    # On écrit d'abord un ancien contenu pour vérifier que le mode 'w' l'écrase.
    receipt_path.write_text("Ancien reçu à effacer\n", encoding="utf-8")

    total = write_receipt(
        receipt_path,
        "Sénamé Adjovi",
        [("Ciment 42.5", 5200), ("Clous acier (1 kg)", 1300)],
    )
    assert total == 6500, (
        f"Le total attendu est 6500 FCFA (5200 + 1300), obtenu {total!r}."
    )

    contenu = receipt_path.read_text(encoding="utf-8")
    attendu = (
        "Client : Sénamé Adjovi\n"
        "- Ciment 42.5 : 5200 FCFA\n"
        "- Clous acier (1 kg) : 1300 FCFA\n"
        "Total : 6500 FCFA\n"
    )
    assert contenu == attendu, (
        f"Le contenu du reçu ne correspond pas au format attendu.\n"
        f"Attendu :\n{attendu}\nObtenu :\n{contenu}"
    )

    # Cas limite : liste d'articles vide.
    vide_path = tmp_path / "recu_vide.txt"
    total_vide = write_receipt(vide_path, "Élodie", [])
    assert total_vide == 0, (
        f"Avec aucun article, le total doit valoir 0, obtenu {total_vide!r}."
    )
    assert vide_path.read_text(encoding="utf-8") == "Client : Élodie\nTotal : 0 FCFA\n", (
        "Un reçu sans article doit afficher le client et Total : 0 FCFA."
    )


def test_append_sale_log_et_count_logged_sales(tmp_path: Path):
    log_path = tmp_path / "ventes.log"

    assert count_logged_sales(log_path) == 0, (
        "Si le fichier journal n'existe pas encore, count_logged_sales doit renvoyer 0."
    )

    append_sale_log(log_path, "2026-12-10", "Sénamé", 6500)
    append_sale_log(log_path, "2026-12-10", "Félicien", 12000)

    lignes = log_path.read_text(encoding="utf-8")
    assert lignes == "2026-12-10;Sénamé;6500\n2026-12-10;Félicien;12000\n", (
        f"Les deux ventes doivent être ajoutées à la suite sans écraser ; obtenu {lignes!r}."
    )
    assert count_logged_sales(log_path) == 2, (
        "Deux ventes ont été ajoutées : count_logged_sales doit renvoyer 2."
    )

    # On vérifie que les lignes vides éventuelles ne sont pas comptées.
    with open(log_path, "a", encoding="utf-8") as file:
        file.write("\n   \n")
    assert count_logged_sales(log_path) == 2, (
        "Les lignes vides dans le journal ne doivent pas être comptées comme des ventes."
    )
