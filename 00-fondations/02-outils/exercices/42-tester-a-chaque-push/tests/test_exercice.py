"""Tests de l'exercice « Contrôler un workflow de tests et un dependabot.yml »."""

import pytest
from exercice import find_dependabot_defects, find_workflow_defects

CHECKOUT = "      - uses: actions/checkout@v7\n"
SETUP_PYTHON = (
    "      - uses: actions/setup-python@v7\n"
    "        with:\n"
    '          python-version: "3.12"\n'
)
INSTALL = (
    "      - name: Installer les packages\n"
    "        run: python -m pip install -r requirements.txt\n"
)
RUN_TESTS = "      - name: Tester\n        run: python -m pytest\n"
BOTH_EVENTS = "on:\n  push:\n  pull_request:\n"


@pytest.fixture
def workflow_defects(tmp_path):
    """Écrit un workflow à partir de ses steps, puis renvoie les défauts trouvés."""

    def check(*steps, on=BOTH_EVENTS, job="tests"):
        path = tmp_path / "tests.yml"
        path.write_text(
            f"name: Contrôle des livraisons\n\n{on}\njobs:\n  {job}:\n"
            "    runs-on: ubuntu-latest\n    steps:\n" + "".join(steps),
            encoding="utf-8",
        )
        result = find_workflow_defects(path)
        assert isinstance(result, list), (
            "find_workflow_defects doit renvoyer une liste, même vide. "
            f"Obtenu : {result!r}. As-tu oublié le return ?"
        )
        return result

    return check


@pytest.fixture
def dependabot_defects(tmp_path):
    """Écrit un dependabot.yml, puis renvoie les défauts trouvés."""

    def check(text, ecosystems):
        path = tmp_path / "dependabot.yml"
        path.write_text(text, encoding="utf-8")
        result = find_dependabot_defects(path, ecosystems)
        assert isinstance(result, list), (
            "find_dependabot_defects doit renvoyer une liste, même vide. "
            f"Obtenu : {result!r}. As-tu oublié le return ?"
        )
        return result

    return check


# ---------------------------------------------------------------------------
# find_workflow_defects
# ---------------------------------------------------------------------------


def test_workflow_correct(workflow_defects):
    result = workflow_defects(CHECKOUT, SETUP_PYTHON, INSTALL, RUN_TESTS)
    assert result == [], (
        f"Ce workflow n'a aucun défaut. Attendu [], obtenu {result!r}. "
        "Deux pièges : la position 0 est une vraie position, et la clé "
        "« pull_request » existe même si sa valeur est vide (None)."
    )


def test_nom_du_job_libre(workflow_defects):
    result = workflow_defects(
        CHECKOUT, SETUP_PYTHON, INSTALL, RUN_TESTS, job="controle-livraisons"
    )
    assert result == [], (
        "Le job s'appelle ici « controle-livraisons » : son nom est libre. "
        f"Attendu [], obtenu {result!r}. Prends le seul job avec values()."
    )


def test_checkout_absent(workflow_defects):
    result = workflow_defects(SETUP_PYTHON, INSTALL, RUN_TESTS)
    assert result == ["checkout-absent"], (
        "Aucun step n'utilise « actions/checkout@ ». "
        f"Attendu ['checkout-absent'], obtenu {result!r}."
    )


def test_checkout_seulement_dans_le_nom(workflow_defects):
    named = "      - name: Remplacer actions/checkout@v7\n        run: ls\n"
    result = workflow_defects(named, SETUP_PYTHON, INSTALL, RUN_TESTS)
    assert result == ["checkout-absent"], (
        "« actions/checkout@v7 » est écrit dans « name », qui n'est qu'une étiquette. "
        f"Attendu ['checkout-absent'], obtenu {result!r}. Cherche dans « uses »."
    )


def test_autre_action_nommee_checkout(workflow_defects):
    other = "      - uses: cooperative-kara-exemple/checkout-rapide@v1\n"
    result = workflow_defects(other, SETUP_PYTHON, INSTALL, RUN_TESTS)
    assert result == ["checkout-absent"], (
        "« checkout-rapide » est une autre action, inventée ici. "
        f"Attendu ['checkout-absent'], obtenu {result!r}. "
        "Cherche le texte complet « actions/checkout@ »."
    )


