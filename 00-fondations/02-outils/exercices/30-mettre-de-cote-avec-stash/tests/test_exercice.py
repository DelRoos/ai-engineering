"""Tests de l'exercice « Mettre son travail de côté avec git stash »."""

import shutil
import subprocess

import pytest
from exercice import list_saved, restore_work, save_work

# Contenu de catalogue.md dans le dernier commit de la branche page-produits.
COMMITTED = "Beurre brut : 2 400 FCFA/kg\nSavon au karité : 750 FCFA\nPommade : 1 400 FCFA\n"
README = "# Coopérative de karité de Kara\n"
OIL = "Huile : 2 800 FCFA/litre\n"
HOURS = "# Kara\nOuvert le samedi\n"


@pytest.fixture(scope="session", autouse=True)
def isolated_git(tmp_path_factory):
    """Isole Git de la configuration de la machine : aucun réglage global ni système."""
    empty_config = tmp_path_factory.mktemp("config") / "gitconfig-vide"
    empty_config.write_text("", encoding="utf-8")
    with pytest.MonkeyPatch.context() as mp:
        mp.setenv("GIT_CONFIG_GLOBAL", str(empty_config))
        mp.setenv("GIT_CONFIG_NOSYSTEM", "1")
        mp.setenv("GIT_PAGER", "cat")
        mp.setenv("GIT_EDITOR", "true")
        mp.setenv("LANG", "C")
        mp.setenv("LC_ALL", "C")
        yield


def git(repo, *args):
    """Lance une commande Git de contrôle dans `repo` et renvoie sa sortie."""
    result = subprocess.run(
        ["git", *args], cwd=repo, capture_output=True, text=True, encoding="utf-8", check=True
    )
    return result.stdout


def stash_subjects(repo):
    """Lignes « On <branche>: <message> » du stash, de la plus récente à la plus ancienne."""
    return git(repo, "stash", "list", "--format=%gs").splitlines()


def stash_count(repo):
    """Nombre d'entrées du stash, lu directement avec Git."""
    return len(stash_subjects(repo))


def catalogue(repo):
    return (repo / "catalogue.md").read_text(encoding="utf-8")


def readme(repo):
    return (repo / "README.md").read_text(encoding="utf-8")


# Les dépôts de départ sont construits une seule fois, puis copiés pour chaque test :
# chaque commande Git prend un peu de temps, et les tests doivent rester rapides.


@pytest.fixture(scope="session")
def base_repos(tmp_path_factory, isolated_git):
    """Construit trois dépôts modèles : propre, avec deux entrées, prêt pour un conflit."""
    root = tmp_path_factory.mktemp("modeles")

    # Dépôt propre de Koffi : un commit sur main, un autre sur la branche page-produits.
    clean = root / "propre"
    clean.mkdir()
    git(clean, "init", "-b", "main")
    git(clean, "config", "--local", "user.name", "Koffi Mensah")
    git(clean, "config", "--local", "user.email", "koffi@example.com")
    (clean / "README.md").write_text(README, encoding="utf-8")
    (clean / "catalogue.md").write_text(
        "Beurre brut : 2 400 FCFA/kg\nSavon au karité : 750 FCFA\n", encoding="utf-8"
    )
    git(clean, "add", "README.md", "catalogue.md")
    git(clean, "commit", "-m", "Site de la coopérative")
    git(clean, "switch", "-c", "page-produits")
    (clean / "catalogue.md").write_text(COMMITTED, encoding="utf-8")
    git(clean, "commit", "-am", "Ajout de la pommade")

    # Deux entrées : stash@{1} = huile (ancienne), stash@{0} = horaires (récente).
    two = root / "deux-entrees"
    shutil.copytree(clean, two)
    (two / "catalogue.md").write_text(COMMITTED + OIL, encoding="utf-8")
    git(two, "stash", "push", "-m", "Huile en cours")
    (two / "README.md").write_text(HOURS, encoding="utf-8")
    git(two, "stash", "push", "-m", "Horaires en cours")

    # Conflit : Koffi met de côté un nouveau prix de la pommade,
    # puis Aïcha fait un commit qui change la même ligne.
    conflict = root / "conflit"
    shutil.copytree(clean, conflict)
    (conflict / "catalogue.md").write_text(COMMITTED.replace("1 400", "1 650"), encoding="utf-8")
    git(conflict, "stash", "push", "-m", "Pommade à 1 650")
    (conflict / "catalogue.md").write_text(COMMITTED.replace("1 400", "1 550"), encoding="utf-8")
    git(conflict, "commit", "-am", "Pommade à 1 550")

    return {"propre": clean, "deux-entrees": two, "conflit": conflict}


