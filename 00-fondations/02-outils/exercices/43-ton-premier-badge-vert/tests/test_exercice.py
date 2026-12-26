"""Tests de l'exercice clé « Ton premier badge vert ».

Aucun test ne touche au réseau ni à GitHub. Le workflow est lu avec PyYAML et vérifié par sa
structure, jamais par son texte exact. Pour le clone, des dépôts nus locaux jouent GitHub :
la scène est construite une seule fois, puis copiée pour chaque test.
"""

import re
import shutil
import subprocess
from urllib.parse import parse_qs, urlsplit

import pytest
import yaml
from exercice import build_badge, build_workflow, find_missing

BRANCH = "mes-exercices"
WORKFLOW_PATH = ".github/workflows/mes-exercices.yml"
PATHS = [
    "00-fondations/02-outils/exercices/35-publier-son-depot",
    "00-fondations/01-python/exercices/03-moyenne-ventes",
    "00-fondations/02-outils/exercices/38-garder-son-fork-a-jour",
]


def _expect_value_error(why, function, *args):
    """Appelle function(*args) et vérifie qu'elle lève ValueError."""
    try:
        found = function(*args)
    except ValueError:
        return
    pytest.fail(
        f"Attendu : une ValueError, car {why}. "
        f"{function.__name__} n'a levé aucune erreur et a renvoyé {found!r}."
    )


# ---------------------------------------------------------------------------
# build_workflow
# ---------------------------------------------------------------------------


def _load(paths):
    """Lit le workflow comme du YAML et renvoie (workflow, events)."""
    text = build_workflow(list(paths))
    assert isinstance(text, str), f"build_workflow doit renvoyer un texte. Obtenu : {text!r}."
    try:
        workflow = yaml.safe_load(text)
    except yaml.YAMLError as error:
        pytest.fail(
            f"Ton texte n'est pas du YAML valide : {error}. "
            "Vérifie les retraits (des espaces, jamais de tabulation) et les deux-points."
        )
    assert isinstance(workflow, dict), (
        f"Le workflow doit avoir des clés comme name, on et jobs. Lu : {workflow!r}."
    )
    # PyYAML lit la clé « on » comme True (règle de YAML 1.1) : ce n'est pas une faute.
    return workflow, workflow.get(True, workflow.get("on"))


def _single_job(workflow):
    """Renvoie le seul job du workflow."""
    jobs = workflow.get("jobs")
    assert isinstance(jobs, dict) and len(jobs) == 1, (
        f"Le workflow doit avoir un seul job, sous jobs:. Lu : {jobs!r}."
    )
    job = next(iter(jobs.values()))
    assert isinstance(job, dict), f"Le job doit contenir runs-on et steps. Lu : {job!r}."
    return job


def _steps(workflow):
    """Renvoie la liste des steps du seul job."""
    steps = _single_job(workflow).get("steps")
    assert isinstance(steps, list) and all(isinstance(step, dict) for step in steps), (
        f"steps doit être une liste : un tiret par step. Lu : {steps!r}."
    )
    return steps


def test_workflow_se_lance_au_push_sur_mes_exercices():
    workflow, events = _load(PATHS)
    assert workflow.get("name") == "Mes exercices", (
        f"name doit valoir « Mes exercices ». Lu : {workflow.get('name')!r}."
    )
    assert isinstance(events, dict) and list(events) == ["push"], (
        f"Le seul event attendu est push, sans pull_request. Lu sous on: : {events!r}."
    )
    assert isinstance(events["push"], dict), (
        "push doit être limité à une branche avec branches:. Sans ce filtre, le workflow se "
        "lance pour toutes les branches."
    )
    assert events["push"].get("branches") in ([BRANCH], BRANCH), (
        f"Le push doit être limité à la branche {BRANCH}, et à elle seule. "
        f"Lu : {events['push']!r}. Écris branches: [{BRANCH}] sous push:."
    )


def test_workflow_machine_et_droits():
    workflow, _ = _load(PATHS)
    job = _single_job(workflow)
    assert job.get("runs-on") == "ubuntu-latest", (
        f"runs-on doit valoir ubuntu-latest. Lu : {job.get('runs-on')!r}."
    )
    permissions = job.get("permissions", workflow.get("permissions"))
    assert permissions == {"contents": "read"}, (
        f"permissions doit donner contents: read, et rien d'autre. Lu : {permissions!r}."
    )