@pytest.mark.parametrize(
    "steps",
    [
        (SETUP_PYTHON, INSTALL, CHECKOUT, RUN_TESTS),
        (INSTALL, CHECKOUT, SETUP_PYTHON, RUN_TESTS),
        (SETUP_PYTHON, INSTALL, RUN_TESTS, CHECKOUT),
    ],
    ids=["juste-apres", "installation-en-premier", "tout-a-la-fin"],
)
def test_checkout_apres_l_installation(workflow_defects, steps):
    result = workflow_defects(*steps)
    assert result == ["checkout-trop-tard"], (
        "Le step checkout arrive après « pip install -r » : requirements.txt n'est "
        f"pas encore sur le runner. Attendu ['checkout-trop-tard'], obtenu {result!r}. "
        "Compare les positions des deux steps. La position 0 compte aussi."
    )


def test_checkout_en_deuxieme_mais_avant_l_installation(workflow_defects):
    result = workflow_defects(SETUP_PYTHON, CHECKOUT, INSTALL, RUN_TESTS)
    assert result == [], (
        "checkout n'est pas le premier step, mais il passe avant l'installation : "
        f"c'est correct. Attendu [], obtenu {result!r}."
    )


def test_mise_a_jour_de_pip_avant_checkout(workflow_defects):
    upgrade = "      - run: python -m pip install --upgrade pip\n"
    result = workflow_defects(upgrade, CHECKOUT, SETUP_PYTHON, INSTALL, RUN_TESTS)
    assert result == [], (
        "« pip install --upgrade pip » ne lit aucun fichier du dépôt : il peut passer "
        f"avant checkout. Attendu [], obtenu {result!r}. Cherche « pip install -r »."
    )


def test_sans_installation(workflow_defects):
    result = workflow_defects(SETUP_PYTHON, CHECKOUT, RUN_TESTS)
    assert result == [], (
        "Aucun step n'installe de packages : checkout ne peut pas être en retard. "
        f"Attendu [], obtenu {result!r}. Traite le cas où l'installation est absente."
    )


@pytest.mark.parametrize("version", ["3.12", "3.20", "3"])
def test_version_de_python_sans_guillemets(workflow_defects, version):
    setup = SETUP_PYTHON.replace('"3.12"', version)
    result = workflow_defects(CHECKOUT, setup, INSTALL, RUN_TESTS)
    assert result == ["python-version"], (
        f"« python-version: {version} » est sans guillemets : YAML lit un nombre. "
        f"Attendu ['python-version'], obtenu {result!r}. "
        "Vérifie le type de la valeur avec isinstance(…, str)."
    )


def test_version_entre_apostrophes(workflow_defects):
    setup = SETUP_PYTHON.replace('"3.12"', "'3.11'")
    result = workflow_defects(CHECKOUT, setup, INSTALL, RUN_TESTS)
    assert result == [], (
        "'3.11' entre apostrophes est aussi un texte en YAML. "
        f"Attendu [], obtenu {result!r}. Regarde le type lu, pas les guillemets."
    )


@pytest.mark.parametrize(
    "setup",
    [
        "",
        "      - uses: actions/setup-python@v7\n",
        "      - uses: actions/setup-python@v7\n        with:\n          cache: pip\n",
    ],
    ids=["sans-setup-python", "sans-with", "sans-python-version"],
)
def test_version_de_python_non_demandee(workflow_defects, setup):
    result = workflow_defects(CHECKOUT, setup, INSTALL, RUN_TESTS)
    assert result == ["python-version"], (
        "Ce workflow ne demande aucune version de Python : le runner choisirait. "
        f"Attendu ['python-version'], obtenu {result!r}. Le step setup-python, la clé "
        "« with » ou la clé « python-version » peuvent manquer : pense à get()."
    )


@pytest.mark.parametrize(
    "step",
    [
        "",
        "      - run: python -m pip install pytest\n",
        "      - name: Lancer python -m pytest\n        run: ruff check\n",
        "      - run: pytest\n",
    ],
    ids=["aucun-step", "installe-seulement", "dans-le-nom", "pytest-seul"],
)
def test_tests_absents(workflow_defects, step):
    result = workflow_defects(CHECKOUT, SETUP_PYTHON, INSTALL, step)
    assert result == ["tests-absents"], (
        f"Aucune commande « run » ne contient « python -m pytest » (step : {step!r}). "
        f"Attendu ['tests-absents'], obtenu {result!r}. "
        "Installer pytest ou écrire son nom dans « name » ne lance aucun test."
    )


