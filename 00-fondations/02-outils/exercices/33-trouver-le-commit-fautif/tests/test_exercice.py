"""Tests de l'exercice « Trouver le commit fautif avec git bisect run ».

La scène (un dépôt de 14 commits) est construite une seule fois, puis copiée pour chaque test.
Les scripts de test donnés à git bisect run sont écrits dans tmp_path, hors du dépôt.
Les tests vérifient l'état du dépôt (hash, branche, fichiers de .git), jamais le texte de Git.
"""

import os
import shutil
import subprocess
import sys
from datetime import UTC, datetime

import pytest
from exercice import _run_git, find_first_bad_commit


def _isolate(monkeypatch, folder):
    """Isole Git de la configuration de la machine : aucun éditeur, aucune saisie."""
    empty_config = folder / "gitconfig-vide"
    empty_config.write_text("", encoding="utf-8")
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(empty_config))
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    monkeypatch.setenv("GIT_PAGER", "cat")
    monkeypatch.setenv("GIT_EDITOR", "true")
    monkeypatch.setenv("LANG", "C")
    monkeypatch.setenv("LC_ALL", "C")
    for name in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE"):
        monkeypatch.delenv(name, raising=False)


@pytest.fixture(autouse=True)
def isolate_git(tmp_path, monkeypatch):
    _isolate(monkeypatch, tmp_path)


# ---------------------------------------------------------------------------
# Outils pour préparer la scène
# ---------------------------------------------------------------------------


def _git(repo, *args, stdin=None):
    """Lance une commande Git dans `repo` et renvoie sa sortie (erreur si Git échoue)."""
    result = subprocess.run(["git", *args], cwd=repo, capture_output=True, input=stdin, check=True)
    return result.stdout.decode("utf-8").strip()


def _tarifs(frais_km, extra=""):
    return f"frais_fixe = 500\nfrais_km = {frais_km}\n{extra}"


LIVRAISON = (
    "from tarifs import frais_fixe, frais_km\n"
    "\n"
    "distance = 12\n"
    "print(frais_fixe + distance * frais_km)\n"
)
README = "# Livraisons de la coopérative de Kara\n"

# L'historique de la scène : (branche, numéro du parent si la branche est nouvelle,
# fichiers {nom: contenu} ajoutés ou modifiés, message). Le commit n° k est daté du k novembre.
HISTORY = [
    ("main", None, {"README.md": README, ".gitignore": "__pycache__/\n",
                    "tarifs.py": _tarifs(150), "livraison.py": LIVRAISON},
     "Calcul des frais de livraison"),                                              # 1 = c0, v2.0
    ("main", None, {"quartiers.md": "Kpéwa, Tomdè, Chaminade\n"}, "Page des quartiers"),
    ("main", None, {"horaires.md": "Livraisons de 8 h à 18 h\n"}, "Horaires de livraison"),
    ("site-mobile", 3, {"mobile.md": "Menu\n"}, "Menu pour téléphone"),
    ("site-mobile", None, {"mobile.md": "Menu\nGros boutons\n"}, "Boutons plus grands"),
    ("main", None, {"contact.md": "Livreur : 90 00 00 00\n"}, "Numéro du livreur"),
    ("main", None, {"tarifs.py": _tarifs(15, "zone_bassar = 2000\n")},
     "Livraison à Bassar"),                                                         # c4 : casse
    ("main", None, {"photos.md": "Photos des livreurs\n"}, "Photos des livreurs"),
    ("main", None, {"groupe.md": "Tarif de groupe\n"}, "Tarif de groupe"),
    ("main", None, {"tarifs.py": _tarifs(150, "zone_bassar = 2000\n")},
     "Corriger le tarif au kilomètre"),                                             # c7 : répare
    ("main", None, {"faq.md": "Questions sur la livraison\n"}, "FAQ livraison"),
    ("main", None, {"tarifs.py": _tarifs(105, "zone_bassar = 2000\nzone_niamtougou = 2500\n")},
     "Livraison à Niamtougou"),                                                     # c9 : recasse
    ("main", None, {"README.md": README + "Zones : Kara, Bassar, Niamtougou\n"},
     "Zones dans le README"),
    ("main", None, {"partenaires.md": "Nos partenaires\n"}, "Page partenaires"),
]


def _data(text):
    """Un bloc « data » de git fast-import : la taille en octets, puis le texte."""
    raw = text.encode("utf-8")
    return b"data %d\n" % len(raw) + raw + b"\n"


