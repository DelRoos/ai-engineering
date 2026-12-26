"""Tests de l'exercice « Remettre une branche à jour et reprendre un seul commit ».

Chaque test crée son propre dépôt Git dans un dossier temporaire.
Les tests vérifient l'état du dépôt (hash, parents, fichiers), jamais le texte des messages de Git.
"""

import shutil
import subprocess

import pytest
from exercice import pick_commit, rebase_on_main


def _isolate(monkeypatch, folder):
    """Isole Git de la configuration de la machine : aucun éditeur, aucune saisie."""
    empty_config = folder / "gitconfig-vide"
    empty_config.write_text("", encoding="utf-8")
    monkeypatch.setenv("GIT_CONFIG_GLOBAL", str(empty_config))
    monkeypatch.setenv("GIT_CONFIG_NOSYSTEM", "1")
    monkeypatch.setenv("GIT_PAGER", "cat")
    monkeypatch.setenv("GIT_EDITOR", "true")
    monkeypatch.setenv("LANG", "C")
    monkeypatch.setenv("LC_ALL", "C")
    for name in ("GIT_DIR", "GIT_WORK_TREE", "GIT_INDEX_FILE"):
        monkeypatch.delenv(name, raising=False)


@pytest.fixture(autouse=True)
def isolate_git(tmp_path, monkeypatch):
    _isolate(monkeypatch, tmp_path)


# ---------------------------------------------------------------------------
# Outils pour préparer les dépôts de test
# ---------------------------------------------------------------------------


def _git(repo, *args):
    """Lance une commande Git dans `repo` et renvoie sa sortie (erreur si Git échoue)."""
    result = subprocess.run(
        ["git", *args],
        cwd=repo,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=True,
    )
    return result.stdout.strip()


def _commit(repo, filename, content, message):
    """Écrit `content` dans `filename`, puis fait un commit avec `message`."""
    (repo / filename).write_text(content, encoding="utf-8")
    _git(repo, "add", filename)
    _git(repo, "commit", "-q", "-m", message)
    return _git(repo, "rev-parse", "HEAD")


def _new_repo(tmp_path, name):
    """Crée un dépôt neuf sur main, avec une identité locale au dépôt."""
    repo = tmp_path / name
    repo.mkdir()
    _git(repo, "init", "-q", "-b", "main")
    _git(repo, "config", "--local", "user.name", "Aïcha Diallo")
    _git(repo, "config", "--local", "user.email", "aicha@example.com")
    return repo


def _tip(repo, ref):
    return _git(repo, "rev-parse", ref)


def _current_branch(repo):
    return _git(repo, "branch", "--show-current")


def _subjects(repo, revision_range):
    """Titres des commits de `revision_range`, du plus ancien au plus récent."""
    out = _git(repo, "log", "--reverse", "--format=%s", revision_range)
    return out.splitlines()


def _no_operation_in_progress(repo):
    """Vrai si aucun rebase ni cherry-pick n'est resté en cours."""
    git_dir = repo / ".git"
    return not any(
        (git_dir / name).exists()
        for name in ("rebase-merge", "rebase-apply", "CHERRY_PICK_HEAD", "sequencer")
    )


def _build_rebase_scene(tmp_path):
    """Aïcha traduit le site en ewe sur sa branche ; Koffi avance sur main.

    main : accueil -> galerie -> adresse
    traduction-ewe (partie de accueil) : 3 commits
    HEAD est laissé sur main.
    """
    repo = _new_repo(tmp_path, "kara-traduction")
    _commit(repo, "accueil.md", "# Coopérative de Kara\n", "Créer l'accueil")
    _commit(repo, "horaires.md", "Ouvert de 8 h à 17 h.\n", "Ajouter les horaires")
    _git(repo, "switch", "-q", "-c", "traduction-ewe")
    _commit(repo, "accueil-ewe.md", "# Kara ƒe habɔbɔ\n", "Traduire l'accueil en ewe")
    _commit(repo, "horaires-ewe.md", "Horaires en ewe\n", "Traduire les horaires")
    _commit(repo, "accueil-ewe.md", "# Kara ƒe habɔbɔ\nRelu.\n", "Relire la traduction")
    _git(repo, "switch", "-q", "main")
    _commit(repo, "galerie.md", "# Galerie\n", "Ajouter la galerie")
    _commit(repo, "adresse.md", "Quartier Tomdè, Kara\n", "Corriger l'adresse")
    return repo


