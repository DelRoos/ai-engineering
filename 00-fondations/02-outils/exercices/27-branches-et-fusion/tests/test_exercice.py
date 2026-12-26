"""Tests de l'exercice « Une branche pour la page, puis retour dans main »."""

import shutil
import subprocess

import pytest
from exercice import delete_merged_branch, merge_into_main, start_feature


@pytest.fixture(scope="session", autouse=True)
def git_isole(tmp_path_factory):
    """Isole Git de la configuration de la machine : aucun éditeur, aucun pager."""
    global_config = tmp_path_factory.mktemp("config") / "gitconfig-vide"
    global_config.write_text("", encoding="utf-8")
    with pytest.MonkeyPatch.context() as mp:
        mp.setenv("GIT_CONFIG_GLOBAL", str(global_config))
        mp.setenv("GIT_CONFIG_NOSYSTEM", "1")
        mp.setenv("GIT_PAGER", "cat")
        mp.setenv("GIT_EDITOR", "true")
        mp.setenv("LANG", "C")
        mp.setenv("LC_ALL", "C")
        yield


def git(repo, *args):
    """Lance une commande Git dans le dépôt de test et renvoie sa sortie."""
    result = subprocess.run(
        ["git", *args], cwd=repo, capture_output=True, text=True, encoding="utf-8", check=True
    )
    return result.stdout.strip()


def commit_file(repo, filename, text, message):
    """Écrit un fichier dans le dépôt de test et l'enregistre dans un commit."""
    (repo / filename).write_text(text, encoding="utf-8")
    git(repo, "add", filename)
    git(repo, "commit", "-q", "-m", message)


def _loose_refs(repo):
    """Dossier des branches si Git les range en petits fichiers (cas courant), sinon None.

    Lire ces fichiers évite de lancer Git à chaque vérification : les tests vont plus vite.
    Si Git range ses branches autrement (packed-refs, reftable), on lui pose la question.
    """
    heads = repo / ".git" / "refs" / "heads"
    if heads.is_dir() and not (repo / ".git" / "packed-refs").exists():
        return heads
    return None


def branches(repo):
    """Liste triée des branches du dépôt de test."""
    heads = _loose_refs(repo)
    if heads is not None:
        return sorted(p.relative_to(heads).as_posix() for p in heads.rglob("*") if p.is_file())
    return sorted(git(repo, "branch", "--format=%(refname:short)").splitlines())


def current(repo):
    """Nom de la branche courante du dépôt de test."""
    head = (repo / ".git" / "HEAD").read_text(encoding="utf-8").strip()
    if _loose_refs(repo) is not None and head.startswith("ref: refs/heads/"):
        return head.removeprefix("ref: refs/heads/")
    return git(repo, "symbolic-ref", "--short", "HEAD")


def head_of(repo, branch):
    """Hash complet du commit pointé par la branche `branch`."""
    heads = _loose_refs(repo)
    if heads is not None and (heads / branch).is_file():
        return (heads / branch).read_text(encoding="utf-8").strip()
    return git(repo, "rev-parse", branch)


@pytest.fixture(scope="session")
def model_repo(git_isole, tmp_path_factory):
    """Dépôt modèle sur main, avec deux commits d'Aïcha (créé une seule fois)."""
    path = tmp_path_factory.mktemp("modele") / "site-kara"
    path.mkdir()
    git(path, "init", "-q", "-b", "main")
    git(path, "config", "--local", "user.name", "Aïcha Diallo")
    git(path, "config", "--local", "user.email", "aicha@example.com")
    commit_file(path, "README.md", "# Coopérative de karité de Kara\n", "Initialisation du site")
    commit_file(path, "catalogue.md", "Beurre brut : 2 500 FCFA/kg\n", "Ajout du catalogue")
    return path


@pytest.fixture
def repo(model_repo, tmp_path):
    """Copie neuve du dépôt modèle pour chaque test : les tests ne se gênent pas."""
    path = tmp_path / "site-kara"
    shutil.copytree(model_repo, path)
    return path


# --- start_feature -----------------------------------------------------------