@pytest.fixture
def repo(tmp_path, base_repos):
    """Copie neuve du dépôt propre de Koffi, sur la branche page-produits."""
    return shutil.copytree(base_repos["propre"], tmp_path / "kara-site")


@pytest.fixture
def two_entries(tmp_path, base_repos):
    """Copie neuve du dépôt avec deux entrées dans le stash."""
    return shutil.copytree(base_repos["deux-entrees"], tmp_path / "kara-site")


@pytest.fixture
def conflict_repo(tmp_path, base_repos):
    """Copie neuve du dépôt où réappliquer l'entrée provoque un conflit."""
    return shutil.copytree(base_repos["conflit"], tmp_path / "kara-site")


# --------------------------------------------------------------------------- save_work


def test_save_work_met_de_cote_avec_le_message(repo):
    (repo / "catalogue.md").write_text(COMMITTED + OIL, encoding="utf-8")

    count = save_work(repo, "Prix de l'huile à confirmer")

    assert count == 1, (
        f"Après une première mise de côté, la pile doit avoir 1 entrée ; "
        f"ta fonction a renvoyé {count!r}. Renvoie le nombre d'entrées du stash."
    )
    pile = stash_subjects(repo)
    assert pile == ["On page-produits: Prix de l'huile à confirmer"], (
        f"git stash list doit montrer une entrée avec ton message ; il montre : {pile!r}. "
        "As-tu lancé git stash push avec -m et ton message ?"
    )
    assert catalogue(repo) == COMMITTED, (
        "Après la mise de côté, catalogue.md doit revenir comme au dernier commit. "
        f"Il contient encore : {catalogue(repo)!r}"
    )


def test_save_work_compte_toutes_les_entrees(repo):
    (repo / "catalogue.md").write_text(COMMITTED + "Huile\n", encoding="utf-8")
    first = save_work(repo, "Premier essai")
    (repo / "README.md").write_text(HOURS, encoding="utf-8")
    second = save_work(repo, "Horaires dans le README")

    assert (first, second) == (1, 2), (
        f"Deux mises de côté doivent renvoyer 1 puis 2 ; tu as renvoyé {first!r} puis {second!r}. "
        "Compte toutes les entrées de la pile après le push."
    )


def test_save_work_sans_u_laisse_le_fichier_non_suivi(repo):
    (repo / "catalogue.md").write_text(COMMITTED + "Huile\n", encoding="utf-8")
    (repo / "temoignages.md").write_text("Avis des clientes de Sokodé\n", encoding="utf-8")

    save_work(repo, "Catalogue seul")

    assert (repo / "temoignages.md").exists(), (
        "Sans include_untracked, le fichier non suivi temoignages.md doit rester dans le dossier. "
        "N'ajoute -u que si include_untracked vaut True."
    )
    assert catalogue(repo) == COMMITTED, "catalogue.md (suivi) doit être mis de côté."


