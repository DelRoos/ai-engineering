"""Tests de l'exercice « Avance, retard et branche d'un collègue ».

La scène est construite une seule fois, puis copiée pour chaque test :
- github.git, un dépôt nu, joue GitHub ;
- cle-usb.git, un autre dépôt nu, joue une copie de sauvegarde sur une clé USB ;
- koffi, un clone, a des commits locaux et une vieille photo d'origin ;
- aicha, un autre clone, a poussé de nouveaux commits et de nouvelles branches.
Aucun réseau : les URL des remotes sont des chemins du dossier temporaire.
Les tests vérifient l'état des dépôts (hash, branches, branches amont), jamais le texte de Git.
"""

import shutil
import subprocess
from datetime import UTC, datetime

import pytest
from exercice import count_ahead_behind, track_colleague_branch


def _isolate(monkeypatch, folder):
    """Isole Git de la configuration de la machine : aucun éditeur, aucune saisie, aucun SSH."""
    empty_config = folder / "gitconfig-vide"
    empty_config.write_text("", encoding="utf-8")
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(empty_config))
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    monkeypatch.setenv("GIT_PAGER", "cat")
    monkeypatch.setenv("GIT_EDITOR", "true")
    monkeypatch.setenv("GIT_TERMINAL_PROMPT", "0")
    monkeypatch.setenv("GIT_SSH_COMMAND", "false")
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


def _data(text):
    """Un bloc « data » de git fast-import : la taille en octets, puis le texte."""
    raw = text.encode("utf-8")
    return b"data %d\n" % len(raw) + raw + b"\n"


def _import(repo, root, author, commits):
    """Crée des commits d'un coup avec git fast-import, et renvoie {nom: hash}.

    `commits` : liste de (nom, branche, parent, fichier, contenu, message). Le parent est
    le nom d'un commit de la même liste, ou une référence qui existe déjà (« refs/…^0 »).
    """
    marks = {name: number for number, (name, *_rest) in enumerate(commits, start=1)}
    stream = b""
    for number, (name, branch, parent, filename, content, message) in enumerate(commits, start=1):
        when = int(datetime(2026, 12, number, 9, tzinfo=UTC).timestamp())
        who = f"{author} {when} +0000"
        stream += f"commit refs/heads/{branch}\nmark :{number}\n".encode()
        stream += f"author {who}\ncommitter {who}\n".encode() + _data(message)
        if parent is not None:
            source = f":{marks[parent]}" if parent in marks else parent
            stream += f"from {source}\n".encode()
        stream += f"M 100644 inline {filename}\n".encode() + _data(content) + b"\n"
    marks_file = root / "marques.txt"
    _git(repo, "fast-import", "--quiet", f"--export-marks={marks_file}", stdin=stream)
    by_number = {}
    for line in marks_file.read_text(encoding="utf-8").splitlines():
        mark, commit = line.split()
        by_number[int(mark[1:])] = commit
    return {name: by_number[number] for name, number in marks.items()}


KOFFI = "Koffi Mensah <koffi@example.com>"
AICHA = "Aïcha Diallo <aicha@example.com>"
README = "# Coopérative de karité de Kara\n"


