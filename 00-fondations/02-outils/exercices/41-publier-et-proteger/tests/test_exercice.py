"""Tests de l'exercice « Publier un site et protéger ses secrets »."""

import pytest
from exercice import (
    build_pages_url,
    find_plain_secrets,
    has_entry_page,
    load_workflow,
)

# ---------------------------------------------------------------------------
# build_pages_url
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "account, repository, expected",
    [
        ("mariam-exemple", "tissage", "https://mariam-exemple.github.io/tissage/"),
        ("jean-exemple", "menu_2026", "https://jean-exemple.github.io/menu_2026/"),
    ],
)
def test_adresse_d_un_site_de_projet(account, repository, expected):
    result = build_pages_url(account, repository)
    assert result == expected, (
        f"Compte {account!r}, dépôt {repository!r} : attendu {expected!r}, "
        f"obtenu {result!r}. L'adresse d'un site de projet contient le nom du dépôt "
        "et se termine par « / »."
    )


def test_compte_en_minuscules_mais_depot_recopie():
    result = build_pages_url("Mariam-Exemple", "Tissage-Bobo")
    expected = "https://mariam-exemple.github.io/Tissage-Bobo/"
    assert result == expected, (
        f"Attendu {expected!r}, obtenu {result!r}. Le compte passe en minuscules, "
        "le nom du dépôt est recopié tel quel."
    )


@pytest.mark.parametrize("account", ["mariam-exemple", "Mariam-Exemple"])
def test_site_du_compte(account):
    result = build_pages_url(account, "mariam-exemple.github.io")
    expected = "https://mariam-exemple.github.io"
    assert result == expected, (
        f"Le dépôt « mariam-exemple.github.io » du compte {account!r} donne le site "
        f"du compte. Attendu {expected!r}, obtenu {result!r}. Compare le nom du dépôt "
        "au compte en minuscules suivi de « .github.io »."
    )


@pytest.mark.parametrize("repository", ["jean-exemple.github.io", "github.io"])
def test_depot_qui_ressemble_au_cas_special(repository):
    result = build_pages_url("mariam-exemple", repository)
    expected = f"https://mariam-exemple.github.io/{repository}/"
    assert result == expected, (
        f"Le dépôt {repository!r} ne porte pas le nom du compte « mariam-exemple » : "
        f"c'est un site de projet. Attendu {expected!r}, obtenu {result!r}. "
        "Compare le nom entier, pas seulement la fin « .github.io »."
    )


@pytest.mark.parametrize("account, repository", [("", "tissage"), ("mariam", "")])
def test_nom_vide_refuse(account, repository):
    with pytest.raises(ValueError):
        result = build_pages_url(account, repository)
        pytest.fail(
            f"Compte {account!r}, dépôt {repository!r} : un nom est vide. "
            f"Attendu une ValueError, obtenu {result!r}."
        )


# ---------------------------------------------------------------------------
# has_entry_page
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("page", ["index.html", "index.md", "README.md"])
@pytest.mark.parametrize("source, folder", [("/", ""), ("/docs", "docs/")])
def test_page_d_entree_au_premier_niveau(page, source, folder):
    files = ["menu.py", folder + "plats.md", folder + page]
    result = has_entry_page(files, source)
    assert result is True, (
        f"Avec la source {source!r}, {folder + page!r} est une page d'entrée. "
        f"Fichiers : {files}. Attendu True, obtenu {result!r}."
    )


@pytest.mark.parametrize(
    "files, source",
    [
        (["docs/index.md", "menu.py"], "/"),
        (["index.html", "README.md", "docs/plats.md"], "/docs"),
        (["docs/fr/index.md", "docs/plats.md"], "/docs"),
        (["pages/README.md", "plats.md"], "/"),
        (["anciens-docs/index.md"], "/docs"),
    ],
)
def test_page_d_entree_au_mauvais_niveau(files, source):
    result = has_entry_page(files, source)
    assert result is False, (
        f"Avec la source {source!r}, aucune page d'entrée n'est au premier niveau. "
        f"Fichiers : {files}. Attendu False, obtenu {result!r}. "
        "Compare le chemin entier, pas seulement le nom du fichier."
    )


@pytest.mark.parametrize(
    "files",
    [
        [],
        ["plats.md", "accueil.html"],
        ["Index.html"],
        ["index.md.txt", "mon-index.html"],
    ],
)
def test_nom_qui_n_est_pas_une_page_d_entree(files):
    result = has_entry_page(files, "/")
    assert result is False, (
        f"Aucun de ces fichiers n'est une page d'entrée : {files}. Attendu False, "
        f"obtenu {result!r}. Le nom doit être exact, majuscules comprises."
    )


@pytest.mark.parametrize("source", ["docs", "/site", ""])
def test_source_inconnue_refusee(source):
    with pytest.raises(ValueError):
        result = has_entry_page(["index.md", "docs/index.md"], source)
        pytest.fail(
            f"GitHub Pages n'accepte que « / » et « /docs », pas {source!r}. "
            f"Attendu une ValueError, obtenu {result!r}."
        )


# ---------------------------------------------------------------------------
# find_plain_secrets
# ---------------------------------------------------------------------------


def _workflow_with(variable_line):
    """Fabrique un workflow d'un seul step, avec une seule ligne sous « env: »."""
    return f"""\
name: menu
on: push
jobs:
  envoyer:
    runs-on: ubuntu-latest
    steps:
      - name: Envoyer le menu
        env:
          {variable_line}
        run: bash envoyer.sh
"""


