"""Tests de l'exercice « Publier son dépôt : URL SSH et premier push ».

Aucun test ne touche GitHub ni le réseau. Le « dépôt GitHub » est un dépôt nu
(git init --bare) d'un dossier temporaire : son URL est simplement son chemin.
Les scènes sont construites une seule fois, puis copiées pour chaque test.
Les tests vérifient l'état des dépôts (remotes, branches, hash), jamais le texte de Git.
"""

import shutil
import subprocess
from datetime import UTC, datetime

import pytest
from exercice import https_to_ssh, publish_repo


def _isolate(monkeypatch, folder):
    """Isole Git de la machine : aucun éditeur, aucune saisie, aucune connexion SSH."""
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
# 1. https_to_ssh : du pur Python, sans Git
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("url", "expected"),
    [
        ("https://github.com/aicha-diallo/kara-boutique",
         "git@github.com:aicha-diallo/kara-boutique.git"),
        ("https://github.com/aicha-diallo/kara-boutique.git",
         "git@github.com:aicha-diallo/kara-boutique.git"),
        ("https://github.com/aicha-diallo/kara-boutique/",
         "git@github.com:aicha-diallo/kara-boutique.git"),
        ("https://github.com/aicha-diallo/kara-boutique.git/",
         "git@github.com:aicha-diallo/kara-boutique.git"),
        ("https://github.com/cooperative-kara/prix_du_karite",
         "git@github.com:cooperative-kara/prix_du_karite.git"),
        ("https://github.com/koffi2026/kara.github.io",
         "git@github.com:koffi2026/kara.github.io.git"),
        ("https://github.com/Mensah-K/Site.Karite_v2.git",
         "git@github.com:Mensah-K/Site.Karite_v2.git"),
    ],
)
def test_https_devient_ssh(url, expected):
    found = https_to_ssh(url)
    assert found == expected, (
        f"Pour {url!r}, attendu {expected!r}, obtenu {found!r}. "
        "Retire seulement le / final puis le .git final, garde les majuscules, "
        "les points et les tirets du nom, et ajoute .git une seule fois à la fin."
    )


@pytest.mark.parametrize(
    ("url", "why"),
    [
        ("http://github.com/aicha-diallo/kara-boutique", "elle commence par http://, pas https://"),
        ("https://gitlab.com/aicha-diallo/kara-boutique", "l'hôte est gitlab.com, pas github.com"),
        ("https://github.com.example.org/aicha-diallo/kara-boutique",
         "l'hôte est github.com.example.org : il ressemble à github.com, mais ce n'est pas lui"),
        ("git@github.com:aicha-diallo/kara-boutique.git", "elle est déjà en SSH"),
        ("https://github.com/aicha-diallo", "le nom du dépôt manque"),
        ("https://github.com/aicha-diallo/", "le nom du dépôt manque"),
        ("https://github.com//kara-boutique", "le nom du compte est vide"),
        ("https://github.com/", "le compte et le dépôt manquent"),
        ("https://github.com/aicha-diallo/.git", "il ne reste rien du nom du dépôt sans .git"),
        ("https://github.com/aicha-diallo/kara-boutique/tree/main",
         "il y a plus de deux parties après github.com/"),
        ("https://github.com/aicha-diallo/kara boutique", "le nom contient une espace"),
        ("https://github.com/aicha-diallo/kara-boutique?tab=readme", "le nom contient ? et ="),
        ("https://github.com/aicha-diallo/karité", "le nom contient une lettre accentuée"),
        ("", "le texte est vide"),
    ],
)
def test_url_refusee(url, why):
    try:
        found = https_to_ssh(url)
    except ValueError:
        return
    pytest.fail(
        f"Pour {url!r}, attendu : une ValueError, car {why}. "
        f"Ta fonction n'a levé aucune erreur et a renvoyé {found!r}."
    )


# ---------------------------------------------------------------------------
# 2. publish_repo : la scène, construite une fois
# ---------------------------------------------------------------------------


def _git(repo, *args, stdin=None):
    """Lance une commande Git dans `repo` et renvoie sa sortie (erreur si Git échoue)."""
    result = subprocess.run(["git", *args], cwd=repo, capture_output=True, input=stdin, check=True)
    return result.stdout.decode("utf-8").strip()


def _data(text):
    """Un bloc « data » de git fast-import : la taille en octets, puis le texte."""
    raw = text.encode("utf-8")
    return b"data %d\n" % len(raw) + raw + b"\n"


def _commit(branch, number, message, files, parent=None):
    """Un commit pour git fast-import, daté du `number` décembre 2026."""
    when = int(datetime(2026, 12, number, 9, tzinfo=UTC).timestamp())
    who = f"Aïcha Diallo <aicha@example.com> {when} +0000"
    stream = f"commit refs/heads/{branch}\nmark :{number}\n".encode()
    stream += f"author {who}\ncommitter {who}\n".encode() + _data(message)
    if parent is not None:
        stream += f"from :{parent}\n".encode()
    for name, content in files.items():
        stream += f"M 100644 inline {name}\n".encode() + _data(content)
    return stream + b"\n"