def _build_scene(root):
    """Construit les quatre dépôts. Renvoie {nom du commit: hash}.

    Chez Koffi (HEAD sur main) :
    - main a 1 commit à lui (k1) ; origin/main a 3 commits d'Aïcha de plus, pas encore vus ;
    - recettes suit origin/page-recettes, qui a 2 commits d'Aïcha de plus, pas encore vus ;
    - page-contact suit origin/page-contact et a 2 commits à lui (c1, c2) ;
    - brouillon n'a pas de branche amont.
    Sur origin, pas encore vues par Koffi : page-tarifs et page-horaires.
    Sur cle-usb, déjà vues par Koffi : page-horaires (une autre version) et page-archives.
    """
    github = root / "github.git"
    github.mkdir()
    _git(github, "init", "-q", "--bare", "--template=", "-b", "main")
    h = _import(github, root, KOFFI, [
        ("m1", "main", None, "README.md", README, "Accueil du site de la coopérative"),
        ("m2", "main", "m1", "quartiers.md", "Kpéwa, Tomdè, Chaminade\n", "Page des quartiers"),
        ("r1", "page-recettes", "m2", "recettes.md", "Beurre de karité fouetté\n",
         "Page des recettes"),
        ("p1", "page-contact", "m2", "contact.md", "Tél. : 90 00 00 00\n", "Page de contact"),
    ])

    # La clé USB : une copie de GitHub, avec deux branches à elle.
    _git(root, "clone", "-q", "--bare", "--template=", "github.git", "cle-usb.git")
    h |= _import(root / "cle-usb.git", root, KOFFI, [
        ("h0", "page-horaires", h["m2"], "horaires.md", "Marché : lundi\n", "Anciens horaires"),
        ("z1", "page-archives", h["m2"], "archives.md", "Saison 2025\n", "Archives 2025"),
    ])

    # Le PC de Koffi : un clone, ses branches, le remote cle-usb, puis ses commits locaux.
    koffi = root / "koffi"
    # maintenance.auto=false : aucun ménage automatique après chaque fetch (tests plus rapides).
    _git(root, "clone", "-q", "--template=", "-c", "user.name=Koffi Mensah",
         "-c", "user.email=koffi@example.com", "-c", "maintenance.auto=false",
         "github.git", "koffi")
    _git(koffi, "branch", "-q", "--track", "recettes", "origin/page-recettes")
    _git(koffi, "branch", "-q", "--track", "page-contact", "origin/page-contact")
    _git(koffi, "branch", "-q", "brouillon")
    _git(koffi, "remote", "add", "cle-usb", str(root / "cle-usb.git"))
    _git(koffi, "fetch", "-q", "cle-usb")
    h |= _import(koffi, root, KOFFI, [
        ("k1", "main", "refs/heads/main^0", "catalogue.md", "Beurre, savon\n",
         "Catalogue des produits"),
        ("c1", "page-contact", "refs/heads/page-contact^0", "contact.md",
         "Tél. : 90 00 00 00\nKara, quartier Kpéwa\n", "Adresse de la coopérative"),
        ("c2", "page-contact", "c1", "plan.md", "Plan d'accès\n", "Plan d'accès"),
        ("b1", "brouillon", "refs/heads/brouillon^0", "idees.md", "Vendre à Sokodé\n",
         "Idées en vrac"),
    ])
    # Remplit le working tree de main, en retard après fast-import (dépôt temporaire du test).
    _git(koffi, "checkout", "-q", "-f", "main")

    # Le PC d'Aïcha : un clone, ses commits, puis un vrai git push vers github.git.
    aicha = root / "aicha"
    _git(root, "clone", "-q", "--template=", "github.git", "aicha")
    h |= _import(aicha, root, AICHA, [
        ("a1", "main", "refs/heads/main^0", "horaires.md", "Marché : samedi\n",
         "Horaires du marché"),
        ("a2", "main", "a1", "prix.md", "Beurre : 1 500 FCFA le pot\n", "Prix du beurre"),
        ("a3", "main", "a2", "savon.md", "Savon : 500 FCFA\n", "Prix du savon"),
        ("r2", "page-recettes", "refs/remotes/origin/page-recettes^0", "recettes.md",
         "Beurre de karité fouetté\nBaume pour les lèvres\n", "Recette du baume"),
        ("r3", "page-recettes", "r2", "photos.md", "Photos des recettes\n", "Photos des recettes"),
        ("g1", "page-tarifs", "a3", "tarifs.md", "Livraison à Bassar : 2 000 FCFA\n",
         "Tarifs de livraison"),
        ("h1", "page-horaires", "a3", "horaires.md", "Marché : samedi, 7 h à 13 h\n",
         "Horaires détaillés"),
    ])
    _git(aicha, "push", "-q", "origin", "main", "page-recettes", "page-tarifs", "page-horaires")
    return h


@pytest.fixture(scope="session")
def template(tmp_path_factory):
    """Construit la scène une seule fois : chaque test en reçoit une copie neuve.

    Une commande Git peut prendre un dixième de seconde sur certains PC :
    copier trois dossiers est bien plus rapide que de tout refaire.
    """
    root = tmp_path_factory.mktemp("modele")
    with pytest.MonkeyPatch.context() as mp:
        _isolate(mp, root)
        return root, _build_scene(root)


@pytest.fixture
def scene(tmp_path, template):
    """Copie neuve de github.git, cle-usb.git et koffi : (dépôt de Koffi, hash des commits)."""
    root, hashes = template
    copy = tmp_path / "scene"
    for name in ("github.git", "cle-usb.git", "koffi"):
        shutil.copytree(root / name, copy / name)
    # Les remotes de Koffi pointent vers la copie, pas vers le modèle partagé.
    config = copy / "koffi" / ".git" / "config"
    text = config.read_text(encoding="utf-8")
    for old in {str(root.resolve()), str(root)}:
        text = text.replace(old, str(copy))
    config.write_text(text, encoding="utf-8")
    return copy / "koffi", hashes


# Les branches locales de Koffi au départ, et leur commit.
def _start(h):
    return {"main": h["k1"], "recettes": h["r1"], "page-contact": h["c2"], "brouillon": h["b1"]}