@pytest.mark.parametrize(
    "variable",
    ["MENU_API_KEY", "TOKEN", "DB_PASSWORD", "SECRET_MENU", "menu_token"],
)
def test_valeur_sensible_en_clair(variable):
    result = find_plain_secrets(_workflow_with(f"{variable}: fausse-valeur"))
    expected = [("envoyer", "Envoyer le menu", variable)]
    assert result == expected, (
        f"{variable} contient un mot sensible et sa valeur est en clair. "
        f"Attendu {expected}, obtenu {result!r}. Découpe le nom avec « _ » et compare "
        "chaque mot, en majuscules, à SENSITIVE_WORDS."
    )


@pytest.mark.parametrize("variable", ["VILLE", "MONKEY_NAME", "KEYBOARD", "TOKENS"])
def test_variable_ordinaire_ignoree(variable):
    result = find_plain_secrets(_workflow_with(f"{variable}: bobo"))
    assert result == [], (
        f"Aucun mot de {variable} n'est dans SENSITIVE_WORDS. Attendu [], obtenu "
        f"{result!r}. Compare des mots entiers : « KEY » n'est pas un mot de "
        "« MONKEY_NAME »."
    )


@pytest.mark.parametrize(
    "value", ["${{ secrets.MENU_API_KEY }}", "${{secrets.AUTRE_NOM}}"]
)
def test_secret_lu_par_son_nom_accepte(value):
    result = find_plain_secrets(_workflow_with(f"MENU_API_KEY: {value}"))
    assert result == [], (
        f"La valeur {value} lit un secret : rien n'est en clair. Attendu [], obtenu "
        f"{result!r}. Les espaces dans les accolades sont facultatives, et le secret "
        "peut porter un autre nom que la variable."
    )


@pytest.mark.parametrize(
    "value",
    [
        "secrets.MENU_API_KEY",
        "${{ secrets.MENU_API_KEY }",
        "${{ MENU_API_KEY }}",
        "fausse-valeur-${{ secrets.MENU_API_KEY }}",
        "${{ secrets.MENU_API_KEY }}-fausse-valeur",
    ],
)
def test_valeur_qui_n_est_pas_une_lecture_de_secret(value):
    result = find_plain_secrets(_workflow_with(f"MENU_API_KEY: {value}"))
    expected = [("envoyer", "Envoyer le menu", "MENU_API_KEY")]
    assert result == expected, (
        f"La valeur {value} n'est pas exactement une lecture de secret. "
        f"Attendu {expected}, obtenu {result!r}. Vérifie le début ET la fin de la "
        "valeur."
    )


def test_nombre_en_clair():
    result = find_plain_secrets(_workflow_with("DB_PASSWORD: 407100"))
    expected = [("envoyer", "Envoyer le menu", "DB_PASSWORD")]
    assert result == expected, (
        "YAML lit 407100 comme un nombre, mais ce mot de passe est bien en clair. "
        f"Attendu {expected}, obtenu {result!r}. Transforme la valeur avec str()."
    )


@pytest.mark.parametrize("line", ["MENU_API_KEY:", 'MENU_API_KEY: ""'])
def test_valeur_vide_ignoree(line):
    result = find_plain_secrets(_workflow_with(line))
    assert result == [], (
        f"La ligne {line!r} ne contient aucune valeur : rien n'est en clair. "
        f"Attendu [], obtenu {result!r}. Une valeur absente vaut None en Python."
    )


FULL_WORKFLOW = """\
name: cantine
on:
  push:
    branches: [main]
jobs:
  prevenir:
    runs-on: ubuntu-latest
    steps:
      - uses: actions/checkout@v7
      - name: Préparer
        env:
        run: bash preparer.sh
      - env:
          VILLE: Bobo-Dioulasso
          SMS_TOKEN: fausse-valeur-1
          SMS_PASSWORD: fausse-valeur-2
        run: bash prevenir.sh
  archiver:
    runs-on: ubuntu-latest
    steps:
      - name: Archiver
        env:
          ARCHIVE_KEY: fausse-valeur-3
          ARCHIVE_TOKEN: ${{ secrets.ARCHIVE_TOKEN }}
        run: bash archiver.sh
  partager:
    uses: ./.github/workflows/partager.yml
"""


def test_workflow_complet():
    result = find_plain_secrets(FULL_WORKFLOW)
    expected = [
        ("prevenir", "step 3", "SMS_TOKEN"),
        ("prevenir", "step 3", "SMS_PASSWORD"),
        ("archiver", "Archiver", "ARCHIVE_KEY"),
    ]
    assert result == expected, (
        f"Attendu {expected}, obtenu {result!r}. Parcours tous les jobs, tous les "
        "steps et toutes les variables, dans l'ordre du fichier. Un step sans nom "
        "s'appelle « step » suivi de sa position, comptée à partir de 1."
    )
    # La fonction fournie doit rester intacte : elle rend son nom à la clé « on ».
    events = load_workflow(FULL_WORKFLOW).get("on")
    assert events == {"push": {"branches": ["main"]}}, (
        f"load_workflow doit garder la clé « on » ; obtenu {events!r}. "
        "Cette fonction est fournie : remets-la comme dans le starter d'origine."
    )
