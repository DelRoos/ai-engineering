"""Tests de l'exercice « Lire une pull request et vérifier un rapport de bug »."""

import pytest
from exercice import find_closed_issues, find_missing_sections

ALL_KEYWORDS = [
    "close",
    "closes",
    "closed",
    "fix",
    "fixes",
    "fixed",
    "resolve",
    "resolves",
    "resolved",
]

STEPS = "Étapes pour reproduire"
EXPECTED = "Résultat attendu"
ACTUAL = "Résultat obtenu"
VERSIONS = "Versions"
ALL_SECTIONS = [STEPS, EXPECTED, ACTUAL, VERSIONS]


def _closed(description):
    """Appelle find_closed_issues et vérifie qu'elle renvoie bien une liste."""
    result = find_closed_issues(description)
    assert isinstance(result, list), (
        f"find_closed_issues doit renvoyer une liste, pas {type(result).__name__}. "
        "Pense à renvoyer la liste triée, par exemple avec sorted()."
    )
    return result


def _missing(report):
    """Appelle find_missing_sections et vérifie qu'elle renvoie bien une liste."""
    result = find_missing_sections(report)
    assert isinstance(result, list), (
        f"find_missing_sections doit renvoyer une liste, pas {type(result).__name__}."
    )
    return result


# ---------------------------------------------------------------------------
# find_closed_issues
# ---------------------------------------------------------------------------


@pytest.mark.parametrize("keyword", ALL_KEYWORDS)
def test_chacun_des_neuf_mots_cles_ferme(keyword):
    description = f"{keyword} #27"
    result = _closed(description)
    assert result == [27], (
        f"« {keyword} » est un des neuf mots-clés de GitHub : la description "
        f"{description!r} ferme l'issue 27. Attendu [27], obtenu {result!r}. "
        "Vérifie ta liste de mots-clés : close, fix, resolve et leurs formes."
    )


def test_le_numero_est_un_entier():
    result = _closed("Fixes #8")
    assert result == [8] and all(type(n) is int for n in result), (
        f"Attendu [8], une liste d'entiers ; obtenu {result!r}. "
        'Transforme le texte "8" en nombre avec int().'
    )


@pytest.mark.parametrize(
    "description, expected",
    [
        ("FIXED #31", [31]),
        ("Resolves #46", [46]),
        ("CLOSE #3", [3]),
    ],
)
def test_majuscules_acceptees(description, expected):
    result = _closed(description)
    assert result == expected, (
        f"Les majuscules sont acceptées par GitHub : {description!r} ferme "
        f"l'issue {expected[0]}. Attendu {expected!r}, obtenu {result!r}. "
        "Passe le mot en minuscules avec lower() avant de le comparer."
    )


@pytest.mark.parametrize(
    "description, expected",
    [
        ("closes: #19", [19]),
        ("Resolved: #5", [5]),
        ("FIXES: #70", [70]),
    ],
)
def test_deux_points_acceptes(description, expected):
    result = _closed(description)
    assert result == expected, (
        f"Un mot-clé peut être suivi de deux-points : {description!r} ferme "
        f"l'issue {expected[0]}. Attendu {expected!r}, obtenu {result!r}. "
        "Retire le « : » final du mot avant de le comparer à la liste."
    )


def test_syntaxe_complete_pour_chaque_issue():
    result = _closed("Fixes #21, fixes #4")
    assert result == [4, 21], (
        "Avec un mot-clé devant chaque numéro, les deux issues se ferment. "
        f"Attendu [4, 21] (triés), obtenu {result!r}. "
        "Le numéro s'arrête avant la virgule : « #21, » donne 21."
    )


def test_numero_sans_mot_cle_devant_ne_ferme_pas():
    result = _closed("Closes: #22, #23")
    assert result == [22], (
        "Seul #22 suit un mot-clé : #23 n'est qu'un renvoi, il fallait "
        f"« closes #23 ». Attendu [22], obtenu {result!r}. "
        "Ne regarde que le mot qui suit directement le mot-clé."
    )


@pytest.mark.parametrize(
    "description",
    ["Corrige #13", "Ferme #6", "Résout #9", "Fixing #15", "Closing #16"],
)
def test_autre_mot_ne_ferme_rien(description):
    result = _closed(description)
    assert result == [], (
        f"{description.split()[0]!r} n'est pas dans la liste des neuf mots-clés : "
        f"{description!r} crée seulement un renvoi. Attendu [], obtenu {result!r}. "
        "Compare le mot entier à la liste, pas seulement son début."
    )


def test_renvoi_seul_ne_ferme_rien():
    description = "Voir #44 et #45 pour l'historique du calcul."
    result = _closed(description)
    assert result == [], (
        "Un « #44 » seul est un renvoi cliquable, pas une fermeture. "
        f"Attendu [], obtenu {result!r}. "
        "Un numéro ne compte que s'il suit un mot-clé."
    )