def test_start_feature_cree_la_branche_et_bascule_dessus(repo):
    main_before = head_of(repo, "main")
    result = start_feature(repo, "page-recettes")

    assert current(repo) == "page-recettes", (
        f"Après start_feature, la branche courante doit être 'page-recettes', obtenu : {current(repo)!r}. "
        "As-tu basculé sur la branche (git switch -c) et pas seulement créé la branche ?"
    )
    assert result == "page-recettes", (
        f"start_feature doit renvoyer le nom de la branche courante 'page-recettes', obtenu : {result!r}."
    )
    assert branches(repo) == ["main", "page-recettes"], (
        f"Le dépôt doit contenir main et page-recettes, obtenu : {branches(repo)}."
    )
    assert head_of(repo, "page-recettes") == main_before, (
        "La nouvelle branche doit pointer sur le commit où tu étais (le bout de main)."
    )
    assert head_of(repo, "main") == main_before, "Créer une branche ne doit pas faire bouger main."


def test_start_feature_part_du_commit_courant(repo):
    git(repo, "switch", "-q", "-c", "prix-2028")
    commit_file(repo, "tarifs.md", "Savon : 900 FCFA\n", "Ajout des tarifs")
    tip = head_of(repo, "prix-2028")

    result = start_feature(repo, "prix-2028-photos")

    assert result == "prix-2028-photos" == current(repo), (
        f"La branche courante doit être 'prix-2028-photos', obtenu : {current(repo)!r} (renvoyé : {result!r})."
    )
    assert head_of(repo, "prix-2028-photos") == tip, (
        "La nouvelle branche doit partir du commit courant (bout de prix-2028), pas forcément de main."
    )


def test_start_feature_refuse_une_branche_qui_existe(repo):
    git(repo, "branch", "page-equipe")
    with pytest.raises(ValueError):
        start_feature(repo, "page-equipe")
    assert current(repo) == "main", (
        f"Après un refus, tu dois rester sur main, obtenu : {current(repo)!r}. "
        "Vérifie que la branche existe AVANT de lancer git switch."
    )
    with pytest.raises(ValueError):
        start_feature(repo, "main")
    assert branches(repo) == ["main", "page-equipe"], f"Aucune branche ne doit être ajoutée, obtenu : {branches(repo)}."


@pytest.mark.parametrize("bad_name", ["", "   ", "page equipe", "page-equipe\n"])
def test_start_feature_refuse_un_nom_invalide(repo, bad_name):
    with pytest.raises(ValueError):
        start_feature(repo, bad_name)
    assert branches(repo) == ["main"], (
        f"Avec le nom {bad_name!r}, aucune branche ne doit être créée, obtenu : {branches(repo)}."
    )


def test_start_feature_refuse_un_dossier_sans_depot(tmp_path):
    folder = tmp_path / "pas-un-depot"
    folder.mkdir()
    with pytest.raises(ValueError):
        start_feature(folder, "page-recettes")



def test_start_feature_refuse_un_sous_dossier_du_depot(repo):
    folder = repo / "images"
    folder.mkdir()
    branches_before = branches(repo)
    with pytest.raises(ValueError):
        start_feature(folder, "page-recettes")
    assert branches(repo) == branches_before, (
        "images/ n'a pas de dossier .git : c'est un simple sous-dossier du dépôt. "
        "Git remonte alors jusqu'au dépôt parent et y crée la branche. "
        "Piste : vérifie que repo_dir contient lui-même un dossier .git, avant toute commande Git."
    )

# --- merge_into_main ---------------------------------------------------------


def test_merge_fast_forward_quand_main_na_pas_bouge(repo):
    git(repo, "switch", "-q", "-c", "page-recettes")
    commit_file(repo, "recettes.md", "Savon maison au karité\n", "Ajout de la page recettes")
    commit_file(repo, "recettes.md", "Savon maison au karité\nBaume pour les lèvres\n", "Ajout du baume")
    tip = head_of(repo, "page-recettes")

    # Aïcha est encore sur sa branche quand elle appelle la fonction.
    result = merge_into_main(repo, "page-recettes")

    assert current(repo) == "main", (
        f"Après la fusion, tu dois être sur main (la branche qui reçoit), obtenu : {current(repo)!r}."
    )
    assert head_of(repo, "main") == tip, (
        "Après un fast-forward, main doit pointer sur le bout de page-recettes. "
        "As-tu fusionné dans le bon sens (git switch main, puis git merge page-recettes) ?"
    )
    assert head_of(repo, "page-recettes") == tip, "La fusion ne doit pas modifier la branche ramenée."
    assert result.get("merge_type") == "fast-forward", (
        f"main n'avait pas bougé : merge_type doit valoir 'fast-forward', obtenu : {result.get('merge_type')!r}."
    )
    assert result.get("parent_count") == 1, (
        f"Après un fast-forward, le bout de main a un seul parent, obtenu : {result.get('parent_count')!r}. "
        "As-tu ajouté --no-ff alors que no_ff vaut False ?"
    )
    assert result.get("main_hash") == tip, (
        f"main_hash doit être le hash de main après fusion ({tip}), obtenu : {result.get('main_hash')!r}."
    )
    assert git(repo, "rev-list", "--count", "main") == "4", "Un fast-forward ne crée aucun nouveau commit."
    assert (repo / "recettes.md").is_file(), "Sur main, le fichier recettes.md doit maintenant être présent."