def test_workflow_prepare_la_machine_dans_l_ordre():
    workflow, _ = _load(PATHS)
    steps = _steps(workflow)
    assert len(steps) == 3 + len(PATHS), (
        f"Pour {len(PATHS)} exercices, il faut {3 + len(PATHS)} steps : checkout, setup-python, "
        f"l'installation, puis un step par exercice. Lu : {len(steps)} step(s)."
    )
    checkout, python, install = steps[:3]
    assert re.fullmatch(r"actions/checkout@v\d+", str(checkout.get("uses"))), (
        "Le premier step doit utiliser actions/checkout avec sa version, par exemple "
        f"actions/checkout@v7 : sans lui, la machine n'a pas tes fichiers. Lu : {checkout!r}."
    )
    assert re.fullmatch(r"actions/setup-python@v\d+", str(python.get("uses"))), (
        "Le deuxième step doit utiliser actions/setup-python avec sa version, par exemple "
        f"actions/setup-python@v7. Lu : {python!r}."
    )
    version = (python.get("with") or {}).get("python-version")
    assert version == "3.14", (
        f'python-version doit valoir "3.14", avec des guillemets. Lu : {version!r} '
        f"({type(version).__name__}). Sans guillemets, YAML lit un nombre."
    )
    command = str(install.get("run"))
    assert "pip install" in command and "-r outils/requirements.txt" in command, (
        "Le troisième step doit installer les packages de outils/requirements.txt avec pip, "
        f"avant de lancer check.py. Lu : {install!r}."
    )


@pytest.mark.parametrize("paths", [PATHS, PATHS[1:2], [PATHS[2], PATHS[0]]])
def test_workflow_un_step_par_exercice(paths):
    workflow, _ = _load(paths)
    steps = _steps(workflow)[3:]
    commands = [str(step.get("run")).strip() for step in steps]
    expected = [f"python outils/check.py {path}" for path in paths]
    assert commands == expected, (
        "Après l'installation, il faut un step par exercice, dans l'ordre de la liste, avec "
        f"exactement cette commande.\nAttendu : {expected}\nObtenu : {commands}"
    )
    for step in steps:
        assert "continue-on-error" not in step and "if" not in step, (
            f"Un exercice raté doit rendre le job rouge : retire if et continue-on-error. {step!r}"
        )


def test_workflow_liste_vide():
    _expect_value_error(
        "sans exercice, un badge vert ne prouverait rien", build_workflow, []
    )


@pytest.mark.parametrize(
    "path",
    [
        "",
        "/home/awa/projets/ai-engineering/00-fondations/01-python/exercices/03-moyenne-ventes",
        "~/projets/ai-engineering/templates/exercice",
        "00-fondations/mes notes",
        "templates\\exercice",
        "templates/exercice && true",
        "templates/exercice\n",
    ],
)
def test_workflow_chemin_refuse(path):
    # Le mauvais chemin est placé après un bon : chaque chemin de la liste doit être vérifié.
    _expect_value_error(
        f"{path!r} n'est pas un chemin simple depuis la racine du dépôt",
        build_workflow,
        [PATHS[0], path],
    )


# ---------------------------------------------------------------------------
# build_badge
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    ("account", "repo"),
    [("fatou-kaolack-exemple", "ai-engineering"), ("Moussa-Segou-Exemple", "formation-ia")],
)
def test_badge(account, repo):
    text = build_badge(account, repo)
    match = re.fullmatch(r"!\[([^\]]+)\]\((\S+)\)", str(text))
    assert match, (
        "Le badge doit être une image Markdown, ![texte alternatif](adresse), sans rien autour. "
        f"Obtenu : {text!r}."
    )
    url = urlsplit(match[2])
    path = f"/{account}/{repo}/actions/workflows/mes-exercices.yml/badge.svg"
    assert (url.scheme, url.netloc, url.path) == ("https", "github.com", path), (
        f"Adresse attendue avant le « ? » : https://github.com{path}. Obtenu : {match[2]!r}. "
        "On met le nom du fichier du workflow, pas la valeur de name."
    )
    assert parse_qs(url.query) == {"branch": [BRANCH]}, (
        f"L'adresse doit finir par ?branch={BRANCH} : sinon, le badge montre d'abord l'état de "
        f"main. Obtenu : {url.query!r}."
    )


@pytest.mark.parametrize(
    ("account", "repo", "why"),
    [
        ("", "ai-engineering", "le compte est vide"),
        ("fatou-kaolack-exemple", "", "le dépôt est vide"),
        ("DelRoos", "ai-engineering", "DelRoos est le compte du dépôt d'origine"),
        ("delroos", "ai-engineering", "GitHub ne distingue pas les majuscules dans un compte"),
    ],
)
def test_badge_refuse(account, repo, why):
    _expect_value_error(why, build_badge, account, repo)


# ---------------------------------------------------------------------------
# find_missing : la scène
# ---------------------------------------------------------------------------