def test_save_work_avec_u_range_le_fichier_non_suivi(repo):
    (repo / "catalogue.md").write_text(COMMITTED + "Huile\n", encoding="utf-8")
    (repo / "temoignages.md").write_text("Avis des clientes de Sokodé\n", encoding="utf-8")

    save_work(repo, "Catalogue et témoignages", include_untracked=True)

    assert not (repo / "temoignages.md").exists(), (
        "Avec include_untracked=True, temoignages.md (non suivi) doit quitter le dossier "
        "et partir dans le stash. As-tu ajouté l'option -u ?"
    )
    assert git(repo, "status", "--porcelain") == "", (
        "Avec -u, le working tree doit être complètement propre, sans « ?? »."
    )


def test_save_work_seulement_un_fichier_non_suivi(repo):
    (repo / "recettes.md").write_text("Savon noir au karité\n", encoding="utf-8")

    with pytest.raises(ValueError):
        save_work(repo, "Recettes")
    assert stash_count(repo) == 0, "Sans -u, aucune entrée ne doit être créée pour un fichier non suivi."
    assert (repo / "recettes.md").exists(), "recettes.md doit rester à sa place."

    count = save_work(repo, "Recettes", include_untracked=True)
    assert count == 1 and not (repo / "recettes.md").exists(), (
        "Avec include_untracked=True, un fichier non suivi suffit pour créer une entrée : "
        f"obtenu {count!r} entrée(s), recettes.md présent : {(repo / 'recettes.md').exists()}."
    )


def test_save_work_rien_a_mettre_de_cote(repo):
    with pytest.raises(ValueError):
        save_work(repo, "Rien du tout")
    with pytest.raises(ValueError):
        save_work(repo, "Rien du tout", include_untracked=True)
    assert stash_count(repo) == 0, "Un working tree propre ne doit créer aucune entrée."


@pytest.mark.parametrize("message", ["", "   "])
def test_save_work_message_vide(repo, message):
    (repo / "catalogue.md").write_text(COMMITTED + "Huile\n", encoding="utf-8")

    with pytest.raises(ValueError):
        save_work(repo, message)
    assert stash_count(repo) == 0 and catalogue(repo) == COMMITTED + "Huile\n", (
        f"Avec le message {message!r}, la fonction doit refuser AVANT de mettre de côté : "
        "le travail doit rester dans catalogue.md et le stash rester vide."
    )


# --------------------------------------------------------------------------- list_saved


def test_list_saved_pile_vide(repo):
    assert list_saved(repo) == [], (
        f"Un stash vide doit donner une liste vide ; obtenu : {list_saved(repo)!r}"
    )


def test_list_saved_ordre_et_messages(repo):
    messages = ["Prix du beurre", "Photos : foire de Kara", "Horaires du magasin"]
    for i, message in enumerate(messages):
        (repo / "catalogue.md").write_text(COMMITTED + f"Ligne {i}\n", encoding="utf-8")
        git(repo, "stash", "push", "-m", message)

    got = list_saved(repo)
    expected = list(reversed(messages))
    assert got == expected, (
        f"Attendu, de la plus récente à la plus ancienne : {expected!r} ; obtenu : {got!r}. "
        "Garde seulement le message (sans « stash@{0}: On page-produits: ») et l'ordre de git stash list."
    )


# --------------------------------------------------------------------------- restore_work


def test_restore_work_par_defaut_pop_la_plus_recente(two_entries):
    remaining = restore_work(two_entries)

    assert readme(two_entries) == HOURS, (
        "Sans index, c'est stash@{0} (la plus récente, les horaires) qui doit revenir dans README.md."
    )
    assert catalogue(two_entries) == COMMITTED, (
        "L'entrée de l'huile (stash@{1}) ne doit pas être appliquée."
    )
    pile = stash_subjects(two_entries)
    assert remaining == 1 and pile == ["On page-produits: Huile en cours"], (
        "Par défaut (keep=False), l'entrée appliquée doit quitter la pile (pop). "
        f"Renvoyé : {remaining!r} ; pile : {pile!r}"
    )