def test_un_seul_fichier_de_tests(workflow_defects):
    step = "      - run: python -m pytest tests/test_livraison.py\n"
    result = workflow_defects(CHECKOUT, SETUP_PYTHON, INSTALL, step)
    assert result == [], (
        "« python -m pytest tests/test_livraison.py » lance bien des tests. "
        f"Attendu [], obtenu {result!r}. Cherche le texte avec « in », pas avec « == »."
    )


@pytest.mark.parametrize(
    "on",
    [
        "on: [push, pull_request]\n",
        "on:\n  - pull_request\n  - push\n",
        "on:\n  pull_request:\n  push:\n    branches: [livraisons]\n",
    ],
    ids=["liste-sur-une-ligne", "liste-avec-tirets", "dictionnaire"],
)
def test_les_deux_events_presents(workflow_defects, on):
    result = workflow_defects(CHECKOUT, SETUP_PYTHON, INSTALL, RUN_TESTS, on=on)
    assert result == [], (
        f"Ce workflow réagit aux deux events : {on!r}. Attendu [], obtenu {result!r}. "
        'La valeur de "on" peut être un texte, une liste ou un dictionnaire.'
    )


@pytest.mark.parametrize(
    "on",
    [
        "on: pull_request\n",
        "on: [pull_request]\n",
        "on:\n  pull_request:\n",
        "on:\n  pull_request:\n    branches: [push]\n",
    ],
    ids=["texte", "liste", "dictionnaire", "branche-nommee-push"],
)
def test_push_absent(workflow_defects, on):
    result = workflow_defects(CHECKOUT, SETUP_PYTHON, INSTALL, RUN_TESTS, on=on)
    assert result == ["push-absent"], (
        f"Ce workflow ne réagit pas à un push : {on!r}. "
        f"Attendu ['push-absent'], obtenu {result!r}. "
        "Le nom d'une branche filtrée n'est pas un event."
    )


@pytest.mark.parametrize(
    "on",
    [
        "on: push\n",
        "on: [push]\n",
        "on:\n  push:\n",
        "on:\n  push:\n    branches: [pull_request]\n",
    ],
    ids=["texte", "liste", "dictionnaire", "branche-nommee-pull_request"],
)
def test_pull_request_absent(workflow_defects, on):
    result = workflow_defects(CHECKOUT, SETUP_PYTHON, INSTALL, RUN_TESTS, on=on)
    assert result == ["pull-request-absent"], (
        f"Ce workflow ne réagit pas aux pull requests : {on!r}. "
        f"Attendu ['pull-request-absent'], obtenu {result!r}. "
        "Le nom d'une branche filtrée n'est pas un event."
    )


def test_plusieurs_defauts_dans_l_ordre(workflow_defects):
    setup = SETUP_PYTHON.replace('"3.12"', "3.13")
    lint = "      - run: ruff check\n"
    result = workflow_defects(setup, INSTALL, lint, CHECKOUT, on="on: issues\n")
    expected = [
        "checkout-trop-tard",
        "python-version",
        "tests-absents",
        "push-absent",
        "pull-request-absent",
    ]
    assert result == expected, (
        "Ce workflow a cinq défauts, à renvoyer dans l'ordre du tableau de l'énoncé. "
        f"Attendu {expected!r}, obtenu {result!r}. Ne t'arrête pas au premier défaut."
    )


# ---------------------------------------------------------------------------
# find_dependabot_defects
# ---------------------------------------------------------------------------

PIP = (
    "  - package-ecosystem: pip\n"
    "    directory: /\n"
    "    schedule:\n"
    "      interval: monthly\n"
)
ACTIONS = PIP.replace("pip", "github-actions").replace("monthly", "daily")


def test_dependabot_correct(dependabot_defects):
    result = dependabot_defects(
        "version: 2\nupdates:\n" + PIP + ACTIONS, ["github-actions", "pip"]
    )
    assert result == [], (
        f"Ce dependabot.yml n'a aucun défaut. Attendu [], obtenu {result!r}. "
        "L'ordre des familles dans le fichier est libre, et le rythme aussi."
    )


@pytest.mark.parametrize("line", ["version: 1\n", "version: 3\n", ""])
def test_version_du_format(dependabot_defects, line):
    result = dependabot_defects(line + "updates:\n" + PIP, ["pip"])
    assert result == ["version"], (
        f"La ligne de version est {line!r}, alors qu'il faut « version: 2 ». "
        f"Attendu ['version'], obtenu {result!r}. "
        "La clé peut aussi manquer : pense à get()."
    )