def _build_scene(root):
    """Livraisons de la coopérative de Kara : le tarif au kilomètre casse deux fois.

    main : c0 (tag v2.0) ... c4 casse (15) ... c7 répare (150) ... c9 recasse (105) ... c11.
    site-mobile part de c2, avec 2 commits. HEAD est laissé sur site-mobile.
    Tout l'historique est créé en une seule commande (git fast-import) : c'est bien plus
    rapide que 14 fois git add et git commit. Les dates fixes donnent les mêmes hash à chaque fois.
    Renvoie (dépôt, liste des 12 hash de main, bout de site-mobile).
    """
    repo = root / "kara-livraison"
    repo.mkdir()
    _git(repo, "init", "-q", "-b", "main")
    _git(repo, "config", "--local", "user.name", "Koffi Mensah")
    _git(repo, "config", "--local", "user.email", "koffi@example.com")

    stream = b""
    for number, (branch, parent, files, message) in enumerate(HISTORY, start=1):
        when = int(datetime(2026, 11, number, 9, tzinfo=UTC).timestamp())
        who = f"Koffi Mensah <koffi@example.com> {when} +0000"
        stream += f"commit refs/heads/{branch}\nmark :{number}\n".encode()
        stream += f"author {who}\ncommitter {who}\n".encode() + _data(message)
        if parent is not None:
            stream += f"from :{parent}\n".encode()
        for name, content in files.items():
            stream += f"M 100644 inline {name}\n".encode() + _data(content)
        stream += b"\n"
    stream += b"reset refs/tags/v2.0\nfrom :1\n\n"

    marks = root / "marques.txt"
    _git(repo, "fast-import", "--quiet", f"--export-marks={marks}", stdin=stream)
    # Remplit le working tree, vide après fast-import (dépôt temporaire du test).
    _git(repo, "checkout", "-q", "-f", "site-mobile")

    hashes = {}
    for line in marks.read_text(encoding="utf-8").splitlines():
        mark, commit = line.split()
        hashes[int(mark[1:])] = commit
    main = [hashes[n] for n, entry in enumerate(HISTORY, start=1) if entry[0] == "main"]
    return repo, main, hashes[5]


@pytest.fixture(scope="session")
def template(tmp_path_factory):
    """Construit la scène une seule fois : chaque test en reçoit une copie neuve.

    Une commande Git peut prendre un dixième de seconde sur certains PC :
    copier un dossier est bien plus rapide que de refaire tous les commits.
    """
    root = tmp_path_factory.mktemp("modele")
    with pytest.MonkeyPatch.context() as mp:
        _isolate(mp, root)
        return _build_scene(root)


@pytest.fixture
def scene(tmp_path, template):
    """Copie neuve de la scène : (dépôt, hash de main, bout de site-mobile)."""
    repo, commits, mobile_tip = template
    return shutil.copytree(repo, tmp_path / repo.name), commits, mobile_tip


def _script(folder, name, body, executable=True):
    """Écrit un script shell hors du dépôt, et le rend exécutable si demandé."""
    folder.mkdir(exist_ok=True)
    path = folder / name
    path.write_text("#!/bin/sh\n" + body, encoding="utf-8")
    if executable:
        os.chmod(path, 0o755)
    return path


# Code 0 si la ligne « frais_km = 150 » est dans tarifs.py, 1 sinon.
CHECK_RATE = 'grep -qx "frais_km = 150" tarifs.py\n'


def _assert_out_of_bisect(repo, tip, branch="site-mobile"):
    """Vérifie que la session est fermée et que HEAD est revenu sur la branche de départ."""
    git_dir = repo / ".git"
    leftovers = sorted(p.name for p in git_dir.glob("BISECT_*"))
    assert leftovers == [], (
        f"La session de bisect est restée ouverte : .git contient encore {leftovers}. "
        "Lance toujours git bisect reset, même en cas d'erreur (bloc finally)."
    )
    marks = sorted(p.name for p in git_dir.glob("refs/bisect/*"))
    assert marks == [], (
        f"Des marques de bisect sont restées dans le dépôt (refs/bisect : {marks}) : "
        "git bisect reset n'a pas été lancé à la fin."
    )
    # Une seule commande : le hash de HEAD, puis le nom de sa branche (« HEAD » si détaché).
    head, current = _git(repo, "rev-parse", "HEAD", "--abbrev-ref", "HEAD").splitlines()
    assert current == branch, (
        f"Après la recherche, HEAD doit être revenu sur la branche {branch!r}. "
        f"Obtenu : {current!r} (« HEAD » = detached HEAD). As-tu oublié git bisect reset ?"
    )
    assert head == tip, (
        f"HEAD doit être revenu sur {tip[:7]}, le commit de départ. Il est sur {head[:7]}."
    )