def _state(repo):
    """En une commande : la branche courante, {branche locale: hash}, {suivi à distance: hash}."""
    output = _git(
        repo, "for-each-ref", "--format=%(HEAD)|%(refname)|%(objectname)",
        "refs/heads", "refs/remotes",
    )
    current, local, remote = None, {}, {}
    for line in output.splitlines():
        mark, ref, commit = line.split("|")
        if ref.startswith("refs/heads/"):
            local[ref.removeprefix("refs/heads/")] = commit
            if mark == "*":
                current = ref.removeprefix("refs/heads/")
        else:
            remote[ref.removeprefix("refs/remotes/")] = commit
    return current, local, remote


def _name(h, commit):
    """Le nom d'un commit de la scène (k1, a3…), pour des messages lisibles."""
    names = [name for name, value in h.items() if value == commit]
    return names[0] if names else (commit or "rien")[:7]


def _assert_local_unchanged(h, local, expected):
    """Vérifie que chaque branche locale de `expected` pointe toujours sur son commit."""
    for branch, commit in expected.items():
        found = local.get(branch)
        assert found == commit, (
            f"La branche locale {branch} devait rester sur {_name(h, commit)}. "
            f"Elle est sur {_name(h, found)}. Ta fonction ne doit déplacer aucune branche "
            "locale : git fetch, pas git pull ni git merge, et jamais git switch -C."
        )


def _assert_upstream(repo, branch, expected):
    """Vérifie la branche amont de `branch` avec git rev-parse --abbrev-ref <branche>@{upstream}."""
    result = subprocess.run(
        ["git", "rev-parse", "--abbrev-ref", f"{branch}@{{upstream}}"],
        cwd=repo, capture_output=True, text=True, encoding="utf-8", check=False,
    )
    found = result.stdout.strip() if result.returncode == 0 else "aucune branche amont"
    assert found == expected, (
        f"La branche {branch} doit suivre {expected}. Obtenu : {found}. "
        "Crée-la avec git switch --track origin/<branche>."
    )


def _expect_value_error(function, why, *args):
    """Appelle function(*args) et vérifie qu'elle lève ValueError."""
    try:
        found = function(*args)
    except ValueError:
        return
    pytest.fail(
        f"Attendu : une ValueError, car {why}. "
        f"Ta fonction n'a levé aucune erreur et a renvoyé {found!r}."
    )


# ---------------------------------------------------------------------------
# count_ahead_behind : avance et retard
# ---------------------------------------------------------------------------


def test_avance_et_retard_sur_main(scene):
    repo, h = scene

    found = count_ahead_behind(repo)

    if found == (3, 1):
        pytest.fail(
            "Tu as renvoyé (3, 1) : l'avance et le retard sont inversés. Le premier nombre "
            "est l'avance (commits de Koffi à envoyer), le second le retard."
        )
    if found == (1, 0):
        pytest.fail(
            "Tu as renvoyé (1, 0) : le retard reste à 0, car la photo origin/main est vieille. "
            "Lance git fetch avant de compter."
        )
    assert found == (1, 3), (
        "Koffi a 1 commit à lui sur main, et Aïcha en a poussé 3 qu'il n'a pas encore : "
        f"attendu (1, 3), obtenu {found!r}. Renvoie un tuple de deux entiers (avance, retard)."
    )
    current, local, remote = _state(repo)
    assert current == "main", f"Koffi doit rester sur main. Il est sur {current!r}."
    _assert_local_unchanged(h, local, _start(h))
    assert remote.get("origin/main") == h["a3"], (
        "Après ta fonction, origin/main doit montrer le dernier commit d'Aïcha "
        f"({_name(h, h['a3'])}). Il montre {_name(h, remote.get('origin/main'))} : "
        "as-tu lancé git fetch ?"
    )


def test_seulement_en_retard_sur_une_autre_branche(scene):
    repo, h = scene
    # La branche locale s'appelle recettes ; sa branche amont, origin/page-recettes.
    _git(repo, "switch", "-q", "recettes")

    found = count_ahead_behind(repo)

    assert found == (0, 2), (
        "Sur recettes, Koffi n'a aucun commit à lui, et Aïcha a poussé 2 commits sur "
        f"page-recettes : attendu (0, 2), obtenu {found!r}. Compare la branche courante (HEAD) "
        "à SA branche amont, avec @{upstream} : pas à origin/main, ni à origin/recettes."
    )
    current, local, remote = _state(repo)
    assert current == "recettes", f"Koffi doit rester sur recettes. Il est sur {current!r}."
    _assert_local_unchanged(h, local, _start(h))
    assert remote.get("origin/page-recettes") == h["r3"], (
        "Après ta fonction, origin/page-recettes doit montrer le dernier commit d'Aïcha. "
        "Lance git fetch sans argument : il récupère toutes les branches d'origin."
    )