def _build_scene(root):
    """Le dépôt local d'Aïcha et deux « dépôts GitHub » (dépôts nus).

    kara-boutique : 3 commits sur main, puis la branche page-prix (1 commit) ; HEAD sur main.
    github-vide.git : dépôt nu vide, comme un dépôt créé sur GitHub sans README.
    github-readme.git : dépôt nu qui a déjà son propre commit (créé avec un README).
    """
    repo = root / "kara-boutique"
    repo.mkdir()
    _git(repo, "init", "-q", "-b", "main")
    _git(repo, "config", "--local", "user.name", "Aïcha Diallo")
    _git(repo, "config", "--local", "user.email", "aicha@example.com")
    stream = _commit("main", 1, "Boutique de la coopérative", {
        "README.md": "# Boutique de la coopérative de Kara\n",
        "catalogue.md": "Beurre de karité : 2 800 FCFA/kg\n",
    })
    stream += _commit("main", 2, "Horaires de la boutique", {"horaires.md": "Lundi à samedi\n"})
    stream += _commit("main", 3, "Page contact", {"contact.md": "Boutique de Kara, Tomdè\n"})
    stream += _commit("page-prix", 4, "Prix de gros", {"prix.md": "Gros : 2 500 FCFA/kg\n"}, 3)
    _git(repo, "fast-import", "--quiet", stdin=stream)
    # Remplit le working tree, vide après fast-import (dépôt temporaire du test).
    _git(repo, "checkout", "-q", "-f", "main")
    main_tip = _git(repo, "rev-parse", "main")

    empty = root / "github-vide.git"
    _git(root, "init", "-q", "--bare", "-b", "main", str(empty))

    with_readme = root / "github-readme.git"
    _git(root, "init", "-q", "--bare", "-b", "main", str(with_readme))
    readme = _commit("main", 20, "Initial commit", {"README.md": "# kara-boutique\n"})
    _git(with_readme, "fast-import", "--quiet", stdin=readme)
    readme_tip = _git(with_readme, "rev-parse", "main")

    # Les dépôts nus ne font pas de ménage automatique après chaque push : un processus de moins.
    for config in (empty / "config", with_readme / "config"):
        with config.open("a", encoding="utf-8") as file:
            file.write("[receive]\n\tautogc = false\n")

    return {"repo": repo, "empty": empty, "readme": with_readme,
            "main": main_tip, "readme_tip": readme_tip}


@pytest.fixture(scope="session")
def template(tmp_path_factory):
    """Construit la scène une seule fois : chaque test en reçoit une copie neuve.

    Une commande Git peut prendre un dixième de seconde sur certains PC :
    copier un dossier est bien plus rapide que de tout refaire.
    """
    root = tmp_path_factory.mktemp("modele")
    with pytest.MonkeyPatch.context() as mp:
        _isolate(mp, root)
        return _build_scene(root)


@pytest.fixture
def scene(tmp_path, template):
    """Copie neuve de la scène, dans le dossier temporaire du test."""

    def copy(key, name=None):
        source = template[key]
        return shutil.copytree(source, tmp_path / (name or source.name))

    return copy


def _remotes(repo):
    """Les remotes du dépôt : {nom: URL}, lus dans sa configuration."""
    result = subprocess.run(
        ["git", "config", "--local", "--get-regexp", r"^remote\..*\.url$"],
        cwd=repo, capture_output=True, text=True, check=False,
    )
    found = {}
    for line in result.stdout.splitlines():
        key, url = line.split(" ", 1)
        found[key.removeprefix("remote.").removesuffix(".url")] = url
    return found


def _upstream(repo):
    """La branche amont de main (« origin/main »), ou None si main n'en a pas."""
    result = subprocess.run(
        ["git", "rev-parse", "--abbrev-ref", "main@{upstream}"],
        cwd=repo, capture_output=True, text=True, check=False,
    )
    return result.stdout.strip() if result.returncode == 0 else None


def _branches(bare):
    """Les branches d'un dépôt nu : {nom: hash}."""
    lines = _git(bare, "for-each-ref", "--format=%(refname:short) %(objectname)", "refs/heads")
    return dict(line.split() for line in lines.splitlines())


