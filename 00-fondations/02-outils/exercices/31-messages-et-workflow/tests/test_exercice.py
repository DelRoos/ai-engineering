"""Tests de l'exercice « Vérifier ses messages de commit et ses noms de branche »."""

import pytest
from exercice import check_branch_name, check_commit_message, parse_conventional

# Titre de 50 caractères exactement, avec des lettres accentuées :
# chaque lettre accentuée compte pour un seul caractère.
TITLE_50 = "Précise le délai de livraison des sacs vers Sokodé"
# Ligne de corps de 72 caractères exactement.
BODY_72 = "Les clientes de Sokodé attendaient trois jours leurs sacs de beurre brut"
assert len(TITLE_50) == 50, "Erreur dans le test : TITLE_50 doit faire 50 caractères."
assert len(BODY_72) == 72, "Erreur dans le test : BODY_72 doit faire 72 caractères."


def _show(value):
    """Affiche une valeur lisible dans les messages d'échec."""
    return repr(value)


# ---------------------------------------------------------------------------
# check_commit_message
# ---------------------------------------------------------------------------


def test_message_correct_avec_corps():
    message = (
        "Ajoute la carte des points de collecte\n"
        "\n"
        "Les productrices de Bassar ne savaient pas où déposer leurs sacs.\n"
        "La carte montre les trois points ouverts le samedi.\n"
    )
    result = check_commit_message(message)
    assert result == [], (
        f"Ce message respecte les règles (titre court, ligne vide, corps), "
        f"la liste attendue est [], tu as renvoyé {_show(result)}."
    )


def test_message_correct_titre_seul():
    result = check_commit_message("Corrige le prix du savon liquide")
    assert result == [], (
        "Un titre seul, sans corps, est permis : la ligne vide n'est utile "
        f"que s'il y a un corps. Attendu [], obtenu {_show(result)}."
    )


def test_titre_de_50_caracteres_accepte():
    result = check_commit_message(TITLE_50 + "\n")
    assert result == [], (
        f"Le titre {TITLE_50!r} fait exactement 50 caractères : c'est permis "
        f"(50 au plus). Attendu [], obtenu {_show(result)}. "
        "Vérifie ta comparaison : « plus de 50 », pas « 50 ou plus »."
    )


def test_titre_de_51_caracteres_refuse():
    title = TITLE_50 + "."
    result = check_commit_message(title)
    assert result == ["titre-trop-long"], (
        f"Le titre {title!r} fait 51 caractères : attendu ['titre-trop-long'], "
        f"obtenu {_show(result)}. Compte les caractères avec len(), "
        "une lettre accentuée compte pour un."
    )


def test_titre_long_ne_compte_pas_comme_ligne_de_corps():
    title = "Ajoute " + "la liste complète des marchés du nord du Togo " * 2
    result = check_commit_message(title.strip())
    assert result == ["titre-trop-long"], (
        "Un titre de plus de 72 caractères donne seulement 'titre-trop-long' : "
        "la limite de 72 caractères concerne les lignes du corps, pas le titre. "
        f"Obtenu {_show(result)}."
    )


def test_ligne_vide_manquante():
    message = "Ajoute la page des recettes\navec la recette du savon noir au karité.\n"
    result = check_commit_message(message)
    assert result == ["ligne-vide-manquante"], (
        "La deuxième ligne n'est pas vide : Git collerait les deux lignes en un "
        f"seul titre. Attendu ['ligne-vide-manquante'], obtenu {_show(result)}."
    )


def test_deuxieme_ligne_faite_d_espaces_compte_comme_vide():
    message = "Ajoute la page des recettes\n   \nLe savon noir est très demandé.\n"
    result = check_commit_message(message)
    assert result == [], (
        "Une ligne faite seulement d'espaces compte comme une ligne vide. "
        f"Attendu [], obtenu {_show(result)}. Pense à strip()."
    )


def test_ligne_de_corps_de_72_caracteres_acceptee():
    message = "Accélère la livraison à Sokodé\n\n" + BODY_72 + "\n"
    result = check_commit_message(message)
    assert result == [], (
        "Une ligne de corps de 72 caractères exactement est permise. "
        f"Attendu [], obtenu {_show(result)}. "
        "Vérifie ta comparaison : « plus de 72 »."
    )