def _isolate(monkeypatch, folder):
    """Isole Git de la configuration de la machine : aucun éditeur, aucune saisie, aucun SSH."""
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


def _git(repo, *args, stdin=None):
    """Lance une commande Git dans `repo` et renvoie sa sortie (erreur si Git échoue)."""
    result = subprocess.run(["git", *args], cwd=repo, capture_output=True, input=stdin, check=True)
    return result.stdout.decode("utf-8").strip()


def _commit(branch, number, message, filename, parent):
    """Un commit pour git fast-import, daté et signé toujours pareil."""
    who = f"Aïcha Diallo <aicha@example.com> {1798000000 + number} +0000"
    size = len(message.encode("utf-8"))
    return (
        f"commit refs/heads/{branch}\nmark :{number}\nauthor {who}\ncommitter {who}\n"
        f"data {size}\n{message}\n{parent}M 100644 inline {filename}\ndata 6\nessai\n\n"
    )


@pytest.fixture(scope="session")
def template(tmp_path_factory):
    """Construit une seule fois un clone prêt : fork, upstream, workflow et push.

    - github/origine.git : le dépôt d'origine, avec un commit sur main ;
    - github/fork.git : le fork d'Aïcha (git clone --bare), qui a reçu mes-exercices ;
    - pc/formation : son clone, resté sur main. mes-exercices a deux commits : « avant », sans
      le workflow, puis « apres », avec lui.
    """
    root = tmp_path_factory.mktemp("modele")
    with pytest.MonkeyPatch.context() as mp:
        _isolate(mp, root)
        github = root / "github"
        github.mkdir()
        original = github / "origine.git"
        fork = github / "fork.git"
        clone = root / "pc" / "formation"
        _git(root, "init", "-q", "--bare", "-b", "main", str(original))
        first = _commit("main", 1, "Formation", "README.md", "")
        _git(original, "fast-import", "--quiet", stdin=first.encode("utf-8"))
        _git(root, "clone", "-q", "--bare", str(original), str(fork))
        _git(root, "clone", "-q", str(fork), str(clone))
        _git(clone, "remote", "add", "upstream", str(original))
        work = _commit(BRANCH, 2, "Mes exercices", "exercice.py", "from refs/heads/main^0\n")
        work += _commit(BRANCH, 3, "Workflow de mes exercices", WORKFLOW_PATH, "")
        _git(clone, "fast-import", "--quiet", stdin=work.encode("utf-8"))
        _git(clone, "push", "-q", "-u", "origin", BRANCH)
        before, after = _git(clone, "rev-parse", f"{BRANCH}~1", BRANCH).splitlines()
    return root, {"avant": before, "apres": after}


@pytest.fixture
def scene(tmp_path, template):
    """Copie neuve de la scène : (clone, adresse du fork, adresse de l'original, hash)."""
    root, hashes = template
    copy = tmp_path / "scene"
    shutil.copytree(root / "pc", copy / "pc")
    clone = copy / "pc" / "formation"
    github = root / "github"
    return clone, str(github / "fork.git"), str(github / "origine.git"), hashes


def _set_config(clone, old, new):
    """Remplace un texte dans .git/config, et vérifie qu'il s'y trouvait."""
    config = clone / ".git" / "config"
    text = config.read_text(encoding="utf-8")
    assert old in text, f"Scène de test cassée : {old!r} absent de .git/config."
    config.write_text(text.replace(old, new), encoding="utf-8")


def _snapshot(clone):
    """Les remotes et les branches du clone, lus directement dans les fichiers de .git."""
    git_dir = clone / ".git"
    files = [git_dir / "config", git_dir / "HEAD", git_dir / "packed-refs"]
    files += (git_dir / "refs").rglob("*")
    return {str(file): file.read_bytes() for file in files if file.is_file()}


def _check(clone, fork, original, expected, why):
    """Vérifie la liste renvoyée, et que la fonction n'a rien changé dans le clone."""
    before = _snapshot(clone)
    found = find_missing(clone, fork, original)
    assert found == expected, f"{why} Attendu : {expected}. Obtenu : {found!r}."
    assert _snapshot(clone) == before, (
        "find_missing doit seulement regarder. Elle a changé les remotes ou les branches du clone."
    )


# ---------------------------------------------------------------------------
# find_missing : les cas
# ---------------------------------------------------------------------------


def test_clone_pret(scene):
    clone, fork, original, _ = scene
    assert not (clone / WORKFLOW_PATH).exists(), "Scène de test cassée : HEAD doit être sur main."
    _check(
        clone, fork, original, [],
        "Tout est prêt. Le clone est sur main, mais le workflow est bien dans mes-exercices : "
        "regarde le dernier commit de cette branche, pas les fichiers du dossier.",
    )


