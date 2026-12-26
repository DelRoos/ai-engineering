"""Tests de l'exercice « Retrouver un commit perdu et chercher dans une version passée ».

Les dépôts de départ sont construits une seule fois, puis copiés pour chaque test.
Les tests vérifient l'état du dépôt (hash, branches, fichiers), jamais le texte des messages de Git.
"""

import shutil
import subprocess

import pytest
from exercice import grep_in_version, recover_commit

# Contenu des fichiers de la scène git grep.
CATALOGUE_V1 = "Beurre brut : 2 500 FCFA/kg\nHuile de karité : 1 200 FCFA le litre\n"
CATALOGUE_NOW = "Beurre brut : 2 500 FCFA/kg\nHuile de karité : 1 350 FCFA le litre\n"
ACCUEIL = "Bienvenue à la coopérative de Kara.\nPromotion : l'huile à 1 200 FCFA ce mois-ci.\n"
PRIX_PY = "OIL_PRICE = 1200  # prix de l'huile en FCFA\nBUTTER_PRICE = 2500  # prix du beurre en FCFA\n"
NOTES = "Idée : huile à 1 200 FCFA pour les écoles de Sokodé\n"


@pytest.fixture(scope="session", autouse=True)
def isolated_git(tmp_path_factory):
    """Isole Git de la configuration de la machine : aucun réglage, aucun éditeur, aucune saisie."""
    empty_config = tmp_path_factory.mktemp("config") / "gitconfig-vide"
    empty_config.write_text("", encoding="utf-8")
    with pytest.MonkeyPatch.context() as mp:
        mp.setenv("GIT_CONFIG_GLOBAL", str(empty_config))
        mp.setenv("GIT_CONFIG_NOSYSTEM", "1")
        mp.setenv("GIT_PAGER", "cat")
        mp.setenv("GIT_EDITOR", "true")
        mp.setenv("LANG", "C")
        mp.setenv("LC_ALL", "C")
        for name in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE"):
            mp.delenv(name, raising=False)
        yield


def git(repo, *args):
    """Lance une commande Git de contrôle dans `repo` et renvoie sa sortie (erreur si Git échoue)."""
    result = subprocess.run(
        ["git", *args], cwd=repo, capture_output=True, text=True, encoding="utf-8", check=True
    )
    return result.stdout.strip()


def new_repo(root, name, user, email):
    """Crée un dépôt neuf sur main, avec une identité locale au dépôt."""
    repo = root / name
    repo.mkdir()
    git(repo, "init", "-q", "-b", "main")
    # Identité locale au dépôt : comme git config --local, sans deux appels de plus à Git.
    with (repo / ".git" / "config").open("a", encoding="utf-8") as config:
        config.write(f"[user]\n\tname = {user}\n\temail = {email}\n")
    return repo


def commit_file(repo, filename, content, message):
    """Écrit `content` dans `filename`, puis fait un commit avec `message`."""
    path = repo / filename
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content, encoding="utf-8")
    git(repo, "add", filename)
    git(repo, "commit", "-q", "-m", message)


def refs(repo):
    """Toutes les branches et tous les tags, avec leur commit : un ensemble de lignes."""
    return set(git(repo, "for-each-ref", "--format=%(refname) %(objectname)").splitlines())


def status(repo):
    """Branche active et fichiers modifiés ou non suivis (git status --porcelain -b)."""
    return git(repo, "status", "--porcelain", "-b")


# ---------------------------------------------------------------------------
# Les scènes, construites une seule fois
# ---------------------------------------------------------------------------


def build_reflog_scene(root):
    """Koffi perd deux fois ses horaires (reset --hard), Aïcha supprime sa galerie (branch -D).

    Reflog de HEAD à la fin, de la plus récente à la plus ancienne entrée :
    0 checkout vers main ; 1 commit « Galerie photos du marché » ; 2 checkout vers page-galerie ;
    3 commit « Tarifs de livraison » ; 4 reset ; 5 commit « Horaires du marché » (13 h) ;
    6 reset ; 7 commit « Horaires du marché » (12 h) ; 8 commit catalogue ; 9 premier commit.
    La branche brouillon pointe sur le commit du catalogue. HEAD est sur main.
    """
    repo = new_repo(root, "kara-reflog", "Koffi Mensah", "koffi@example.com")
    commit_file(repo, "README.md", "# Coopérative de karité de Kara\n", "Site de la coopérative de Kara")
    commit_file(repo, "catalogue.md", "Beurre brut : 2 500 FCFA/kg\n", "Ajout du beurre au catalogue")
    commit_file(repo, "horaires.md", "Marché de Kara : samedi, de 7 h à 12 h\n", "Horaires du marché")
    old_hours = git(repo, "rev-parse", "HEAD")
    git(repo, "reset", "-q", "--hard", "HEAD~1")
    commit_file(repo, "horaires.md", "Marché de Kara : samedi, de 7 h à 13 h\n", "Horaires du marché")
    hours = git(repo, "rev-parse", "HEAD")
    git(repo, "reset", "-q", "--hard", "HEAD~1")
    git(repo, "branch", "brouillon")
    commit_file(repo, "livraison.md", "Livraison à Lomé : 1 500 FCFA\n", "Tarifs de livraison")
    git(repo, "switch", "-q", "-c", "page-galerie")
    commit_file(repo, "galerie.md", "Photos du marché de Kara\n", "Galerie photos du marché")
    gallery = git(repo, "rev-parse", "HEAD")
    git(repo, "switch", "-q", "main")
    git(repo, "branch", "-q", "-D", "page-galerie")
    main = git(repo, "rev-parse", "main")
    return {"repo": repo, "old_hours": old_hours, "hours": hours, "gallery": gallery, "main": main}


