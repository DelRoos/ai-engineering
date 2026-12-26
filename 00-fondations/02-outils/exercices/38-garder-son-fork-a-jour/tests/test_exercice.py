"""Tests de l'exercice « Garder son fork à jour avec le dépôt d'origine ».

La scène (dépôt de Koffi, fork d'Aïcha, clone d'Aïcha) est construite une seule fois,
puis copiée pour chaque test. Les deux « dépôts GitHub » sont des dépôts nus locaux :
aucun test ne touche au réseau. Les tests vérifient l'état des dépôts (hash, branches,
remotes), jamais le texte des messages de Git.
"""

import shutil
import subprocess
from datetime import UTC, datetime

import pytest
from exercice import sync_fork


def _isolate(monkeypatch, folder):
    """Isole Git de la configuration de la machine : aucun éditeur, aucune saisie, aucun SSH.

    La configuration globale ne contient qu'un réglage : pas de maintenance automatique
    après fetch, merge et push (un processus de moins à chaque fois, rien d'autre ne change).
    """
    test_config = folder / "gitconfig-tests"
    test_config.write_text("[maintenance]\n\tauto = false\n", encoding="utf-8")
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(test_config))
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


KOFFI = "Koffi Mensah <koffi@example.com>"
AICHA = "Aïcha Diallo <aicha@example.com>"

# (numéro, branche, auteur, fichiers {nom: contenu}, message). Le commit n° k est daté du k décembre.
KOFFI_BEFORE_FORK = [
    (1, "main", KOFFI, {"index.md": "# Coopérative de karité de Kara\n",
                        "catalogue.md": "Beurre de karité : 2 500 FCFA le pot\n"},
     "Site de la coopérative de Kara"),
    (2, "main", KOFFI, {"quartiers.md": "Kpéwa, Tomdè, Chaminade\n"}, "Quartiers livrés"),
]
AICHA_BRANCHES = [
    (3, "page-contact", AICHA, {"contact.md": "Écris-nous : contact@example.com\n"},
     "Brouillon de la page contact"),
    (4, "tarifs-2027", AICHA, {"tarifs.md": "Tarifs 2027 : à confirmer\n"}, "Tarifs 2027"),
]
KOFFI_AFTER_FORK = [
    (5, "main", KOFFI, {"horaires.md": "Samedi : 7 h à 13 h\n"}, "Horaires du marché du samedi"),
    (6, "main", KOFFI, {"catalogue.md": "Beurre de karité : 2 500 FCFA le pot\n"
                                        "Huile de karité : 3 000 FCFA le litre\n"},
     "Huile de karité au catalogue"),
    (7, "main", KOFFI, {"equipe.md": "Koffi, Aïcha, Mariam\n"}, "Page de l'équipe"),
]


def _fast_import(repo, root, name, commits, start_from_existing):
    """Crée des commits en une seule commande (git fast-import) et renvoie {numéro: hash}.

    Si `start_from_existing` est vrai, le premier commit de chaque branche part du bout
    actuel de `main` dans le dépôt. Les dates fixes donnent les mêmes hash à chaque fois.
    """
    stream = b""
    started = set()
    for number, branch, who, files, message in commits:
        when = int(datetime(2026, 12, number, 9, tzinfo=UTC).timestamp())
        stream += f"commit refs/heads/{branch}\nmark :{number}\n".encode()
        stream += f"author {who} {when} +0000\ncommitter {who} {when} +0000\n".encode()
        stream += _data(message)
        if start_from_existing and branch not in started:
            stream += b"from refs/heads/main^0\n"
        started.add(branch)
        for filename, content in files.items():
            stream += f"M 100644 inline {filename}\n".encode() + _data(content)
        stream += b"\n"
    marks = root / f"marques-{name}.txt"
    _git(repo, "fast-import", "--quiet", f"--export-marks={marks}", stdin=stream)
    hashes = {}
    for line in marks.read_text(encoding="utf-8").splitlines():
        mark, commit = line.split()
        hashes[int(mark[1:])] = commit
    return hashes