def test_branche_sans_branche_amont(scene):
    repo, h = scene
    _git(repo, "switch", "-q", "brouillon")

    _expect_value_error(
        count_ahead_behind, "la branche brouillon n'a pas de branche amont", repo
    )
    current, local, _remote = _state(repo)
    assert current == "brouillon", f"Koffi doit rester sur brouillon, pas sur {current!r}."
    _assert_local_unchanged(h, local, _start(h))


def test_detached_head(scene):
    repo, h = scene
    _git(repo, "switch", "-q", "--detach", h["c1"])

    _expect_value_error(
        count_ahead_behind, "en detached HEAD, il n'y a pas de branche courante", repo
    )
    assert _git(repo, "rev-parse", "HEAD") == h["c1"], "HEAD ne doit pas bouger."


# ---------------------------------------------------------------------------
# track_colleague_branch : la branche d'un collègue
# ---------------------------------------------------------------------------


def test_recupere_la_branche_d_aicha(scene):
    repo, h = scene

    found = track_colleague_branch(repo, "page-tarifs")

    current, local, remote = _state(repo)
    assert remote.get("origin/page-tarifs") == h["g1"], (
        "Koffi n'a jamais vu page-tarifs : lance git fetch origin avant de créer la branche."
    )
    assert local.get("page-tarifs") == h["g1"], (
        "La branche locale page-tarifs doit partir de origin/page-tarifs "
        f"({_name(h, h['g1'])}). Elle est sur {_name(h, local.get('page-tarifs'))}."
    )
    _assert_upstream(repo, "page-tarifs", "origin/page-tarifs")
    assert current == "page-tarifs", (
        f"Ta fonction doit passer sur page-tarifs, comme git switch. HEAD est sur {current!r}."
    )
    assert (repo / "tarifs.md").exists(), (
        "Le working tree doit montrer page-tarifs : tarifs.md manque."
    )
    assert found == h["g1"], (
        f"Renvoie le hash complet du commit de page-tarifs ({h['g1']}). Obtenu : {found!r}."
    )
    _assert_local_unchanged(h, local, _start(h))


def test_un_autre_remote_a_une_branche_du_meme_nom(scene):
    repo, h = scene
    # page-horaires existe sur origin (version d'Aïcha) et sur cle-usb (vieille version).

    found = track_colleague_branch(repo, "page-horaires")

    current, local, _remote = _state(repo)
    assert local.get("page-horaires") == h["h1"], (
        "page-horaires doit partir de la version d'origin "
        f"({_name(h, h['h1'])}), pas de celle de cle-usb. "
        f"Elle est sur {_name(h, local.get('page-horaires'))}. Si git switch page-horaires "
        "refuse, c'est qu'il trouve ce nom dans deux remotes : donne le nom complet, origin/…"
    )
    _assert_upstream(repo, "page-horaires", "origin/page-horaires")
    assert current == "page-horaires", f"HEAD doit être sur page-horaires, pas sur {current!r}."
    assert found == h["h1"], f"Attendu le hash {h['h1']}, obtenu {found!r}."
    _assert_local_unchanged(h, local, _start(h))


def test_branche_absente_d_origin(scene):
    repo, h = scene
    # page-archives existe seulement sur la clé USB, pas sur origin.

    _expect_value_error(
        track_colleague_branch, "page-archives n'existe pas sur origin (seulement sur cle-usb)",
        repo, "page-archives",
    )
    current, local, _remote = _state(repo)
    assert "page-archives" not in local, (
        "Aucune branche page-archives ne doit être créée : elle n'est pas sur origin."
    )
    assert current == "main", f"Koffi doit rester sur main. Il est sur {current!r}."
    _assert_local_unchanged(h, local, _start(h))


def test_branche_deja_locale(scene):
    repo, h = scene
    # page-contact existe déjà chez Koffi, avec 2 commits qu'il n'a pas encore poussés.

    _expect_value_error(
        track_colleague_branch, "page-contact existe déjà en local", repo, "page-contact"
    )
    current, local, _remote = _state(repo)
    assert local.get("page-contact") == h["c2"], (
        "page-contact doit garder les 2 commits de Koffi "
        f"({_name(h, h['c2'])}). Elle est sur {_name(h, local.get('page-contact'))} : "
        "ta fonction l'a écrasée. Vérifie d'abord qu'elle n'existe pas."
    )
    assert current == "main", f"Koffi doit rester sur main. Il est sur {current!r}."
    _assert_local_unchanged(h, local, _start(h))