def build_grep_scene(root):
    """Aïcha publie la version v1.0 (huile à 1 200 FCFA), puis change le prix dans le catalogue.

    Le dossier contient aussi notes.md, jamais ajouté (non suivi).
    """
    repo = new_repo(root, "kara-git-grep", "Aïcha Diallo", "aicha@example.com")
    files = {
        "README.md": "# Coopérative de karité de Kara\n",
        "catalogue.md": CATALOGUE_V1,
        "pages/accueil.md": ACCUEIL,
        "prix.py": PRIX_PY,
    }
    (repo / "pages").mkdir()
    for filename, content in files.items():
        (repo / filename).write_text(content, encoding="utf-8")
    git(repo, "add", ".")
    git(repo, "commit", "-q", "-m", "Premières pages du site")
    git(repo, "tag", "v1.0")
    first = git(repo, "rev-parse", "HEAD")
    (repo / "catalogue.md").write_text(CATALOGUE_NOW, encoding="utf-8")
    git(repo, "commit", "-q", "-am", "Prix de l'huile : 1 350 FCFA")
    (repo / "notes.md").write_text(NOTES, encoding="utf-8")
    return {"repo": repo, "v1": first}


@pytest.fixture(scope="session")
def templates(tmp_path_factory, isolated_git):
    """Construit chaque scène une seule fois : chaque test en reçoit une copie neuve.

    Une commande Git peut prendre un dixième de seconde sur certains PC :
    copier un dossier est bien plus rapide que de refaire tous les commits.
    """
    root = tmp_path_factory.mktemp("modeles")
    return {"reflog": build_reflog_scene(root), "grep": build_grep_scene(root)}


def _copy(scene, tmp_path):
    copy = dict(scene)
    copy["repo"] = shutil.copytree(scene["repo"], tmp_path / scene["repo"].name)
    return copy


@pytest.fixture
def reflog_scene(templates, tmp_path):
    """Copie neuve de la scène du reflog."""
    return _copy(templates["reflog"], tmp_path)


@pytest.fixture
def grep_scene(templates, tmp_path):
    """Copie neuve de la scène de git grep."""
    return _copy(templates["grep"], tmp_path)


# ---------------------------------------------------------------------------
# recover_commit
# ---------------------------------------------------------------------------


def test_recupere_le_commit_efface_par_reset(reflog_scene):
    repo = reflog_scene["repo"]
    hours = reflog_scene["hours"]
    # Travail en cours que la fonction ne doit pas toucher.
    (repo / "catalogue.md").write_text("Beurre brut : 2 700 FCFA/kg\n", encoding="utf-8")
    (repo / "idees.txt").write_text("Vendre à Sokodé\n", encoding="utf-8")
    refs_before = refs(repo)
    status_before = status(repo)

    result = recover_commit(repo, "Horaires du marché", "recup-horaires")

    assert result != reflog_scene["main"], (
        "Tu as renvoyé le commit où se trouve HEAD maintenant (HEAD@{0}), pas le commit perdu. "
        "Parcours les entrées du reflog et garde celle dont le titre est « Horaires du marché »."
    )
    assert result != reflog_scene["old_hours"], (
        "Deux entrées du reflog ont pour titre « Horaires du marché ». Tu as pris la plus ancienne "
        "(7 h à 12 h). Il faut la plus récente, la première en partant du haut du reflog."
    )
    assert result == hours, (
        f"recover_commit doit renvoyer le hash complet du commit perdu ({hours}). "
        f"Tu as renvoyé {result!r}."
    )
    refs_after = refs(repo)
    added = refs_after - refs_before
    assert added == {f"refs/heads/recup-horaires {hours}"}, (
        "La fonction doit créer une seule branche, recup-horaires, posée sur le commit perdu "
        f"({hours[:7]}). Branches ajoutées ou déplacées : {sorted(added) or 'aucune'}."
    )
    assert refs_before <= refs_after, (
        "Une branche existante a bougé ou disparu. La fonction ne doit rien effacer ni déplacer : "
        "elle pose seulement une nouvelle branche avec git branch <nom> <hash>."
    )
    status_after = status(repo)
    assert status_after == status_before, (
        "La branche active ou le dossier de travail ont changé. Crée la branche sans t'y placer "
        "(pas de git switch, pas de git reset) : Koffi reste sur main, avec son travail en cours.\n"
        f"Avant :\n{status_before}\nAprès :\n{status_after}"
    )
    assert (repo / "catalogue.md").read_text(encoding="utf-8") == "Beurre brut : 2 700 FCFA/kg\n", (
        "La modification en cours de catalogue.md a été perdue."
    )
    assert not (repo / "horaires.md").exists(), (
        "horaires.md est revenu sur le disque : la fonction a changé de branche ou fait un reset. "
        "Elle doit seulement créer la branche."
    )