def _expect_value_error(why, *args):
    """Appelle find_first_bad_commit(*args) et vérifie qu'elle lève ValueError."""
    try:
        found = find_first_bad_commit(*args)
    except ValueError:
        return
    pytest.fail(
        f"Attendu : une ValueError, car {why}. "
        f"Ta fonction n'a levé aucune erreur et a renvoyé {found!r}."
    )


# ---------------------------------------------------------------------------
# Les recherches qui aboutissent
# ---------------------------------------------------------------------------


def test_trouve_le_premier_mauvais_commit(scene, tmp_path):
    repo, c, mobile_tip = scene
    script = _script(tmp_path / "scripts", "verifier-tarif.sh", CHECK_RATE)

    found = find_first_bad_commit(repo, "v2.0", c[6], script)

    assert found == c[4], (
        f"Le premier mauvais commit est {c[4][:7]} (« Livraison à Bassar »). "
        f"Tu as renvoyé {found!r}. Renvoie le hash complet de la ligne "
        "« … is the first bad commit », et donne à git bisect start le mauvais, puis le bon."
    )
    _assert_out_of_bisect(repo, mobile_tip)
    assert (repo / "mobile.md").exists(), (
        "Le working tree doit montrer de nouveau la branche site-mobile (mobile.md manque)."
    )
    status = _git(repo, "status", "--porcelain")
    assert status == "", f"Le working tree doit rester propre. git status montre : {status!r}"


def test_part_d_un_bon_commit_plus_recent(scene, tmp_path):
    repo, c, mobile_tip = scene
    # Un script Python : il lit tarifs.py du commit testé et vérifie le prix de 12 km
    # (500 + 12 x 150 = 2 300 FCFA).
    script = tmp_path / "scripts" / "verifier-prix.py"
    script.parent.mkdir()
    python = sys.executable if " " not in sys.executable else "/usr/bin/env python3"
    script.write_text(
        f"#!{python}\n"
        "import os\n"
        "import sys\n"
        "\n"
        "sys.dont_write_bytecode = True\n"
        "sys.path.insert(0, os.getcwd())\n"
        "from tarifs import frais_fixe, frais_km\n"
        "\n"
        "sys.exit(0 if frais_fixe + 12 * frais_km == 2300 else 1)\n",
        encoding="utf-8",
    )
    os.chmod(script, 0o755)

    found = find_first_bad_commit(repo, c[7][:7], "main", script)

    assert found == c[9], (
        f"Entre {c[7][:7]} (bon) et main (mauvais), le premier mauvais commit est "
        f"{c[9][:7]} (« Livraison à Niamtougou »). Tu as renvoyé {found!r}. "
        "Utilise bien les deux commits reçus, pas v2.0 ni HEAD."
    )
    _assert_out_of_bisect(repo, mobile_tip)


def test_un_commit_saute_avec_le_code_125(scene, tmp_path):
    repo, c, mobile_tip = scene
    # Code 125 (« impossible à tester ») pour le seul commit « Photos des livreurs ».
    skipped = tmp_path / "sauts.txt"
    body = f"if [ -f photos.md ] && [ ! -f groupe.md ]; then echo saut >> '{skipped}'; exit 125; fi\n"
    script = _script(tmp_path / "scripts", "verifier-saut.sh", body + CHECK_RATE)

    found = find_first_bad_commit(repo, c[3], c[6], script)

    assert skipped.exists(), (
        "Le script n'a jamais été lancé sur « Photos des livreurs » : "
        f"la recherche doit aller de {c[3][:7]} (bon) à {c[6][:7]} (mauvais)."
    )
    assert found == c[4], (
        f"Même avec « Photos des livreurs » sauté (code 125), Git trouve {c[4][:7]}. "
        f"Tu as renvoyé {found!r}."
    )
    _assert_out_of_bisect(repo, mobile_tip)


# ---------------------------------------------------------------------------
# Les erreurs : ValueError, et le dépôt toujours laissé hors bisect
# ---------------------------------------------------------------------------


def test_trop_de_commits_sautes(scene, tmp_path):
    repo, c, mobile_tip = scene
    # Code 125 pour « FAQ livraison » et « Livraison à Niamtougou » : Git ne peut plus trancher.
    body = "if [ -f faq.md ] && ! grep -q Zones README.md; then exit 125; fi\n"
    script = _script(tmp_path / "scripts", "verifier-sauts.sh", body + CHECK_RATE)

    _expect_value_error(
        "Git ne peut désigner qu'une liste de candidats", repo, c[7], c[10], script
    )
    _assert_out_of_bisect(repo, mobile_tip)