def test_ligne_de_corps_de_73_caracteres_refusee():
    message = "Accélère la livraison à Sokodé\n\n" + BODY_72 + ".\n"
    result = check_commit_message(message)
    assert result == ["ligne-corps-trop-longue"], (
        "Une ligne de corps de 73 caractères est trop longue. Attendu "
        f"['ligne-corps-trop-longue'], obtenu {_show(result)}."
    )


def test_ligne_trop_longue_loin_dans_le_corps_et_code_unique():
    message = (
        "Accélère la livraison à Sokodé\n"
        "\n"
        "Premier paragraphe court.\n"
        "\n"
        "Deuxième paragraphe court.\n"
        + BODY_72
        + ", et\n"
        + BODY_72
        + " cette année.\n"
    )
    result = check_commit_message(message)
    assert result == ["ligne-corps-trop-longue"], (
        "Deux lignes trop longues, loin dans le corps : le code "
        "'ligne-corps-trop-longue' doit apparaître une seule fois. "
        f"Obtenu {_show(result)}. Regardes-tu toutes les lignes du corps ?"
    )


def test_trois_problemes_dans_l_ordre():
    message = TITLE_50 + " vite\nsuite collée au titre\n" + BODY_72 + "s\n"
    result = check_commit_message(message)
    expected = ["titre-trop-long", "ligne-vide-manquante", "ligne-corps-trop-longue"]
    assert result == expected, (
        f"Ce message a les trois problèmes : attendu {expected}, dans cet ordre. "
        f"Obtenu {_show(result)}."
    )


def test_lignes_vides_au_debut_et_a_la_fin_ignorees():
    message = "\n\n  \nAjoute le formulaire de commande\n\nPour les boutiques.\n\n\n"
    result = check_commit_message(message)
    assert result == [], (
        "Comme Git, ignore les lignes vides au début et à la fin du message. "
        f"Attendu [], obtenu {_show(result)}."
    )


def test_ligne_d_espaces_a_la_fin_ignoree():
    message = (
        "Ajoute le formulaire de commande\n\nPour les boutiques.\n" + " " * 80 + "\n"
    )
    result = check_commit_message(message)
    assert result == [], (
        "La dernière ligne n'a que des espaces (80) : c'est une ligne vide de fin, "
        f"à ignorer avant de mesurer le corps. Attendu [], obtenu {_show(result)}."
    )


def test_titre_apres_lignes_vides_trop_long():
    message = "\n\n" + TITLE_50 + ".\n"
    result = check_commit_message(message)
    assert result == ["titre-trop-long"], (
        "Le titre est la première ligne non vide. Ici, il fait 51 caractères : "
        f"attendu ['titre-trop-long'], obtenu {_show(result)}."
    )


@pytest.mark.parametrize("message", ["", "\n", "  \n\n   \n"])
def test_message_vide(message):
    result = check_commit_message(message)
    assert result == ["message-vide"], (
        f"Le message {message!r} est vide : attendu ['message-vide'] seul, "
        f"obtenu {_show(result)}."
    )


# ---------------------------------------------------------------------------
# parse_conventional
# ---------------------------------------------------------------------------


def test_conventional_sans_etendue():
    title = "fix: corrige le total des ventes du jour"
    result = parse_conventional(title)
    expected = {
        "type": "fix",
        "scope": None,
        "description": "corrige le total des ventes du jour",
    }
    assert result == expected, (
        f"Pour {title!r}, attendu {expected}, obtenu {_show(result)}. "
        "Sans parenthèses, l'étendue vaut None."
    )


def test_conventional_avec_etendue():
    title = "feat(galerie): ajoute les photos du marché de Kara"
    result = parse_conventional(title)
    expected = {
        "type": "feat",
        "scope": "galerie",
        "description": "ajoute les photos du marché de Kara",
    }
    assert result == expected, (
        f"Pour {title!r}, attendu {expected}, obtenu {_show(result)}. "
        "Le type est avant la parenthèse, l'étendue entre les parenthèses."
    )


def test_conventional_garde_la_casse_du_type():
    title = "Docs(readme): ajoute les horaires de Sokodé"
    result = parse_conventional(title)
    expected = {
        "type": "Docs",
        "scope": "readme",
        "description": "ajoute les horaires de Sokodé",
    }
    assert result == expected, (
        "La casse du type est libre : garde-le tel qu'il est écrit. "
        f"Attendu {expected}, obtenu {_show(result)}."
    )