# ---------------------------------------------------------------------------
# rebase_on_main
# ---------------------------------------------------------------------------


def test_rebase_rejoue_la_branche_au_bout_de_main(rebase_scene):
    repo = rebase_scene
    main_before = _tip(repo, "main")
    branch_before = _tip(repo, "traduction-ewe")
    old_commits = _git(repo, "rev-list", "main..traduction-ewe").splitlines()
    subjects_before = _subjects(repo, "main..traduction-ewe")

    result = rebase_on_main(repo, "traduction-ewe")

    assert isinstance(result, dict) and {"old_tip", "new_tip", "replayed"} <= set(result), (
        "rebase_on_main doit renvoyer un dictionnaire avec les clés "
        f"'old_tip', 'new_tip' et 'replayed'. Tu as renvoyé : {result!r}"
    )
    main_after = _tip(repo, "main")
    assert main_after == main_before, (
        f"main ne doit pas bouger pendant le rebase : elle était sur {main_before[:7]}, "
        f"elle est maintenant sur {main_after[:7]}. As-tu rebasé main sur la branche (sens inversé) ?"
    )
    branch_after = _tip(repo, "traduction-ewe")
    assert branch_after != branch_before, (
        "Le bout de traduction-ewe n'a pas changé : le rebase n'a rien rejoué. "
        "Pense à te placer sur la branche (git switch) avant de lancer git rebase main."
    )
    first_replayed = _git(repo, "rev-list", "--reverse", "main..traduction-ewe").splitlines()[0]
    parent = _git(repo, "log", "-1", "--format=%P", first_replayed)
    assert parent == main_before, (
        "Le premier commit rejoué doit avoir pour parent le bout de main "
        f"({main_before[:7]}), il a pour parent : {parent}. La branche n'est pas rejouée au bout de main."
    )
    merges = _git(repo, "rev-list", "--merges", "main..traduction-ewe")
    assert merges == "", (
        "La branche contient un commit de fusion : tu as fusionné main au lieu de rebaser. "
        "Un rebase ne crée aucun commit de fusion."
    )
    assert _subjects(repo, "main..traduction-ewe") == subjects_before, (
        f"Les commits rejoués doivent garder leurs messages, dans le même ordre : {subjects_before}. "
        f"Obtenu : {_subjects(repo, 'main..traduction-ewe')}"
    )
    new_commits = _git(repo, "rev-list", "main..traduction-ewe").splitlines()
    assert not set(new_commits) & set(old_commits), (
        "Après un rebase, les commits de la branche sont des copies : ils doivent avoir de nouveaux hash."
    )
    assert result["old_tip"] == branch_before, (
        f"'old_tip' doit être l'ancien bout de la branche ({branch_before}), "
        f"tu as renvoyé {result['old_tip']!r}. Note le hash AVANT de lancer le rebase."
    )
    assert result["new_tip"] == branch_after, (
        f"'new_tip' doit être le nouveau bout de la branche ({branch_after}), "
        f"tu as renvoyé {result['new_tip']!r}. Lis le hash APRÈS le rebase."
    )
    assert result["replayed"] == 3, (
        f"La branche a 3 commits au-dessus de main, 'replayed' vaut {result['replayed']!r}."
    )
    assert _current_branch(repo) == "traduction-ewe", (
        f"Après le rebase, tu dois être sur traduction-ewe, tu es sur {_current_branch(repo)!r}."
    )
    for filename in ("galerie.md", "adresse.md", "accueil-ewe.md", "horaires-ewe.md"):
        assert (repo / filename).exists(), (
            f"Après le rebase, {filename} doit être présent : la branche contient main et ses propres commits."
        )