@pytest.mark.parametrize(
    "description", ["hotfix #21", "bugfixes #30", "unresolved #8", "Reclosed #2"]
)
def test_mot_cle_colle_a_la_fin_d_un_autre_mot(description):
    result = _closed(description)
    assert result == [], (
        f"Dans {description!r}, le mot-clé est collé à la fin d'un autre mot : "
        f"ce n'est pas un mot-clé. Attendu [], obtenu {result!r}. "
        "Compare le mot entier, pas « le mot finit par fix » ou « fix est dedans »."
    )


def test_issue_d_un_autre_depot_ignoree():
    result = _closed("Fixes cooperative-kara-exemple/catalogue#3")
    assert result == [], (
        "« compte/depot#3 » désigne une issue d'un autre dépôt : la fonction ne "
        f"renvoie que les issues du dépôt de la PR. Attendu [], obtenu {result!r}. "
        "Le mot qui suit le mot-clé doit commencer par « # »."
    )


def test_numero_repete_une_seule_fois():
    result = _closed("Resolves #7, resolves #7")
    assert result == [7], (
        f"L'issue 7 est citée deux fois, mais elle ne se ferme qu'une fois. "
        f"Attendu [7], obtenu {result!r}. Retire les doublons, par exemple avec un set."
    )


def test_numeros_tries_comme_des_nombres():
    result = _closed("Resolves #105, resolves #9, resolves #40")
    assert result == [9, 40, 105], (
        f"Attendu [9, 40, 105], triés du plus petit au plus grand ; obtenu {result!r}. "
        'Trie des entiers, pas des textes : en texte, "105" passe avant "9".'
    )


def test_description_complete_de_pull_request():
    description = (
        "La commande de Sokodé comptait le transport deux fois.\n"
        "Voir #50 pour le calcul du transport.\n"
        "\n"
        "Testé avec 4 kg : Total : 10 000 FCFA, corrige #51.\n"
        "\n"
        "Fixes #52, closes #48\n"
    )
    result = _closed(description)
    assert result == [48, 52], (
        "Dans cette description, seuls « Fixes #52 » et « closes #48 » ferment "
        "une issue : #50 est un renvoi, et « corrige » n'est pas un mot-clé. "
        f"Attendu [48, 52], obtenu {result!r}. "
        "Découpe tout le texte en mots avec split(), sauts de ligne compris."
    )


@pytest.mark.parametrize(
    "description",
    ["", "   \n\n", "Reste à faire : fix", "Fixes", "Fixes #", "Closes #abc"],
)
def test_pas_de_numero_apres_le_mot_cle(description):
    result = _closed(description)
    assert result == [], (
        f"Dans {description!r}, aucun « # » suivi de chiffres ne suit un mot-clé. "
        f"Attendu [], obtenu {result!r}. "
        "Vérifie qu'un mot suit le mot-clé, et qu'il y a au moins un chiffre après « # »."
    )


# ---------------------------------------------------------------------------
# find_missing_sections
# ---------------------------------------------------------------------------

COMPLETE_REPORT = """\
## Étapes pour reproduire

1. Lancer `python3 commande.py` dans le dossier du site.
2. Taper `4` quand le script demande la quantité.

## Résultat attendu

Le total de 4 kg livrés à Sokodé : 10 000 FCFA.

## Résultat obtenu

~~~text
Total : 11 500 FCFA
~~~

## Versions

- Python 3.13.2
- Commit testé : 4e1f0a7
"""


def test_rapport_complet():
    result = _missing(COMPLETE_REPORT)
    assert result == [], (
        f"Ce rapport a ses quatre rubriques, chacune remplie. Attendu [], obtenu {result!r}. "
        "Une ligne de « ~~~ » ou une liste compte comme du contenu."
    )


def test_rapport_vide():
    result = _missing("")
    assert result == ALL_SECTIONS, (
        f"Un rapport vide n'a aucune rubrique. Attendu {ALL_SECTIONS!r}, "
        f"obtenu {result!r}. Renvoie les titres écrits comme dans BUG_REPORT_SECTIONS."
    )


def test_texte_sans_titre():
    report = "Le total est faux quand je commande 4 kg.\nMerci de regarder.\n"
    result = _missing(report)
    assert result == ALL_SECTIONS, (
        f"Ce texte n'a aucun titre « ## ». Attendu {ALL_SECTIONS!r}, obtenu {result!r}."
    )


def test_manquantes_dans_l_ordre_de_la_lecon():
    report = "## Versions\n- Python 3.12.8\n## Résultat obtenu\nTotal : 11 500 FCFA\n"
    result = _missing(report)
    assert result == [STEPS, EXPECTED], (
        "Les étapes et le résultat attendu manquent. La liste suit l'ordre de "
        f"BUG_REPORT_SECTIONS, pas celui du rapport. Attendu {[STEPS, EXPECTED]!r}, "
        f"obtenu {result!r}. Parcours BUG_REPORT_SECTIONS pour construire la liste."
    )