def test_merge_no_ff_cree_un_merge_commit(repo):
    main_before = head_of(repo, "main")
    git(repo, "switch", "-q", "-c", "page-equipe")
    commit_file(repo, "equipe.md", "Présidente : Mme Essowè\n", "Ajout de la page équipe")
    tip = head_of(repo, "page-equipe")
    git(repo, "switch", "-q", "main")

    result = merge_into_main(repo, "page-equipe", no_ff=True)

    parents = git(repo, "log", "-1", "--format=%P", "main").split()
    assert parents == [main_before, tip], (
        "Avec no_ff=True, main doit finir sur un merge commit dont les parents sont "
        f"l'ancien main puis page-equipe. Parents obtenus : {parents}. As-tu passé --no-ff à git merge ?"
    )
    assert result.get("merge_type") == "merge-commit", (
        f"Avec --no-ff, merge_type doit valoir 'merge-commit', obtenu : {result.get('merge_type')!r}."
    )
    assert result.get("parent_count") == 2, (
        f"Le merge commit a deux parents, obtenu : {result.get('parent_count')!r}."
    )
    assert result.get("main_hash") == head_of(repo, "main"), (
        f"main_hash doit être le hash du merge commit, obtenu : {result.get('main_hash')!r}."
    )
    subject = git(repo, "log", "-1", "--format=%s", "main")
    assert subject == "Fusion de la branche page-equipe", (
        f"Le message du merge commit doit être 'Fusion de la branche page-equipe', obtenu : {subject!r}. "
        "Donne-le avec -m."
    )
    assert head_of(repo, "page-equipe") == tip, "La fusion ne doit pas modifier la branche ramenée."


def test_merge_commit_quand_les_deux_branches_ont_avance(repo):
    main_start = head_of(repo, "main")
    git(repo, "switch", "-q", "-c", "prix-2028")
    commit_file(repo, "tarifs.md", "Pot de 500 g : 2 800 FCFA\n", "Ajout des tarifs 2028")
    tip = head_of(repo, "prix-2028")
    git(repo, "switch", "-q", "main")
    commit_file(repo, "horaires.md", "Ouvert du lundi au samedi\n", "Ajout des horaires")
    main_before = head_of(repo, "main")
    git(repo, "switch", "-q", "prix-2028")

    result = merge_into_main(repo, "prix-2028")

    assert current(repo) == "main", f"Après la fusion, tu dois être sur main, obtenu : {current(repo)!r}."
    parents = git(repo, "log", "-1", "--format=%P", "main").split()
    assert parents == [main_before, tip], (
        "Les deux branches avaient avancé : main doit finir sur un merge commit dont les parents sont "
        f"l'ancien main puis prix-2028. Parents obtenus : {parents}. As-tu fusionné dans le bon sens ?"
    )
    assert head_of(repo, "prix-2028") == tip, (
        "prix-2028 ne doit pas bouger : la fusion modifie seulement main, la branche qui reçoit."
    )
    assert result.get("merge_type") == "merge-commit", (
        f"Sans --no-ff mais avec deux branches qui ont avancé, merge_type vaut 'merge-commit', "
        f"obtenu : {result.get('merge_type')!r}. Déduis le type du nombre de parents, pas de l'option no_ff."
    )
    assert result.get("parent_count") == 2, f"Le merge commit a deux parents, obtenu : {result.get('parent_count')!r}."
    assert result.get("main_hash") == head_of(repo, "main") != main_start, "main_hash doit être le nouveau bout de main."
    assert (repo / "tarifs.md").is_file() and (repo / "horaires.md").is_file(), (
        "Sur main, après la fusion, tarifs.md et horaires.md doivent être présents."
    )