def test_rebase_depuis_une_autre_branche(tmp_path):
    repo = _new_repo(tmp_path, "kara-contact")
    _commit(repo, "accueil.md", "# Kara\n", "Créer l'accueil")
    _git(repo, "switch", "-q", "-c", "page-contact")
    old_contact = _commit(repo, "contact.md", "Tél. : 00 00 00 00\n", "Ajouter le contact")
    _git(repo, "switch", "-q", "main")
    main_before = _commit(repo, "produits.md", "Savon, huile, beurre\n", "Lister les produits")
    _git(repo, "switch", "-q", "-c", "brouillon")
    brouillon_before = _commit(repo, "notes.md", "Idées\n", "Noter des idées")

    result = rebase_on_main(repo, "page-contact")

    assert _tip(repo, "main") == main_before, "main ne doit pas bouger pendant le rebase."
    assert _tip(repo, "brouillon") == brouillon_before, (
        "La branche brouillon, où tu te trouvais au départ, ne doit pas être touchée. "
        "Place-toi sur la branche à rebaser avant de lancer git rebase main."
    )
    new_contact = _tip(repo, "page-contact")
    assert _git(repo, "log", "-1", "--format=%P", new_contact) == main_before, (
        "Le commit de page-contact doit maintenant avoir pour parent le bout de main."
    )
    assert result["old_tip"] == old_contact and result["new_tip"] == new_contact, (
        f"Attendu old_tip={old_contact[:7]}… et new_tip={new_contact[:7]}…, obtenu : {result!r}"
    )
    assert result["replayed"] == 1, (
        f"Un seul commit a été rejoué, 'replayed' vaut {result['replayed']!r}. "
        "Compte les commits avec git rev-list --count main..<branche>."
    )
    assert _current_branch(repo) == "page-contact", (
        f"Après le rebase, tu dois être sur page-contact, tu es sur {_current_branch(repo)!r}."
    )


def test_rebase_branche_deja_a_jour(tmp_path):
    repo = _new_repo(tmp_path, "kara-a-jour")
    main_before = _commit(repo, "accueil.md", "# Kara\n", "Créer l'accueil")
    _git(repo, "switch", "-q", "-c", "faq")
    _commit(repo, "faq.md", "# Questions\n", "Commencer la FAQ")
    faq_before = _commit(repo, "faq.md", "# Questions\nLivraison ?\n", "Ajouter une question")
    _git(repo, "switch", "-q", "main")

    result = rebase_on_main(repo, "faq")

    assert _tip(repo, "main") == main_before, "main ne doit pas bouger."
    assert result["old_tip"] == faq_before == result["new_tip"], (
        "faq part déjà du bout de main : rien n'est à rejouer, l'ancien et le nouveau "
        f"bout sont le même commit ({faq_before[:7]}). Obtenu : {result!r}"
    )
    assert result["replayed"] == 2, (
        f"faq a 2 commits au-dessus de main, 'replayed' vaut {result['replayed']!r}."
    )


def test_rebase_en_conflit_est_annule(tmp_path):
    repo = _new_repo(tmp_path, "kara-conflit")
    _commit(repo, "horaires.md", "Ouvert de 8 h à 17 h.\n", "Ajouter les horaires")
    _git(repo, "switch", "-q", "-c", "horaires-samedi")
    _commit(repo, "samedi.md", "Ouvert le samedi.\n", "Ouvrir le samedi")
    branch_before = _commit(repo, "horaires.md", "Ouvert de 8 h à 19 h.\n", "Fermer à 19 h")
    _git(repo, "switch", "-q", "main")
    main_before = _commit(repo, "horaires.md", "Ouvert de 9 h à 17 h.\n", "Ouvrir à 9 h")

    with pytest.raises(ValueError):
        rebase_on_main(repo, "horaires-samedi")

    assert _no_operation_in_progress(repo), (
        "Le rebase est resté en cours après le conflit. "
        "En cas d'échec, lance git rebase --abort avant de lever ValueError."
    )
    unmerged = _git(repo, "diff", "--name-only", "--diff-filter=U")
    assert unmerged == "", f"Des fichiers sont restés en conflit : {unmerged}. Annule le rebase."
    assert _current_branch(repo) != "", (
        "Aucune branche n'est active (detached HEAD) : le rebase n'a pas été annulé."
    )
    assert _tip(repo, "horaires-samedi") == branch_before, (
        "Après l'annulation, la branche doit retrouver son bout d'origine "
        f"({branch_before[:7]}), elle est sur {_tip(repo, 'horaires-samedi')[:7]}."
    )
    assert _tip(repo, "main") == main_before, "main ne doit pas bouger, même en cas de conflit."
    assert "<<<<<<<" not in (repo / "horaires.md").read_text(encoding="utf-8"), (
        "horaires.md contient encore des marqueurs de conflit : annule le rebase avec git rebase --abort."
    )
    assert _git(repo, "status", "--porcelain") == "", (
        "Après l'annulation, le dossier de travail doit être propre."
    )


def test_rebase_refuse_main(rebase_scene):
    repo = rebase_scene
    main_before = _tip(repo, "main")
    branch_before = _tip(repo, "traduction-ewe")

    with pytest.raises(ValueError):
        rebase_on_main(repo, "main")

    assert _tip(repo, "main") == main_before, (
        "rebase_on_main(repo, 'main') doit refuser AVANT de toucher à main : main a été réécrite."
    )
    assert _tip(repo, "traduction-ewe") == branch_before, "Aucune branche ne doit bouger."