def test_clone_du_module_0_0(scene):
    clone, fork, original, _ = scene
    # Le clone d'origine, sans rien de plus : origin désigne le dépôt de la formation.
    _git(clone, "remote", "remove", "upstream")
    _git(clone, "branch", "-q", "-D", BRANCH)
    _git(clone, "update-ref", "-d", f"refs/remotes/origin/{BRANCH}")
    _set_config(clone, fork, original)
    _check(
        clone, fork, original, ["origin", "upstream", "branche", "workflow", "push"],
        "origin désigne encore le dépôt d'origine, et rien d'autre n'est fait.",
    )


def test_origin_et_upstream_inverses(scene):
    clone, fork, original, _ = scene
    _set_config(clone, fork, "ADRESSE")
    _set_config(clone, original, fork)
    _set_config(clone, "ADRESSE", original)
    _check(
        clone, fork, original, ["origin", "upstream"],
        "origin et upstream existent, mais leurs adresses sont échangées. Compare les adresses.",
    )


def test_remote_origin_absent(scene):
    clone, fork, original, _ = scene
    _git(clone, "remote", "rename", "origin", "fork")
    _check(
        clone, fork, original, ["origin", "push"],
        "Le fork s'appelle « fork », pas origin : origin et origin/mes-exercices n'existent pas.",
    )


def test_adresses_ssh_et_https(scene):
    clone, fork, original, _ = scene
    # Aucune connexion : la fonction lit seulement les adresses.
    _set_config(clone, fork, "git@github.com:Fatou-Kaolack-Exemple/ai-engineering.git")
    _set_config(clone, original, "https://github.com/DelRoos/ai-engineering")
    _check(
        clone,
        "https://github.com/fatou-kaolack-exemple/ai-engineering/",
        "https://github.com/DelRoos/ai-engineering.git",
        [],
        "Ces adresses SSH et HTTPS désignent les mêmes dépôts : compare-les avec _simplify_url.",
    )


def test_workflow_pas_encore_dans_un_commit(scene):
    clone, fork, original, hashes = scene
    # La branche n'a que ses exercices. Le fichier existe et il est dans la staging area.
    _git(clone, "update-ref", f"refs/heads/{BRANCH}", hashes["avant"])
    _git(clone, "update-ref", f"refs/remotes/origin/{BRANCH}", hashes["avant"])
    _git(clone, "switch", "-q", BRANCH)
    file = clone / WORKFLOW_PATH
    file.parent.mkdir(parents=True)
    file.write_text("name: Mes exercices\n", encoding="utf-8")
    _git(clone, "add", WORKFLOW_PATH)
    _check(
        clone, fork, original, ["workflow"],
        "Le fichier du workflow existe, mais aucun commit ne le contient : GitHub ne le recevrait "
        "pas.",
    )


def test_commit_pas_encore_pousse(scene):
    clone, fork, original, hashes = scene
    _git(clone, "update-ref", f"refs/remotes/origin/{BRANCH}", hashes["avant"])
    _check(
        clone, fork, original, ["push"],
        "mes-exercices a un commit de plus que origin/mes-exercices : il manque un push.",
    )


def test_branche_jamais_poussee(scene):
    clone, fork, original, _ = scene
    _git(clone, "update-ref", "-d", f"refs/remotes/origin/{BRANCH}")
    _check(
        clone, fork, original, ["push"],
        "origin/mes-exercices n'existe pas : la branche n'a jamais été poussée.",
    )


def test_fork_identique_a_l_original(scene):
    clone, _, original, _ = scene
    _set_config(clone, scene[1], original)
    _expect_value_error(
        "l'adresse donnée pour le fork est celle du dépôt d'origine",
        find_missing, clone, original.removesuffix(".git"), original,
    )


def test_dossier_qui_n_est_pas_la_racine(scene):
    clone, fork, original, _ = scene
    folder = clone / "00-fondations"
    folder.mkdir()
    _expect_value_error(
        "ce dossier est dans un dépôt, mais il ne contient pas .git : ce n'est pas la racine",
        find_missing, folder, fork, original,
    )


def test_erreur_de_git_non_cachee(tmp_path):
    # Le dossier .git est vide : ce n'est pas un vrai dépôt, et Git refuse toute commande.
    broken = tmp_path / "casse"
    (broken / ".git").mkdir(parents=True)
    _expect_value_error(
        "Git ne reconnaît pas ce dépôt : laisse remonter l'erreur de _run_git",
        find_missing, broken, "fork.git", "origine.git",
    )
