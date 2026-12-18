"""Tests de l'exercice « Redirections et pipes du terminal »."""

from pathlib import Path

import pytest
from exercice import run_pipeline, simulate_redirection


def test_simulate_redirection_ecraser_ajouter_et_dev_null(tmp_path: Path):
    # > écrase puis >> ajoute à la fin
    ecran = simulate_redirection(
        "Kara\n",
        "avertissement\n",
        stdout_target="villes.txt",
        stdout_append=False,
        stderr_target="/dev/null",
        workdir=tmp_path,
    )
    assert ecran == ("", ""), (
        "Avec stdout vers un fichier et stderr vers /dev/null, rien ne doit rester à l'écran."
    )
    assert (tmp_path / "villes.txt").read_text(encoding="utf-8") == "Kara\n", (
        "> doit écrire stdout dans villes.txt."
    )

    ecran2 = simulate_redirection(
        "Lome\n",
        "erreur fatale\n",
        stdout_target="villes.txt",
        stdout_append=True,
        workdir=tmp_path,
    )
    assert ecran2 == ("", "erreur fatale\n"), (
        "Sans redirection de stderr, stderr doit rester affiché à l'écran."
    )
    assert (tmp_path / "villes.txt").read_text(encoding="utf-8") == "Kara\nLome\n", (
        ">> doit ajouter à la fin sans effacer 'Kara'."
    )

    # > écrase l'existant
    simulate_redirection(
        "Sokode\n",
        "",
        stdout_target="villes.txt",
        stdout_append=False,
        workdir=tmp_path,
    )
    assert (tmp_path / "villes.txt").read_text(encoding="utf-8") == "Sokode\n", (
        "> sans append doit remplacer le contenu précédent."
    )


def test_simulate_redirection_combine_et_erreurs(tmp_path: Path):
    ecran = simulate_redirection(
        "pages/accueil.md\n",
        "ls: brouillons absent\n",
        stdout_target="tout.log",
        combine=True,
        workdir=tmp_path,
    )
    assert ecran == ("", ""), "&> doit vider les deux flux vers le fichier."
    assert (tmp_path / "tout.log").read_text(encoding="utf-8") == (
        "pages/accueil.md\nls: brouillons absent\n"
    ), "&> doit réunir stdout et stderr dans tout.log."

    # Ajouter avec &>>
    simulate_redirection(
        "pages/contact.md\n",
        "",
        stdout_target="tout.log",
        stdout_append=True,
        combine=True,
        workdir=tmp_path,
    )
    assert (tmp_path / "tout.log").read_text(encoding="utf-8").endswith("pages/contact.md\n"), (
        "&>> doit ajouter à la fin de tout.log."
    )

    # &>/dev/null jette tout
    assert simulate_redirection("ok\n", "err\n", stdout_target="/dev/null", combine=True) == ("", ""), (
        "&> /dev/null doit tout jeter sans exiger workdir."
    )

    with pytest.raises(ValueError):
        simulate_redirection("ok\n", "", stdout_target="sortie.txt", workdir=None)


def test_run_pipeline_et_tee(tmp_path: Path):
    lignes = [
        "Pot 250 g : 2500 FCFA",
        "Brouillon Karite : 0 FCFA",
        "Savon karite : 1000 FCFA",
        "Huile karite : 1800 FCFA",
        "Baume : 1200 FCFA",
    ]
    tee_path = tmp_path / "tarifs.txt"

    res = run_pipeline(
        lignes,
        [("grep_i", "karite"), ("grep_v", "Brouillon"), ("head", "2")],
        tee_file=tee_path,
        tee_append=False,
    )
    assert res == [
        "Savon karite : 1000 FCFA",
        "Huile karite : 1800 FCFA",
    ], "Le pipeline doit filtrer avec grep_i, exclure Brouillon et garder 2 lignes avec head."

    assert tee_path.read_text(encoding="utf-8") == (
        "Savon karite : 1000 FCFA\nHuile karite : 1800 FCFA\n"
    ), "tee doit écrire le résultat dans tarifs.txt tout en le renvoyant."

    # tee -a ajoute à la fin
    res2 = run_pipeline(lignes, [("grep", "Baume")], tee_file=tee_path, tee_append=True)
    assert res2 == ["Baume : 1200 FCFA"], "tee -a doit aussi renvoyer les lignes filtrées."
    assert tee_path.read_text(encoding="utf-8").endswith("Baume : 1200 FCFA\n"), (
        "tee -a doit ajouter la nouvelle ligne sans écraser les précédentes."
    )

    with pytest.raises(ValueError):
        run_pipeline(lignes, [("head", "-1")])

    with pytest.raises(ValueError):
        run_pipeline(lignes, [("inconnue", "x")])