def _build_scene(root):
    """Le site de la coopérative de Kara, sur trois dépôts.

    - github/koffi.git : le dépôt nu de Koffi (commits 1, 2, puis 5, 6, 7 après le fork) ;
    - github/aicha.git : le fork d'Aïcha, cloné (--bare) quand Koffi n'avait que 1 et 2 ;
    - pc/site-karite : le clone du fork, avec les branches page-contact et tarifs-2027
      (chacune un commit au-dessus de 2). HEAD est laissé sur page-contact.
    Renvoie un dictionnaire de hash : old (commit 2), new (commit 7), contact, tarifs.
    """
    github = root / "github"
    github.mkdir()
    koffi = github / "koffi.git"
    _git(github, "init", "-q", "--bare", "-b", "main", str(koffi))
    before = _fast_import(koffi, root, "koffi-1", KOFFI_BEFORE_FORK, False)

    fork = github / "aicha.git"
    _git(github, "clone", "-q", "--bare", str(koffi), str(fork))
    pc = root / "pc"
    pc.mkdir()
    clone = pc / "site-karite"
    _git(pc, "clone", "-q", str(fork), str(clone))
    _git(clone, "config", "--local", "user.name", "Aïcha Diallo")
    _git(clone, "config", "--local", "user.email", "aicha@example.com")
    branches = _fast_import(clone, root, "aicha", AICHA_BRANCHES, True)
    _git(clone, "switch", "-q", "page-contact")

    after = _fast_import(koffi, root, "koffi-2", KOFFI_AFTER_FORK, True)
    return {"old": before[2], "new": after[7], "contact": branches[3], "tarifs": branches[4]}


@pytest.fixture(scope="session")
def template(tmp_path_factory):
    """Construit la scène une seule fois : chaque test en reçoit une copie neuve.

    Une commande Git peut prendre un dixième de seconde sur certains PC :
    copier trois petits dossiers est bien plus rapide que de tout refaire.
    """
    root = tmp_path_factory.mktemp("modele")
    with pytest.MonkeyPatch.context() as mp:
        _isolate(mp, root)
        return root, _build_scene(root)


@pytest.fixture
def scene(tmp_path, template):
    """Copie neuve de la scène : (dossier du clone, chemin de Koffi, chemin du fork, hash)."""
    root, hashes = template
    copy = tmp_path / "scene"
    for part in ("github", "pc"):
        shutil.copytree(root / part, copy / part)
    clone = copy / "pc" / "site-karite"
    # L'URL de origin désigne le fork du modèle : on la fait pointer vers le fork copié.
    config = clone / ".git" / "config"
    text = config.read_text(encoding="utf-8")
    config.write_text(text.replace(str(root / "github"), str(copy / "github")), encoding="utf-8")
    return clone, copy / "github" / "koffi.git", copy / "github" / "aicha.git", hashes


def _state(clone, fork):
    """L'état du clone et du fork : bouts de main, origin/main, HEAD et branche courante."""
    main, origin_main, head, branch = _git(
        clone, "rev-parse", "main", "origin/main", "HEAD", "--abbrev-ref", "HEAD"
    ).splitlines()
    return {
        "fork": _git(fork, "rev-parse", "main"),
        "main": main,
        "origin_main": origin_main,
        "head": head,
        "branch": branch,
    }


def _assert_up_to_date(state, koffi_main):
    """Vérifie que main, origin/main et le main du fork sont tous au niveau de Koffi."""
    assert state["main"] == koffi_main, (
        f"Ton main local doit être sur {koffi_main[:7]}, le main de Koffi. "
        f"Il est sur {state['main'][:7]}. As-tu lancé git fetch upstream, "
        "puis git merge --ff-only upstream/main, depuis main ?"
    )
    assert state["fork"] == koffi_main, (
        f"Le main du fork (origin) doit être sur {koffi_main[:7]}. "
        f"Il est resté sur {state['fork'][:7]} : as-tu oublié git push origin main ? "
        "Pousse vers origin, le fork, et jamais vers upstream."
    )
    assert state["origin_main"] == koffi_main, (
        f"origin/main doit être sur {koffi_main[:7]} après le push. "
        f"Il est sur {state['origin_main'][:7]}."
    )