def test_ecosysteme_manquant(dependabot_defects):
    result = dependabot_defects(
        "version: 2\nupdates:\n" + PIP, ["pip", "github-actions"]
    )
    assert result == ["manque:github-actions"], (
        "Le fichier surveille pip, mais pas github-actions. "
        f"Attendu ['manque:github-actions'], obtenu {result!r}."
    )


def test_seulement_les_ecosystemes_demandes(dependabot_defects):
    result = dependabot_defects("version: 2\nupdates:\n" + ACTIONS, ["github-actions"])
    assert result == [], (
        "Ici, on demande seulement github-actions : l'absence de pip n'est pas un "
        f"défaut. Attendu [], obtenu {result!r}. Parcours la liste `ecosystems` reçue."
    )


def test_nom_d_ecosysteme_exact(dependabot_defects):
    text = "version: 2\nupdates:\n" + PIP.replace("pip", "pipenv")
    result = dependabot_defects(text, ["pip"])
    assert result == ["manque:pip"], (
        "« pipenv » n'est pas « pip » : le nom doit être exactement le même. "
        f"Attendu ['manque:pip'], obtenu {result!r}. "
        "Cherche dans une liste de noms, pas dans un texte."
    )


def test_aucune_liste_updates(dependabot_defects):
    result = dependabot_defects("version: 2\n", ["github-actions", "pip"])
    expected = ["manque:github-actions", "manque:pip"]
    assert result == expected, (
        "Sans la clé « updates », toutes les familles demandées manquent, dans l'ordre "
        f"de `ecosystems`. Attendu {expected!r}, obtenu {result!r}."
    )


@pytest.mark.parametrize(
    "removed",
    ["    schedule:\n      interval: monthly\n", "interval: monthly"],
    ids=["sans-schedule", "sans-interval"],
)
def test_intervalle_absent(dependabot_defects, removed):
    # Sans « interval », « schedule » garde une autre clé : le jour.
    replacement = "" if removed.startswith(" ") else "day: friday"
    text = "version: 2\nupdates:\n" + ACTIONS + PIP.replace(removed, replacement)
    result = dependabot_defects(text, ["pip", "github-actions"])
    assert result == ["intervalle:pip"], (
        "L'élément pip n'a pas d'« interval » ; github-actions en a un. "
        f"Attendu ['intervalle:pip'], obtenu {result!r}. "
        "La clé « schedule » entière peut manquer : pense à get()."
    )


def test_deux_dossiers_pour_la_meme_famille(dependabot_defects):
    second = "  - package-ecosystem: pip\n    directory: /outils\n"
    result = dependabot_defects("version: 2\nupdates:\n" + PIP + second, ["pip"])
    assert result == ["intervalle:pip"], (
        "Le second élément pip (dossier /outils) n'a pas d'« interval ». "
        f"Attendu ['intervalle:pip'], obtenu {result!r}. "
        "Vérifie chaque élément de « updates », pas seulement le premier de la famille."
    )


def test_intervalle_absent_pour_une_famille_non_demandee(dependabot_defects):
    extra = "  - package-ecosystem: npm\n    directory: /site\n"
    result = dependabot_defects("version: 2\nupdates:\n" + PIP + extra, ["pip"])
    assert result == ["intervalle:npm"], (
        "npm n'est pas dans la liste demandée, mais son élément est incomplet. "
        f"Attendu ['intervalle:npm'], obtenu {result!r}. "
        "Pour ce contrôle, parcours « updates », pas `ecosystems`."
    )


def test_tous_les_defauts_dans_l_ordre(dependabot_defects):
    no_schedule = "  - package-ecosystem: {}\n    directory: /\n"
    text = "version: 1\nupdates:\n" + no_schedule.format("npm")
    text += no_schedule.format("docker")
    result = dependabot_defects(text, ["pip", "docker", "github-actions"])
    expected = [
        "version",
        "manque:pip",
        "manque:github-actions",
        "intervalle:npm",
        "intervalle:docker",
    ]
    assert result == expected, (
        "Attendu : la version, puis les familles manquantes (ordre de `ecosystems`), "
        "puis les intervalles absents (ordre du fichier). "
        f"Attendu {expected!r}, obtenu {result!r}."
    )