def test_recupere_une_branche_supprimee(reflog_scene):
    repo = reflog_scene["repo"]
    gallery = reflog_scene["gallery"]
    refs_before = refs(repo)

    result = recover_commit(repo, "Galerie photos du marché", "page-galerie")

    assert result == gallery, (
        f"Le commit de la galerie supprimée avec git branch -D est {gallery[:7]}…, "
        f"tu as renvoyé {result!r}. Cherche son titre dans le reflog de HEAD."
    )
    added = refs(repo) - refs_before
    assert added == {f"refs/heads/page-galerie {gallery}"}, (
        "La branche page-galerie doit être recréée sur le commit de la galerie. "
        f"Branches ajoutées ou déplacées : {sorted(added) or 'aucune'}."
    )
    assert status(repo).splitlines()[0] == "## main", (
        "Après la récupération, tu dois rester sur main : git branch <nom> <hash> ne change pas de branche."
    )
    assert not (repo / "galerie.md").exists(), (
        "galerie.md est apparu sur le disque : la fonction ne doit pas changer de branche."
    )


def test_titre_absent_leve_valueerror(reflog_scene):
    repo = reflog_scene["repo"]
    refs_before = refs(repo)

    cases = [
        ("Horaires", "« Horaires » n'est que le début du titre « Horaires du marché »"),
        ("Horaires du marché de Kara", "aucun commit n'a exactement ce titre"),
        ("reset: moving to HEAD~1", "c'est le texte d'une action du reflog, pas le titre d'un commit"),
    ]
    for message, why in cases:
        with pytest.raises(ValueError):
            recover_commit(repo, message, "recup")
            pytest.fail(
                f"recover_commit(repo, {message!r}, 'recup') devait lever ValueError : {why}. "
                "Compare le titre de chaque entrée au message avec ==, pas avec in."
            )
    assert refs(repo) == refs_before, (
        "Quand le titre n'est pas trouvé, aucune branche ne doit être créée ni déplacée."
    )


def test_branche_existante_leve_valueerror(reflog_scene):
    repo = reflog_scene["repo"]
    refs_before = refs(repo)

    for name in ("brouillon", "main"):
        with pytest.raises(ValueError):
            recover_commit(repo, "Horaires du marché", name)
            pytest.fail(
                f"La branche {name} existe déjà : recover_commit doit lever ValueError "
                "au lieu de la déplacer ou de l'écraser."
            )
    assert refs(repo) == refs_before, (
        "Une branche existante a bougé : n'utilise pas git branch -f, et vérifie d'abord "
        "avec git branch --list que le nom est libre."
    )


def test_nom_de_branche_refuse_par_git(reflog_scene):
    repo = reflog_scene["repo"]
    refs_before = refs(repo)

    with pytest.raises(ValueError):
        recover_commit(repo, "Horaires du marché", "recup horaires")
        pytest.fail(
            "Git refuse un nom de branche avec une espace. Si git branch échoue "
            "(returncode différent de 0), lève ValueError au lieu de renvoyer le hash."
        )
    assert refs(repo) == refs_before, "Aucune branche ne doit être créée."


# ---------------------------------------------------------------------------
# grep_in_version
# ---------------------------------------------------------------------------