def test_rebase_refuse_une_branche_inconnue(rebase_scene):
    repo = rebase_scene
    main_before = _tip(repo, "main")

    with pytest.raises(ValueError):
        rebase_on_main(repo, "traduction-fon")

    assert _tip(repo, "main") == main_before, "main ne doit pas bouger."
    assert _git(repo, "branch", "--list", "traduction-fon") == "", (
        "La branche traduction-fon n'existait pas : ta fonction ne doit pas la créer."
    )


def test_rebase_refuse_une_modification_non_enregistree(rebase_scene):
    repo = rebase_scene
    main_before = _tip(repo, "main")
    branch_before = _tip(repo, "traduction-ewe")
    (repo / "horaires.md").write_text("Ouvert de 8 h à 16 h.\n", encoding="utf-8")

    with pytest.raises(ValueError):
        rebase_on_main(repo, "traduction-ewe")

    content = (repo / "horaires.md").read_text(encoding="utf-8")
    assert content == "Ouvert de 8 h à 16 h.\n", (
        f"La modification de horaires.md a été perdue ou changée : {content!r}."
    )
    assert _current_branch(repo) == "main", (
        "Avec un fichier suivi modifié, la fonction doit refuser avant de changer de branche. "
        f"Tu es maintenant sur {_current_branch(repo)!r}."
    )
    assert _tip(repo, "traduction-ewe") == branch_before, "La branche ne doit pas bouger."
    assert _tip(repo, "main") == main_before, "main ne doit pas bouger."


def test_rebase_refuse_un_fichier_ajoute_sans_commit(rebase_scene):
    repo = rebase_scene
    branch_before = _tip(repo, "traduction-ewe")
    (repo / "tarifs.md").write_text("Huile : 3 000 FCFA\n", encoding="utf-8")
    _git(repo, "add", "tarifs.md")

    with pytest.raises(ValueError):
        rebase_on_main(repo, "traduction-ewe")

    assert _current_branch(repo) == "main", (
        "Un fichier ajouté avec git add mais pas encore dans un commit doit aussi bloquer, "
        f"avant tout changement de branche. Tu es sur {_current_branch(repo)!r}."
    )
    assert _git(repo, "diff", "--cached", "--name-only") == "tarifs.md", (
        "tarifs.md devait rester ajouté (git add), sans commit."
    )
    assert _tip(repo, "traduction-ewe") == branch_before, "La branche ne doit pas bouger."


def test_rebase_accepte_un_fichier_non_suivi(rebase_scene):
    repo = rebase_scene
    (repo / "idees.txt").write_text("Vendre en ligne\n", encoding="utf-8")

    result = rebase_on_main(repo, "traduction-ewe")

    assert result["replayed"] == 3, (
        "Un fichier non suivi (?? dans git status --porcelain) ne doit pas bloquer le rebase. "
        f"Obtenu : {result!r}"
    )
    assert (repo / "idees.txt").read_text(encoding="utf-8") == "Vendre en ligne\n", (
        "Le fichier non suivi idees.txt doit rester intact."
    )


# ---------------------------------------------------------------------------
# pick_commit
# ---------------------------------------------------------------------------


def _build_pick_scene(tmp_path):
    """Koffi corrige le prix de l'huile au milieu de sa branche galerie.

    main : prix -> contact ; version-1 : prix ;
    galerie (partie de prix) : galerie -> correctif de l'huile -> photo.
    HEAD est laissé sur galerie. Renvoie (dépôt, hash du correctif).
    """
    repo = _new_repo(tmp_path, "kara-galerie")
    _git(repo, "config", "--local", "user.name", "Koffi Mensah")
    _git(repo, "config", "--local", "user.email", "koffi@example.com")
    prices = (
        "# Nos prix\n"
        "Savon au karité : 600 FCFA le pain\n"
        "Huile de karité : 3 000 FCFA le litre\n"
        "Beurre de karité : 2 500 FCFA le kilo\n"
    )
    _commit(repo, "prix.md", prices, "Ajouter la page des prix")
    _git(repo, "branch", "version-1")
    _git(repo, "switch", "-q", "-c", "galerie")
    _commit(repo, "galerie.md", "# Galerie\n", "Commencer la galerie")
    fix = _commit(
        repo,
        "prix.md",
        prices.replace("3 000 FCFA le litre", "3 500 FCFA le litre"),
        "Corriger le prix de l'huile : 3 500 FCFA",
    )
    _commit(repo, "galerie.md", "# Galerie\nPhoto du marché\n", "Ajouter une photo du marché")
    _git(repo, "switch", "-q", "main")
    _commit(repo, "contact.md", "# Contact\n", "Ajouter la page contact")
    _git(repo, "switch", "-q", "galerie")
    return repo, fix


