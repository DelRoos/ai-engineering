"""Tests de l'exercice « Lire un workflow et construire son badge »."""

import pytest
from exercice import build_badge, summarize_workflow

ONE_JOB = """\
name: Contrôler les tarifs
on: push

jobs:
  tarifs:
    runs-on: ubuntu-latest
    steps:
      - name: Récupérer le dépôt
        uses: actions/checkout@v7
      - name: Chercher le prix du savon
        run: grep "900 FCFA" catalogue.md
      - name: Afficher les horaires
        run: cat horaires.md
"""

# Trois jobs, dans un ordre qui n'est pas l'ordre alphabétique.
THREE_JOBS = """\
name: Contrôles du site de Sokodé
on: [pull_request, push]

jobs:
  textes:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - run: cat contact.md
      - uses: cooperative-exemple/controle-prix@v2.1.0
      - run: cat livraison.md
  images:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - uses: actions/setup-python@v7
        with:
          python-version: "3.14"
  bilan:
    runs-on: ubuntu-latest
    steps:
      - run: echo "Contrôles terminés"
"""


def _summary(text, key):
    """Appelle summarize_workflow et renvoie la valeur d'une des trois clés."""
    result = summarize_workflow(text)
    assert isinstance(result, dict), (
        f"summarize_workflow doit renvoyer un dictionnaire, pas {type(result).__name__}."
    )
    assert set(result) == {"events", "jobs", "actions"}, (
        "Le dictionnaire doit avoir exactement les clés 'events', 'jobs' et 'actions'. "
        f"Clés obtenues : {list(result)!r}."
    )
    return result[key]


def _workflow_on(on_lines):
    """Construit un petit workflow avec la partie « on » donnée."""
    return ONE_JOB.replace("on: push\n", on_lines)


# ---------------------------------------------------------------------------
# summarize_workflow : les events
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "on_lines, expected",
    [
        ("on: push\n", ["push"]),
        ("on: pull_request\n", ["pull_request"]),
        ("on: [pull_request, push]\n", ["pull_request", "push"]),
        ("on:\n  - push\n  - workflow_dispatch\n", ["push", "workflow_dispatch"]),
        ("on:\n  push:\n    branches: [main]\n", ["push"]),
        (
            "on:\n  push:\n    branches: [main, tarifs-2027]\n  pull_request:\n",
            ["push", "pull_request"],
        ),
    ],
    ids=["texte", "autre-texte", "liste", "liste-a-tirets", "cles", "deux-cles"],
)
def test_events(on_lines, expected):
    result = _summary(_workflow_on(on_lines), "events")
    assert result == expected, (
        f"Avec ce début de workflow :\n{on_lines}les events attendus sont {expected!r}, "
        f"obtenu {result!r}. La valeur de « on » peut être un texte, une liste ou un "
        "dictionnaire : regarde le tableau de l'énoncé."
    )


# ---------------------------------------------------------------------------
# summarize_workflow : les jobs
# ---------------------------------------------------------------------------


def test_un_job_et_ses_steps():
    result = _summary(ONE_JOB, "jobs")
    assert result == {"tarifs": 3}, (
        f"Ce workflow a un job, « tarifs », avec trois steps. Attendu {{'tarifs': 3}}, "
        f"obtenu {result!r}. Compte tous les steps : ceux avec « uses » et ceux avec « run »."
    )


def test_plusieurs_jobs():
    result = _summary(THREE_JOBS, "jobs")
    expected = {"textes": 4, "images": 2, "bilan": 1}
    assert result == expected, (
        f"Ce workflow a trois jobs. Attendu {expected!r}, obtenu {result!r}. "
        "Parcours tous les jobs, et compte les steps de chacun à part."
    )


# ---------------------------------------------------------------------------
# summarize_workflow : les actions
# ---------------------------------------------------------------------------


def test_une_action():
    result = _summary(ONE_JOB, "actions")
    assert result == [("actions/checkout", "v7")], (
        "Un seul step a la clé « uses ». Attendu [('actions/checkout', 'v7')], "
        f"obtenu {result!r}. Coupe la valeur au « @ » : le nom avant, la version après."
    )


def test_actions_de_tous_les_jobs_sans_doublon():
    result = _summary(THREE_JOBS, "actions")
    expected = [
        ("actions/checkout", "v7"),
        ("cooperative-exemple/controle-prix", "v2.1.0"),
        ("actions/setup-python", "v7"),
    ]
    assert result == expected, (
        f"Attendu {expected!r}, obtenu {result!r}. Garde l'ordre du fichier, regarde "
        "tous les jobs, et n'ajoute pas deux fois la même action avec la même version."
    )


def test_meme_action_avec_deux_versions():
    text = THREE_JOBS.replace("checkout@v7", "checkout@v6", 1)
    result = _summary(text, "actions")
    expected = [
        ("actions/checkout", "v6"),
        ("cooperative-exemple/controle-prix", "v2.1.0"),
        ("actions/checkout", "v7"),
        ("actions/setup-python", "v7"),
    ]
    assert result == expected, (
        "Le premier job utilise checkout@v6, le deuxième checkout@v7 : ce sont deux "
        f"couples différents. Attendu {expected!r}, obtenu {result!r}. "
        "Compare le couple entier (nom, version), pas seulement le nom."
    )