def test_restore_work_keep_garde_l_entree(two_entries):
    remaining = restore_work(two_entries, index=0, keep=True)

    assert readme(two_entries) == HOURS, (
        "Avec keep=True, l'entrée doit quand même être appliquée sur README.md."
    )
    count = stash_count(two_entries)
    assert remaining == 2 and count == 2, (
        "Avec keep=True, l'entrée doit rester dans la pile (apply, pas pop). "
        f"Renvoyé : {remaining!r} ; entrées dans git stash list : {count}"
    )


def test_restore_work_index_1(two_entries):
    remaining = restore_work(two_entries, index=1)

    assert catalogue(two_entries) == COMMITTED + OIL, (
        "index=1 doit appliquer stash@{1}, l'entrée la plus ancienne (l'huile). "
        f"catalogue.md contient : {catalogue(two_entries)!r}"
    )
    assert readme(two_entries) == README, (
        "stash@{0} (les horaires) ne doit pas être appliquée quand index=1."
    )
    pile = stash_subjects(two_entries)
    assert remaining == 1 and pile == ["On page-produits: Horaires en cours"], (
        f"C'est stash@{{1}} qui doit quitter la pile ; il doit rester les horaires. Pile : {pile!r}"
    )


def test_restore_work_index_1_keep(two_entries):
    remaining = restore_work(two_entries, index=1, keep=True)

    assert catalogue(two_entries) == COMMITTED + OIL and readme(two_entries) == README, (
        "index=1, keep=True doit appliquer l'entrée de l'huile, et elle seule."
    )
    pile = stash_subjects(two_entries)
    assert remaining == 2 and pile == [
        "On page-produits: Horaires en cours",
        "On page-produits: Huile en cours",
    ], f"Avec keep=True, les deux entrées doivent rester ; renvoyé : {remaining!r} ; pile : {pile!r}"


def test_restore_work_rend_le_fichier_non_suivi(repo):
    (repo / "recettes.md").write_text("Savon noir au karité\n", encoding="utf-8")
    git(repo, "stash", "push", "-u", "-m", "Recettes")

    remaining = restore_work(repo)

    assert (repo / "recettes.md").read_text(encoding="utf-8") == "Savon noir au karité\n", (
        "restore_work doit faire revenir le fichier non suivi mis de côté avec -u."
    )
    assert remaining == 0, f"Après un pop réussi, la pile doit être vide ; renvoyé : {remaining!r}"


@pytest.mark.parametrize("index", [2, -1])
def test_restore_work_entree_inexistante(two_entries, index):
    with pytest.raises(ValueError, match="n'existe pas"):
        restore_work(two_entries, index=index)
    assert catalogue(two_entries) == COMMITTED and readme(two_entries) == README, (
        f"Avec index={index}, aucune entrée ne doit être appliquée."
    )
    assert stash_count(two_entries) == 2, (
        f"Avec index={index}, la pile doit garder ses 2 entrées."
    )


def test_restore_work_pile_vide(repo):
    with pytest.raises(ValueError, match="n'existe pas"):
        restore_work(repo)


@pytest.mark.parametrize("keep", [False, True])
def test_restore_work_conflit_garde_l_entree(conflict_repo, keep):
    with pytest.raises(ValueError, match="gardée"):
        restore_work(conflict_repo, keep=keep)

    pile = stash_subjects(conflict_repo)
    assert pile == ["On page-produits: Pommade à 1 650"], (
        "Après un conflit, l'entrée doit rester dans la pile, comme ton message d'erreur l'annonce. "
        f"Pile : {pile!r}. Ne fais pas git stash drop si Git a échoué."
    )
    conflicts = git(conflict_repo, "diff", "--name-only", "--diff-filter=U").split()
    assert conflicts == ["catalogue.md"], (
        "Git doit laisser catalogue.md en conflit pour que tu le résolves ; "
        f"fichiers en conflit : {conflicts!r}"
    )