def _assert_published(repo, bare, tip, returned, other_remotes=None):
    """Vérifie un push réussi : origin, la branche amont et main sur le dépôt nu."""
    url = str(bare)
    assert returned == url, (
        f"La fonction doit renvoyer l'URL utilisée, {url!r}. Elle a renvoyé {returned!r}."
    )
    expected = {**(other_remotes or {}), "origin": url}
    remotes = _remotes(repo)
    assert remotes == expected, (
        f"Remotes attendus : {expected}. Obtenu : {remotes}. "
        "Le remote doit s'appeler exactement origin, avec l'URL reçue."
    )
    branches = _branches(bare)
    assert branches == {"main": tip}, (
        f"Le dépôt GitHub doit contenir seulement main, sur {tip[:7]}. "
        f"Il contient : { {name: h[:7] for name, h in branches.items()} }. "
        "Pousse la branche main, et elle seule : git push -u origin main."
    )
    upstream = _upstream(repo)
    assert upstream == "origin/main", (
        f"La branche amont de main doit être origin/main. Obtenu : {upstream!r} "
        "(None = aucune branche amont). As-tu oublié l'option -u de git push ?"
    )


def _expect_value_error(why, *args):
    """Appelle publish_repo(*args) et vérifie qu'elle lève ValueError."""
    try:
        found = publish_repo(*args)
    except ValueError:
        return
    pytest.fail(
        f"Attendu : une ValueError, car {why}. "
        f"Ta fonction n'a levé aucune erreur et a renvoyé {found!r}."
    )


# ---------------------------------------------------------------------------
# 3. publish_repo : les publications réussies
# ---------------------------------------------------------------------------


def test_premier_push_vers_un_depot_vide(scene, template):
    repo, bare = scene("repo"), scene("empty")

    returned = publish_repo(repo, str(bare))

    _assert_published(repo, bare, template["main"], returned)


def test_publie_main_meme_depuis_une_autre_branche(scene, template):
    repo, bare = scene("repo"), scene("empty")
    _git(repo, "checkout", "-q", "page-prix")

    returned = publish_repo(str(repo), str(bare))

    _assert_published(repo, bare, template["main"], returned)
    current = _git(repo, "branch", "--show-current")
    assert current == "page-prix", (
        f"La fonction ne doit pas changer de branche : Aïcha était sur page-prix, "
        f"elle est maintenant sur {current!r}. git push -u origin main suffit."
    )


def test_un_autre_remote_ne_gene_pas(scene, template):
    repo, bare, other = scene("repo"), scene("empty"), scene("empty", "upstream.git")
    _git(repo, "remote", "add", "upstream", str(other))

    returned = publish_repo(repo, str(bare))

    _assert_published(repo, bare, template["main"], returned, {"upstream": str(other)})
    assert _branches(other) == {}, (
        "Le remote upstream ne doit rien recevoir : on pousse seulement vers origin."
    )


def test_origin_deja_la_avec_la_meme_url(scene, template):
    repo, bare = scene("repo"), scene("empty")
    _git(repo, "remote", "add", "origin", str(bare))

    returned = publish_repo(repo, str(bare))

    _assert_published(repo, bare, template["main"], returned)


# ---------------------------------------------------------------------------
# 4. publish_repo : les refus
# ---------------------------------------------------------------------------


def test_origin_avec_une_autre_url(scene):
    repo, bare, other = scene("repo"), scene("empty"), scene("empty", "github-autre.git")
    _git(repo, "remote", "add", "origin", str(other))

    _expect_value_error(
        "origin existe déjà avec une autre URL", repo, str(bare)
    )

    remotes = _remotes(repo)
    assert remotes == {"origin": str(other)}, (
        f"Le remote origin ne doit pas changer : attendu {other.name}, obtenu {remotes}. "
        "Compare son URL avec celle reçue, et refuse avant de toucher à quoi que ce soit."
    )
    assert _branches(bare) == {} and _branches(other) == {}, (
        "Rien ne doit être poussé quand l'URL d'origin ne correspond pas."
    )
    assert _upstream(repo) is None, "main ne doit pas recevoir de branche amont."


def test_push_refuse_par_git(scene, template):
    repo, bare = scene("repo"), scene("readme")

    _expect_value_error(
        "le dépôt GitHub a un commit (« Initial commit ») que le dépôt local n'a pas : "
        "Git refuse le push",
        repo, str(bare),
    )

    branches = _branches(bare)
    assert branches == {"main": template["readme_tip"]}, (
        "Le dépôt GitHub doit garder son propre commit. Obtenu : "
        f"{ {name: h[:7] for name, h in branches.items()} }. N'utilise jamais --force."
    )
    tip = _git(repo, "rev-parse", "main")
    assert tip == template["main"], "La branche main locale ne doit pas bouger."
    assert _upstream(repo) is None, "Après un push refusé, main n'a pas de branche amont."


def test_depot_sans_commit(scene, tmp_path):
    bare = scene("empty")
    repo = tmp_path / "kara-neuf"
    repo.mkdir()
    _git(repo, "init", "-q", "-b", "main")

    _expect_value_error("le dépôt n'a encore aucun commit : main n'existe pas", repo, str(bare))

    remotes = _remotes(repo)
    assert remotes == {}, (
        f"Sans commit, refuse AVANT d'ajouter origin. Remotes trouvés : {remotes}. "
        "Vérifie d'abord que la branche main existe."
    )
    assert _branches(bare) == {}, "Le dépôt GitHub doit rester vide."