def test_bon_et_mauvais_inverses(scene, tmp_path):
    repo, c, mobile_tip = scene
    script = _script(tmp_path / "scripts", "verifier-tarif.sh", CHECK_RATE)

    _expect_value_error(
        "le bon commit v2.0 a été donné comme mauvais, et inversement", repo, c[6], "v2.0", script
    )
    _assert_out_of_bisect(repo, mobile_tip)


def test_commit_inexistant(scene, tmp_path):
    repo, c, mobile_tip = scene
    script = _script(tmp_path / "scripts", "verifier-tarif.sh", CHECK_RATE)

    _expect_value_error("le bon commit v9.9 n'existe pas", repo, "v9.9", c[6], script)
    _assert_out_of_bisect(repo, mobile_tip)

    _expect_value_error("le mauvais commit fff… n'existe pas", repo, "v2.0", "f" * 40, script)
    _assert_out_of_bisect(repo, mobile_tip)


def test_script_non_executable(scene, tmp_path):
    repo, c, mobile_tip = scene
    script = _script(tmp_path / "scripts", "verifier-tarif.sh", CHECK_RATE, executable=False)

    _expect_value_error(
        "le script n'est pas exécutable : git bisect run échoue", repo, "v2.0", c[6], script
    )
    _assert_out_of_bisect(repo, mobile_tip)


def test_script_qui_arrete_la_recherche(scene, tmp_path):
    repo, c, mobile_tip = scene
    # Un code de 128 à 255 arrête git bisect run, mais laisse la session ouverte.
    script = _script(tmp_path / "scripts", "verifier-casse.sh", "exit 200\n")

    _expect_value_error(
        "le script répond 200 : git bisect run s'arrête", repo, "v2.0", c[6], script
    )
    _assert_out_of_bisect(repo, mobile_tip)


def test_script_introuvable(scene, tmp_path):
    repo, c, mobile_tip = scene
    # Git note chaque déplacement de HEAD dans ce journal : c'est ce que montre git reflog.
    journal = repo / ".git" / "logs" / "HEAD"
    before = journal.read_text(encoding="utf-8")

    _expect_value_error(
        "le script absent.sh n'existe pas", repo, "v2.0", c[6], tmp_path / "absent.sh"
    )

    assert journal.read_text(encoding="utf-8") == before, (
        "HEAD a bougé alors que le script n'existe pas : vérifie .is_file() "
        "AVANT git bisect start. En cas de refus, rien ne doit bouger."
    )
    _assert_out_of_bisect(repo, mobile_tip)


def test_run_git_n_a_pas_change(scene):
    repo, _, _ = scene
    try:
        output = _run_git(repo, ["rev-parse", "--verify", "commit-inconnu"])
    except ValueError:
        return
    pytest.fail(
        "_run_git est fournie : ne la change pas. Quand Git échoue, elle doit lever ValueError. "
        f"Ici, elle a renvoyé {output!r}."
    )


def test_dossier_de_travail_pas_propre(scene, tmp_path):
    repo, c, mobile_tip = scene
    script = _script(tmp_path / "scripts", "verifier-tarif.sh", CHECK_RATE)
    readme = "# Livraisons de la coopérative de Kara\nBrouillon de Koffi\n"
    (repo / "README.md").write_text(readme, encoding="utf-8")

    _expect_value_error("README.md est modifié sans commit", repo, "v2.0", c[6], script)

    leftovers = sorted(p.name for p in (repo / ".git").glob("BISECT_*"))
    assert leftovers == [], (
        "Avec un fichier modifié, la fonction doit refuser AVANT git bisect start. "
        f".git contient : {leftovers}. Regarde git status --porcelain d'abord."
    )
    content = (repo / "README.md").read_text(encoding="utf-8")
    assert content == readme, f"La modification de README.md a été perdue : {content!r}."
    assert _git(repo, "branch", "--show-current") == "site-mobile", (
        "Tu dois rester sur site-mobile : la recherche ne doit pas commencer."
    )
    assert _git(repo, "rev-parse", "HEAD") == mobile_tip, "HEAD ne doit pas bouger."


def test_chemin_relatif_du_script(scene, tmp_path, monkeypatch):
    repo, c, mobile_tip = scene
    _script(tmp_path / "scripts", "verifier-tarif.sh", CHECK_RATE)
    # Python tourne dans le dossier des scripts ; Git, lui, lance le script depuis le dépôt.
    monkeypatch.chdir(tmp_path / "scripts")

    found = find_first_bad_commit(repo, c[3], c[5], "verifier-tarif.sh")

    assert found == c[4], (
        f"Avec un chemin relatif, attendu {c[4][:7]}, obtenu {found!r}. "
        "Git lance le script depuis le dépôt : donne-lui le chemin complet avec .resolve()."
    )
    _assert_out_of_bisect(repo, mobile_tip)