@pytest.fixture(scope="session")
def templates(tmp_path_factory):
    """Construit chaque scène une seule fois : chaque test en reçoit une copie neuve.

    Une commande Git peut prendre un dixième de seconde sur certains PC :
    copier un dossier est bien plus rapide que de refaire tous les commits.
    """
    root = tmp_path_factory.mktemp("modeles")
    with pytest.MonkeyPatch.context() as mp:
        _isolate(mp, root)
        rebase_repo = _build_rebase_scene(root)
        pick_repo, fix = _build_pick_scene(root)
    return {"rebase": rebase_repo, "pick": (pick_repo, fix)}


@pytest.fixture
def rebase_scene(tmp_path, templates):
    """Copie neuve de la scène du rebase (HEAD sur main)."""
    return shutil.copytree(templates["rebase"], tmp_path / templates["rebase"].name)


@pytest.fixture
def pick_scene(tmp_path, templates):
    """Copie neuve de la scène du cherry-pick : (dépôt, hash du correctif)."""
    repo, fix = templates["pick"]
    return shutil.copytree(repo, tmp_path / repo.name), fix


def test_pick_reprend_un_seul_commit_sur_main(pick_scene):
    repo, fix = pick_scene
    main_before = _tip(repo, "main")
    galerie_before = _tip(repo, "galerie")
    (repo / "brouillon.txt").write_text("Non suivi\n", encoding="utf-8")

    new_hash = pick_commit(repo, fix, "main")

    main_after = _tip(repo, "main")
    assert new_hash == main_after, (
        f"pick_commit doit renvoyer le hash complet du nouveau bout de main ({main_after}), "
        f"tu as renvoyé {new_hash!r}."
    )
    assert new_hash != fix, (
        "Le commit repris doit être un NOUVEAU commit, avec un nouveau hash. "
        "Tu as renvoyé le hash du commit d'origine."
    )
    count = _git(repo, "rev-list", "--count", f"{main_before}..main")
    assert count == "1", f"main doit avoir exactement 1 commit de plus, elle en a {count}."
    parent = _git(repo, "log", "-1", "--format=%P", "main")
    assert parent == main_before, (
        f"Le nouveau commit doit avoir pour parent l'ancien bout de main ({main_before[:7]}). "
        f"Parent obtenu : {parent}. Ce n'est pas un cherry-pick simple."
    )
    subject = _git(repo, "log", "-1", "--format=%s", "main")
    assert subject == "Corriger le prix de l'huile : 3 500 FCFA", (
        f"Le nouveau commit doit garder le message d'origine. Message obtenu : {subject!r}"
    )
    body = _git(repo, "log", "-1", "--format=%B", "main")
    assert "cherry picked from" not in body, (
        "Sans trace=True, n'ajoute pas l'option -x : le message ne doit pas citer le commit d'origine."
    )
    files_on_main = _git(repo, "ls-tree", "--name-only", "main").splitlines()
    assert "galerie.md" not in files_on_main, (
        "galerie.md est arrivé sur main : tu as repris toute la branche (fusion ?) au lieu d'un seul commit."
    )
    prices = _git(repo, "show", "main:prix.md")
    assert "3 500 FCFA le litre" in prices, "Le correctif du prix de l'huile doit être sur main."
    assert _tip(repo, "galerie") == galerie_before, "La branche galerie ne doit pas bouger."
    assert _current_branch(repo) == "main", (
        f"Après le cherry-pick, tu dois être sur main, tu es sur {_current_branch(repo)!r}."
    )
    assert (repo / "brouillon.txt").exists(), "Un fichier non suivi ne doit pas bloquer ni disparaître."