def test_conventional_description_avec_deux_points():
    title = "test: vérifie les horaires: 8 h à 17 h"
    result = parse_conventional(title)
    expected = {
        "type": "test",
        "scope": None,
        "description": "vérifie les horaires: 8 h à 17 h",
    }
    assert result == expected, (
        "Seul le premier « : » sépare le type de la description. "
        f"Attendu {expected}, obtenu {_show(result)}."
    )


def test_conventional_description_sans_espaces_au_bord():
    result = parse_conventional("docs:   précise le prix du beurre  ")
    assert result["description"] == "précise le prix du beurre", (
        "La description est renvoyée sans les espaces au bord. "
        f"Obtenu {result['description']!r}."
    )


@pytest.mark.parametrize(
    "title, reason",
    [
        ("Ajoute la galerie de photos", "il n'y a pas de « : »"),
        (": ajoute la galerie", "le type est absent"),
        ("(galerie): ajoute la galerie", "le type est absent devant l'étendue"),
        ("feat(): ajoute la galerie", "l'étendue est vide"),
        ("feat:ajoute la galerie", "il manque l'espace après « : »"),
        ("feat: ", "la description est vide"),
        ("feat:    ", "la description ne contient que des espaces"),
        ("nouvelle page: galerie", "le type contient un espace"),
        ("feat (galerie): ajoute la galerie", "le type contient un espace"),
        ("feat(page galerie): ajoute la galerie", "l'étendue contient un espace"),
        ("feat(galerie)x: ajoute la galerie", "du texte suit la parenthèse fermante"),
        ("feat(gal(erie)): ajoute la galerie", "l'étendue contient une parenthèse"),
        ("docs): corrige le lien", "la parenthèse fermante n'a pas d'ouvrante"),
    ],
)
def test_conventional_titres_refuses(title, reason):
    try:
        result = parse_conventional(title)
    except ValueError as error:
        assert str(error).strip() != "", (
            f"Pour {title!r}, ta ValueError doit avoir un message en français."
        )
        return
    pytest.fail(
        f"Le titre {title!r} est refusé car {reason} : attendu une ValueError, "
        f"tu as renvoyé {_show(result)}."
    )


# ---------------------------------------------------------------------------
# check_branch_name
# ---------------------------------------------------------------------------


@pytest.mark.parametrize(
    "name",
    ["ajout-galerie-photos", "traduction-page-ewe", "hotfix-1.0.1", "ajout-équipe"],
)
def test_branche_correcte(name):
    result = check_branch_name(name)
    assert result == [], (
        f"Le nom {name!r} est en minuscules, sans espace : attendu [], "
        f"obtenu {_show(result)}. Les chiffres, les points et les lettres "
        "accentuées minuscules sont permis."
    )


@pytest.mark.parametrize("name", ["ajout page galerie", "ajout-galerie "])
def test_branche_avec_espace(name):
    result = check_branch_name(name)
    assert result == ["espace"], (
        f"Le nom {name!r} contient un espace : attendu ['espace'], "
        f"obtenu {_show(result)}."
    )


@pytest.mark.parametrize("name", ["Ajout-Galerie", "ajout-Équipe", "koffiM"])
def test_branche_avec_majuscule(name):
    result = check_branch_name(name)
    assert result == ["majuscule"], (
        f"Le nom {name!r} contient une majuscule : attendu ['majuscule'], "
        f"obtenu {_show(result)}. Une lettre accentuée (É) compte aussi."
    )


def test_branche_espace_et_majuscule_dans_l_ordre():
    name = "Page Éleveurs"
    result = check_branch_name(name)
    assert result == ["espace", "majuscule"], (
        f"Le nom {name!r} a deux problèmes : attendu ['espace', 'majuscule'], "
        f"dans cet ordre. Obtenu {_show(result)}."
    )


@pytest.mark.parametrize("name", ["", "   "])
def test_branche_nom_vide(name):
    result = check_branch_name(name)
    assert result == ["nom-vide"], (
        f"Le nom {name!r} est vide : attendu ['nom-vide'] seul, obtenu {_show(result)}."
    )