def test_cherche_dans_la_version_v1(grep_scene):
    repo = grep_scene["repo"]

    result = grep_in_version(repo, "1 200", "v1.0")

    expected = [
        ("catalogue.md", 2, "Huile de karité : 1 200 FCFA le litre"),
        ("pages/accueil.md", 2, "Promotion : l'huile à 1 200 FCFA ce mois-ci."),
    ]
    assert result == expected, (
        "grep_in_version(repo, '1 200', 'v1.0') doit renvoyer, dans l'ordre de Git :\n"
        f"{expected}\nTu as renvoyé :\n{result!r}\n"
        "Pistes : retire le préfixe « v1.0: » du nom de fichier ; convertis le numéro de ligne "
        "avec int() ; le texte contient « : », ne coupe qu'aux deux premiers."
    )


def test_version_actuelle_differente_et_disque_ignore(grep_scene):
    repo = grep_scene["repo"]
    # Aïcha corrige la page d'accueil sur le disque, sans commit.
    (repo / "pages/accueil.md").write_text(ACCUEIL.replace("1 200", "1 350"), encoding="utf-8")
    status_before = status(repo)

    result = grep_in_version(repo, "1 200", "HEAD")

    expected = [("pages/accueil.md", 2, "Promotion : l'huile à 1 200 FCFA ce mois-ci.")]
    paths = [match[0] for match in result] if isinstance(result, list) else result
    assert "notes.md" not in paths, (
        "notes.md n'a jamais été ajouté (non suivi) : il n'est dans aucun commit. "
        "Utilise git grep, pas grep -r ni la lecture des fichiers du disque."
    )
    assert "catalogue.md" not in paths, (
        "Dans HEAD, catalogue.md dit 1 350 FCFA : il ne contient plus 1 200. "
        "As-tu cherché dans la mauvaise version ?"
    )
    assert result == expected, (
        f"Dans HEAD, seule la page d'accueil contient « 1 200 » : attendu {expected}, obtenu {result!r}. "
        "La version du commit compte, pas le fichier modifié sur le disque : "
        "donne le commit à git grep, après le motif."
    )
    assert status(repo) == status_before, (
        "Chercher ne doit rien changer au dépôt : ni la branche active, ni les fichiers du disque. "
        "Ne fais pas de git switch ni de git checkout vers la version : git grep la lit directement."
    )


def test_hash_court_et_motif_regex(grep_scene):
    repo = grep_scene["repo"]
    short = grep_scene["v1"][:7]

    result = grep_in_version(repo, "^OIL", short)

    expected = [("prix.py", 1, "OIL_PRICE = 1200  # prix de l'huile en FCFA")]
    assert result == expected, (
        f"Avec le hash court {short} et le motif « ^OIL » (début de ligne), attendu {expected}, "
        f"obtenu {result!r}. Le préfixe à retirer est « {short}: », le commit tel que tu l'as reçu."
    )
    full = grep_scene["v1"]
    result = grep_in_version(repo, "FCFA/kg", full)
    assert result == [("catalogue.md", 1, "Beurre brut : 2 500 FCFA/kg")], (
        f"Avec le hash complet, attendu [('catalogue.md', 1, 'Beurre brut : 2 500 FCFA/kg')], "
        f"obtenu {result!r}."
    )


def test_rien_trouve_renvoie_une_liste_vide(grep_scene):
    repo = grep_scene["repo"]

    result = grep_in_version(repo, "1 350", "v1.0")
    assert result == [], (
        "Dans v1.0, aucun fichier ne contient « 1 350 » (le prix a changé après). "
        "git grep sort alors avec le code 1 : renvoie une liste vide, sans lever d'erreur. "
        f"Obtenu : {result!r}"
    )
    result = grep_in_version(repo, "Sokod", "HEAD")
    assert result == [], (
        "« Sokod » n'est que dans notes.md, un fichier non suivi : il n'est dans aucun commit. "
        f"Attendu [], obtenu {result!r}."
    )


def test_commit_inexistant_leve_valueerror(grep_scene):
    repo = grep_scene["repo"]

    cases = [
        ("v2.0", "le tag v2.0 n'existe pas"),
        ("f" * 40, "aucun commit n'a ce hash"),
        ("catalogue.md", "c'est un fichier, pas un commit : git grep le prendrait pour un chemin"),
    ]
    for commit, why in cases:
        with pytest.raises(ValueError):
            grep_in_version(repo, "1 200", commit)
            pytest.fail(
                f"grep_in_version(repo, '1 200', {commit!r}) devait lever ValueError : {why}. "
                "Vérifie d'abord le commit avec git rev-parse --verify <commit>^{commit}."
            )


def test_motif_invalide_leve_valueerror(grep_scene):
    repo = grep_scene["repo"]

    with pytest.raises(ValueError):
        grep_in_version(repo, "[", "v1.0")
        pytest.fail(
            "Le motif « [ » est refusé par git grep, qui sort avec un code autre que 0 et 1. "
            "Seul le code 1 veut dire « rien trouvé » : pour les autres, lève ValueError."
        )