def test_merge_refuse_les_cas_impossibles(repo, tmp_path):
    main_before = head_of(repo, "main")
    with pytest.raises(ValueError):
        merge_into_main(repo, "main")
    with pytest.raises(ValueError):
        merge_into_main(repo, "page-inexistante")
    git(repo, "branch", "page-vide")
    with pytest.raises(ValueError):
        # page-vide n'a aucun commit absent de main : rien à ramener.
        merge_into_main(repo, "page-vide")
    assert head_of(repo, "main") == main_before, "Après un refus, main ne doit pas bouger."
    folder = tmp_path / "pas-un-depot"
    folder.mkdir()
    with pytest.raises(ValueError):
        merge_into_main(folder, "page-vide")


# --- delete_merged_branch ----------------------------------------------------


def test_delete_supprime_une_branche_fusionnee(repo):
    git(repo, "branch", "brouillon-logo")
    git(repo, "switch", "-q", "-c", "page-recettes")
    commit_file(repo, "recettes.md", "Savon maison\n", "Ajout de la page recettes")
    git(repo, "switch", "-q", "main")
    git(repo, "merge", "-q", "page-recettes")

    remaining = delete_merged_branch(repo, "page-recettes")

    assert branches(repo) == ["brouillon-logo", "main"], (
        f"page-recettes devait être supprimée, branches obtenues : {branches(repo)}."
    )
    assert remaining == ["brouillon-logo", "main"], (
        f"La fonction doit renvoyer la liste triée des branches restantes, obtenu : {remaining!r}."
    )


def test_delete_refuse_une_branche_non_fusionnee(repo):
    git(repo, "switch", "-q", "-c", "essai-couleurs")
    commit_file(repo, "style.md", "Couleur : vert karité\n", "Essai d'une couleur")
    tip = head_of(repo, "essai-couleurs")
    git(repo, "switch", "-q", "main")

    with pytest.raises(ValueError):
        delete_merged_branch(repo, "essai-couleurs")
    assert "essai-couleurs" in branches(repo) and head_of(repo, "essai-couleurs") == tip, (
        "Une branche dont un commit n'est pas dans main ne doit jamais être supprimée. "
        "Utilise git branch -d, jamais -D."
    )


def test_delete_refuse_une_branche_absente_de_main_meme_si_git_accepterait(repo):
    # essai-photos est intégrée dans la branche courante, mais pas dans main.
    git(repo, "switch", "-q", "-c", "essai-photos")
    commit_file(repo, "photos.md", "Atelier de Kara\n", "Ajout des photos")
    git(repo, "switch", "-q", "-c", "galerie")

    with pytest.raises(ValueError):
        delete_merged_branch(repo, "essai-photos")
    assert "essai-photos" in branches(repo), (
        "essai-photos a un commit absent de main : elle doit rester. "
        "Vérifie toi-même main..essai-photos avant de supprimer."
    )


def test_delete_laisse_git_refuser_avec_d(repo):
    # page-recettes est dans main, mais pas dans la branche courante : git branch -d refuse.
    git(repo, "branch", "ancienne-version")
    git(repo, "switch", "-q", "-c", "page-recettes")
    commit_file(repo, "recettes.md", "Savon maison\n", "Ajout de la page recettes")
    git(repo, "switch", "-q", "main")
    git(repo, "merge", "-q", "page-recettes")
    git(repo, "switch", "-q", "ancienne-version")

    with pytest.raises(ValueError):
        delete_merged_branch(repo, "page-recettes")
    assert "page-recettes" in branches(repo), (
        "Ici git branch -d refuse : la branche n'est pas intégrée dans la branche courante. "
        "Ta fonction doit lever ValueError et garder la branche. As-tu utilisé -D au lieu de -d ?"
    )


def test_delete_refuse_main_la_branche_courante_et_une_branche_absente(repo):
    git(repo, "switch", "-q", "-c", "page-vide")
    # Sur page-vide, git branch -d main réussirait : la fonction doit refuser avant.
    with pytest.raises(ValueError):
        delete_merged_branch(repo, "main")
    assert "main" in branches(repo), "main ne doit jamais être supprimée."
    with pytest.raises(ValueError):
        delete_merged_branch(repo, "page-vide")
    assert "page-vide" in branches(repo), "La branche courante ne doit pas être supprimée."
    with pytest.raises(ValueError):
        delete_merged_branch(repo, "page-fantome")
    assert branches(repo) == ["main", "page-vide"], f"Aucune branche ne doit disparaître, obtenu : {branches(repo)}."