def _assert_untouched(state, scene_hashes, main, branch):
    """Vérifie qu'un refus n'a rien changé : main, HEAD, le fork et le dépôt de Koffi."""
    assert state["main"] == main, (
        f"Après le refus, main doit être resté sur {main[:7]}. Il est sur {state['main'][:7]}. "
        "Utilise git merge --ff-only : sans cette option, Git crée un merge commit."
    )
    assert state["fork"] == scene_hashes["old"], (
        f"Après le refus, le fork doit être resté sur {scene_hashes['old'][:7]}. "
        f"Il est sur {state['fork'][:7]} : rien ne doit être poussé quand main a ses commits."
    )
    assert state["origin_main"] == scene_hashes["old"], (
        f"origin/main ne doit pas bouger ({scene_hashes['old'][:7]}), "
        f"obtenu {state['origin_main'][:7]}."
    )
    assert state["branch"] == branch, (
        f"Après le refus, tu dois être revenu sur la branche {branch!r}. Obtenu : "
        f"{state['branch']!r}. Reviens sur la branche de départ dans un bloc finally."
    )


def _expect_value_error(why, *args):
    """Appelle sync_fork(*args) et vérifie qu'elle lève ValueError."""
    try:
        found = sync_fork(*args)
    except ValueError:
        return
    pytest.fail(
        f"Attendu : une ValueError, car {why}. "
        f"Ta fonction n'a levé aucune erreur et a renvoyé {found!r}."
    )


# ---------------------------------------------------------------------------
# Les mises à jour qui réussissent
# ---------------------------------------------------------------------------


def test_met_le_fork_a_jour_depuis_une_branche(scene):
    clone, koffi, fork, h = scene

    received = sync_fork(clone, str(koffi))

    assert received == 3, (
        f"Koffi a fait 3 commits depuis le fork : la fonction doit renvoyer 3. Obtenu : "
        f"{received!r}. Compte main..upstream/main après le fetch, mais avant la fusion."
    )
    state = _state(clone, fork)
    _assert_up_to_date(state, h["new"])
    merges = _git(clone, "rev-list", "--min-parents=2", "--count", "main")
    assert merges == "0", (
        f"main ne doit contenir aucun merge commit (commit à deux parents) : {merges} trouvé(s). "
        "Utilise git merge --ff-only."
    )
    url = _git(clone, "remote", "get-url", "upstream")
    assert url == str(koffi), (
        f"Le remote upstream doit pointer vers le dépôt de Koffi ({koffi}). Obtenu : {url!r}."
    )
    assert state["branch"] == "page-contact" and state["head"] == h["contact"], (
        "Tu étais sur page-contact : la fonction doit y revenir à la fin. "
        f"Obtenu : branche {state['branch']!r}, HEAD sur {state['head'][:7]}."
    )
    assert (clone / "contact.md").exists() and not (clone / "equipe.md").exists(), (
        "Le working tree doit de nouveau montrer page-contact (contact.md, sans equipe.md)."
    )


def test_upstream_deja_ajoute_mais_pas_recupere(scene):
    clone, koffi, fork, h = scene
    # Il y a deux semaines, Aïcha a ajouté upstream et l'a récupéré : upstream/main est ancien.
    _git(clone, "remote", "add", "upstream", str(koffi))
    _git(clone, "update-ref", "refs/remotes/upstream/main", h["old"])
    _git(clone, "switch", "-q", "main")

    received = sync_fork(clone, str(koffi))

    assert received == 3, (
        f"upstream/main datait d'avant les 3 commits de Koffi : attendu 3, obtenu {received!r}. "
        "Lance git fetch upstream à chaque appel, même si le remote existe déjà."
    )
    state = _state(clone, fork)
    _assert_up_to_date(state, h["new"])
    assert state["branch"] == "main", (
        f"Tu étais sur main : tu dois y rester. Obtenu : {state['branch']!r}."
    )