def test_pick_avec_trace_ajoute_l_origine(pick_scene):
    repo, fix = pick_scene
    version_before = _tip(repo, "version-1")
    main_before = _tip(repo, "main")

    new_hash = pick_commit(repo, fix[:8], "version-1", trace=True)

    assert new_hash == _tip(repo, "version-1"), (
        "pick_commit doit renvoyer le hash complet du nouveau bout de version-1."
    )
    assert _git(repo, "log", "-1", "--format=%P", "version-1") == version_before, (
        "Le nouveau commit doit être posé au bout de version-1."
    )
    body = _git(repo, "log", "-1", "--format=%B", "version-1")
    expected = f"(cherry picked from commit {fix})"
    assert expected in body, (
        f"Avec trace=True, le message doit contenir la ligne {expected!r}. "
        f"Message obtenu : {body!r}. As-tu ajouté l'option -x ?"
    )
    assert body.startswith("Corriger le prix de l'huile : 3 500 FCFA"), (
        f"Le message d'origine doit être gardé en première ligne. Obtenu : {body!r}"
    )
    assert _tip(repo, "main") == main_before, "main ne doit pas bouger : la cible est version-1."


def test_pick_en_conflit_est_annule(pick_scene):
    repo, fix = pick_scene
    _git(repo, "switch", "-q", "main")
    prices_main = _git(repo, "show", "main:prix.md") + "\n"
    main_before = _commit(
        repo,
        "prix.md",
        prices_main.replace("3 000 FCFA le litre", "3 200 FCFA le litre"),
        "Huile à 3 200 FCFA",
    )
    expected_content = (repo / "prix.md").read_text(encoding="utf-8")
    _git(repo, "switch", "-q", "galerie")

    with pytest.raises(ValueError):
        pick_commit(repo, fix, "main")

    assert _no_operation_in_progress(repo), (
        "Le cherry-pick est resté en cours après le conflit. "
        "En cas d'échec, lance git cherry-pick --abort avant de lever ValueError."
    )
    unmerged = _git(repo, "diff", "--name-only", "--diff-filter=U")
    assert unmerged == "", f"Des fichiers sont restés en conflit : {unmerged}."
    assert _tip(repo, "main") == main_before, (
        f"main ne doit pas bouger en cas de conflit : attendu {main_before[:7]}, "
        f"obtenu {_tip(repo, 'main')[:7]}."
    )
    assert _git(repo, "status", "--porcelain") == "", (
        "Après l'annulation, le dossier de travail doit être propre."
    )
    assert _git(repo, "show", "main:prix.md") + "\n" == expected_content, (
        "Le prix.md de main a changé alors que le cherry-pick a échoué."
    )


def test_pick_d_un_changement_deja_present(pick_scene):
    repo, fix = pick_scene
    pick_commit(repo, fix, "main")
    main_after_first = _tip(repo, "main")

    with pytest.raises(ValueError):
        pick_commit(repo, fix, "main")

    assert _no_operation_in_progress(repo), (
        "Reprendre deux fois le même changement laisse un cherry-pick vide en cours : "
        "annule-le avec git cherry-pick --abort, puis lève ValueError."
    )
    assert _tip(repo, "main") == main_after_first, "main ne doit pas bouger au second essai."


def test_pick_refuse_une_branche_ou_un_commit_inconnus(pick_scene):
    repo, fix = pick_scene
    main_before = _tip(repo, "main")

    with pytest.raises(ValueError):
        pick_commit(repo, fix, "version-2")
    assert _git(repo, "branch", "--list", "version-2") == "", (
        "La branche version-2 n'existait pas : ta fonction ne doit pas la créer."
    )

    with pytest.raises(ValueError):
        pick_commit(repo, "f" * 40, "main")
    assert _no_operation_in_progress(repo), "Aucune opération ne doit rester en cours."
    assert _tip(repo, "main") == main_before, "main ne doit pas bouger."


def test_pick_refuse_une_modification_non_enregistree(pick_scene):
    repo, fix = pick_scene
    main_before = _tip(repo, "main")
    (repo / "galerie.md").write_text("# Galerie\nPhoto en cours\n", encoding="utf-8")

    with pytest.raises(ValueError):
        pick_commit(repo, fix, "main")

    content = (repo / "galerie.md").read_text(encoding="utf-8")
    assert content == "# Galerie\nPhoto en cours\n", (
        f"La modification de galerie.md a été perdue ou changée : {content!r}."
    )
    assert _current_branch(repo) == "galerie", (
        "Avec un fichier suivi modifié, la fonction doit refuser avant de changer de branche. "
        f"Tu es maintenant sur {_current_branch(repo)!r}."
    )
    assert _tip(repo, "main") == main_before, "main ne doit pas bouger."