def test_action_sans_version():
    text = ONE_JOB.replace("actions/checkout@v7", "./outils/controle-photos")
    result = _summary(text, "actions")
    assert result == [("./outils/controle-photos", None)], (
        "Cette action est écrite sans « @ » : sa version est None, pas un texte vide. "
        f"Attendu [('./outils/controle-photos', None)], obtenu {result!r}."
    )


def test_uses_dans_une_commande_ou_un_commentaire():
    text = ONE_JOB.replace(
        "run: cat horaires.md",
        "run: 'echo \"uses: actions/cache@v4\"'\n      # uses: actions/stale@v9",
    )
    result = _summary(text, "actions")
    assert result == [("actions/checkout", "v7")], (
        "Le mot « uses » d'une commande ou d'un commentaire n'appelle aucune action. "
        f"Attendu [('actions/checkout', 'v7')], obtenu {result!r}. "
        "Cherche la clé « uses » de chaque step, pas le mot dans le texte."
    )


def test_aucune_action():
    text = ONE_JOB.replace("uses: actions/checkout@v7", "run: ls")
    result = _summary(text, "actions")
    assert result == [], (
        f"Aucun step n'a la clé « uses ». Attendu [], obtenu {result!r}."
    )


# ---------------------------------------------------------------------------
# summarize_workflow : les textes refusés
# ---------------------------------------------------------------------------

JOBS_PART = ONE_JOB.split("\n\n")[1]


@pytest.mark.parametrize(
    "text",
    [
        f"name: Contrôle\n{JOBS_PART}",
        f"name: Contrôle\non:\n{JOBS_PART}",
        "name: Contrôle\non: push\n",
        "name: Contrôle\non: push\njobs:\n",
        "",
        "Beurre de karité",
        "- on\n- jobs\n",
        ONE_JOB.replace("    runs-on", "\truns-on"),
    ],
    ids=[
        "sans-on",
        "on-vide",
        "sans-jobs",
        "jobs-vide",
        "texte-vide",
        "simple-phrase",
        "liste",
        "tabulation",
    ],
)
def test_texte_refuse(text):
    try:
        result = summarize_workflow(text)
    except ValueError:
        return
    pytest.fail(
        f"Ce texte n'est pas un workflow complet :\n{text}\n"
        f"ValueError attendue, obtenu {result!r}. Appelle load_workflow, puis vérifie "
        "que « on » et « jobs » existent et ne sont pas vides."
    )


# ---------------------------------------------------------------------------
# build_badge
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "arguments, expected",
    [
        (
            ("aicha-exemple", "marche-sokode", "tarifs.yml"),
            (
                "![État de tarifs.yml](https://github.com/aicha-exemple/marche-sokode"
                "/actions/workflows/tarifs.yml/badge.svg)"
            ),
        ),
        (
            ("mairie-exemple", "Etat-Civil", "controle_pages.yaml"),
            (
                "![État de controle_pages.yaml](https://github.com/mairie-exemple/Etat-Civil"
                "/actions/workflows/controle_pages.yaml/badge.svg)"
            ),
        ),
    ],
    ids=["yml", "yaml"],
)
def test_badge_sans_branche(arguments, expected):
    result = build_badge(*arguments)
    assert result == expected, (
        f"Pour {arguments!r}, attendu :\n{expected}\nobtenu :\n{result}\n"
        "Compare les deux lignes morceau par morceau. Sans branche, l'adresse finit "
        "par badge.svg."
    )


@pytest.mark.parametrize("branch", ["horaires-2027", "main", "correction/prix"])
def test_badge_avec_branche(branch):
    result = build_badge("aicha-exemple", "marche-sokode", "tarifs.yml", branch)
    expected = (
        "![État de tarifs.yml](https://github.com/aicha-exemple/marche-sokode"
        f"/actions/workflows/tarifs.yml/badge.svg?branch={branch})"
    )
    assert result == expected, (
        f"Pour la branche {branch!r}, attendu :\n{expected}\nobtenu :\n{result}\n"
        "La branche s'ajoute après badge.svg, avec « ?branch= », avant la parenthèse finale."
    )


@pytest.mark.parametrize(
    "workflow_file",
    [
        ".github/workflows/tarifs.yml",
        "workflows/tarifs.yaml",
        "Contrôler les tarifs",
        "tarifs.txt",
        "tarifs.yml.txt",
        "tarifs",
    ],
)
def test_nom_de_fichier_refuse(workflow_file):
    try:
        result = build_badge("aicha-exemple", "marche-sokode", workflow_file)
    except ValueError:
        return
    pytest.fail(
        f"{workflow_file!r} n'est pas un simple nom de fichier en .yml ou .yaml. "
        f"ValueError attendue, obtenu {result!r}. Le badge veut le nom du fichier, "
        "sans dossier devant, et pas la valeur de « name »."
    )