def test_deja_a_jour_sans_erreur(scene):
    clone, koffi, fork, h = scene
    # Koffi n'a rien poussé depuis le fork : main, le fork et Koffi sont au même commit.
    _git(koffi, "update-ref", "refs/heads/main", h["old"])

    received = sync_fork(clone, str(koffi))

    assert received == 0, (
        f"Koffi n'a aucun commit nouveau : attendu 0, obtenu {received!r}. "
        "Tout à jour n'est pas une erreur."
    )
    state = _state(clone, fork)
    _assert_up_to_date(state, h["old"])
    assert state["branch"] == "page-contact" and state["head"] == h["contact"], (
        "La fonction doit revenir sur page-contact, sans le changer. "
        f"Obtenu : branche {state['branch']!r}, HEAD sur {state['head'][:7]}."
    )


# ---------------------------------------------------------------------------
# Les refus : ValueError, et rien ne bouge
# ---------------------------------------------------------------------------


def test_main_a_diverge(scene):
    clone, koffi, fork, h = scene
    # Aïcha a fait le commit « Tarifs 2027 » directement sur main ; Koffi a avancé aussi.
    _git(clone, "branch", "-f", "main", h["tarifs"])
    _git(clone, "switch", "-q", "main")

    _expect_value_error(
        "main a le commit « Tarifs 2027 » et Koffi a 3 commits : un fast-forward est impossible",
        clone,
        str(koffi),
    )

    state = _state(clone, fork)
    _assert_untouched(state, h, h["tarifs"], "main")
    koffi_main = _git(koffi, "rev-parse", "main")
    assert koffi_main == h["new"], (
        f"Le main de Koffi doit rester sur {h['new'][:7]}, il est sur {koffi_main[:7]}. "
        "Ta fonction ne doit jamais pousser vers upstream."
    )
    assert not (clone / ".git" / "MERGE_HEAD").exists(), (
        "Une fusion est restée en cours (.git/MERGE_HEAD) : utilise git merge --ff-only."
    )


def test_main_en_avance_sans_nouveaute_de_koffi(scene):
    clone, koffi, fork, h = scene
    # Koffi n'a rien poussé depuis le fork ; main d'Aïcha a « Tarifs 2027 » en plus.
    _git(koffi, "update-ref", "refs/heads/main", h["old"])
    _git(clone, "branch", "-f", "main", h["tarifs"])

    _expect_value_error(
        "main a le commit « Tarifs 2027 », absent du dépôt de Koffi. Git ne refuse pas ce cas "
        "(« Already up to date ») : vérifie upstream/main..main après la fusion",
        clone,
        str(koffi),
    )

    state = _state(clone, fork)
    _assert_untouched(state, h, h["tarifs"], "page-contact")
    assert state["head"] == h["contact"], (
        f"HEAD doit être revenu sur page-contact ({h['contact'][:7]}), "
        f"il est sur {state['head'][:7]}."
    )


def test_upstream_avec_une_autre_url(scene):
    clone, koffi, fork, h = scene
    # Erreur d'Aïcha : elle a donné à upstream l'adresse de son propre fork.
    _git(clone, "remote", "add", "upstream", str(fork))

    _expect_value_error(
        "le remote upstream existe déjà avec une autre URL (celle du fork)", clone, str(koffi)
    )

    url = _git(clone, "remote", "get-url", "upstream")
    assert url == str(fork), (
        f"L'URL d'upstream ne doit pas être changée en silence : attendu {fork}, obtenu {url!r}. "
        "Lève ValueError et laisse Aïcha corriger elle-même."
    )
    fetched = _git(clone, "for-each-ref", "refs/remotes/upstream")
    assert fetched == "", (
        "Avec une mauvaise URL, la fonction doit refuser AVANT git fetch upstream. "
        f"Branches de suivi trouvées : {fetched!r}."
    )
    state = _state(clone, fork)
    _assert_untouched(state, h, h["old"], "page-contact")