def test_rubrique_vide_suivie_d_un_titre():
    report = COMPLETE_REPORT.replace(
        "Le total de 4 kg livrés à Sokodé : 10 000 FCFA.\n", ""
    )
    result = _missing(report)
    assert result == [EXPECTED], (
        "Le titre « ## Résultat attendu » est là, mais rien n'est écrit dessous : "
        f"une rubrique vide compte comme manquante. Attendu {[EXPECTED]!r}, "
        f"obtenu {result!r}. Une rubrique s'arrête au titre « ## » suivant."
    )


def test_rubrique_faite_de_lignes_blanches():
    report = (
        "## Étapes pour reproduire\n1. Lancer le script.\n"
        "## Résultat attendu\n7 500 FCFA\n"
        "## Résultat obtenu\n   \n\t\n\n"
        "## Versions\n- Git 2.53\n"
    )
    result = _missing(report)
    assert result == [ACTUAL], (
        "Sous « ## Résultat obtenu », il n'y a que des espaces et des lignes vides : "
        f"la rubrique est vide. Attendu {[ACTUAL]!r}, obtenu {result!r}. "
        "Une ligne faite seulement d'espaces ne compte pas : pense à strip()."
    )


def test_derniere_rubrique_vide():
    report = COMPLETE_REPORT.split("## Versions")[0] + "## Versions\n\n"
    result = _missing(report)
    assert result == [VERSIONS], (
        "La dernière rubrique, « ## Versions », n'a rien après elle : elle est vide. "
        f"Attendu {[VERSIONS]!r}, obtenu {result!r}."
    )


def test_rubrique_inconnue_termine_la_precedente():
    report = (
        "## Étapes pour reproduire\n1. Lancer le script.\n"
        "## Résultat attendu\n"
        "## Contexte\nLa cliente habite à Kpalimé.\n"
        "## Résultat obtenu\nTotal : 0 FCFA\n"
        "## Versions\n- Python 3.11.9\n"
    )
    result = _missing(report)
    assert result == [EXPECTED], (
        "« ## Contexte » est un autre titre : il termine la rubrique « Résultat "
        "attendu », qui reste vide. Le texte sous « Contexte » ne la remplit pas. "
        f"Attendu {[EXPECTED]!r}, obtenu {result!r}."
    )


@pytest.mark.parametrize("title", ["# Versions", "### Versions", "##Versions"])
def test_titre_d_un_autre_niveau_ne_compte_pas(title):
    report = COMPLETE_REPORT.replace("## Versions", title)
    result = _missing(report)
    assert result == [VERSIONS], (
        f"{title!r} n'est pas un titre de rubrique : il faut « ## », une espace, "
        f"puis le titre. Attendu {[VERSIONS]!r}, obtenu {result!r}. "
        "Le premier mot de la ligne doit être exactement « ## »."
    )


def test_majuscules_ignorees():
    report = (
        "## ÉTAPES POUR REPRODUIRE\n1. Lancer le script.\n"
        "## résultat attendu\n7 500 FCFA\n"
        "## Résultat Obtenu\nTotal : 0 FCFA\n"
        "## VERSIONS\n- Python 3.14.3\n"
    )
    result = _missing(report)
    assert result == [], (
        "Les majuscules ne comptent pas : « ## VERSIONS » vaut « ## Versions ». "
        f"Attendu [], obtenu {result!r}. Compare les titres en minuscules, avec lower()."
    )


def test_espaces_en_trop_ignores():
    report = (
        "##   Étapes pour reproduire   \n1. Lancer le script.\n"
        "  ## Résultat attendu\n7 500 FCFA\n"
        "## Résultat    obtenu\nTotal : 0 FCFA\n"
        "##\tVersions\t\n- Python 3.14.3\n"
    )
    result = _missing(report)
    assert result == [], (
        "Les espaces en trop (début, fin, entre « ## » et le titre, entre les mots) "
        f"ne comptent pas. Attendu [], obtenu {result!r}. "
        'Découpe la ligne en mots avec split(), puis recolle-les avec " ".join().'
    )


@pytest.mark.parametrize(
    "title, missing",
    [
        ("## Résultats obtenus", ACTUAL),
        ("## Résultat", ACTUAL),
        ("## Étapes", STEPS),
        ("## Versions utilisées", VERSIONS),
    ],
)
def test_titre_exact_demande(title, missing):
    report = COMPLETE_REPORT.replace(f"## {missing}", title)
    result = _missing(report)
    assert result == [missing], (
        f"{title!r} n'est pas le titre demandé « ## {missing} ». "
        f"Attendu {[missing]!r}, obtenu {result!r}. "
        "Compare le titre entier, pas seulement son début ou un morceau."
    )
