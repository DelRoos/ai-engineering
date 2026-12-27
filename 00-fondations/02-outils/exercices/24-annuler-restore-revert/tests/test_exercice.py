"""Tests de l'exercice « Revenir en arrière avec restore et revert »."""

import subprocess

import pytest
from exercice import (
    discard_working_changes,
    revert_commit_safely,
    unstage_preserving_worktree,
)


def _setup_kara_repo(repo_dir):
    """Initialise un dépôt avec deux commits sur tarifs.md."""
    repo_dir.mkdir(parents=True, exist_ok=True)
    subprocess.run(["git", "init", "-b", "main"], cwd=repo_dir, check=True)
    subprocess.run(
        ["git", "config", "--local", "user.name", "Koffi Mensah"],
        cwd=repo_dir,
        check=True,
    )
    subprocess.run(
        ["git", "config", "--local", "user.email", "koffi@kara-karite.tg"],
        cwd=repo_dir,
        check=True,
    )

    (repo_dir / "tarifs.md").write_text(
        "# Tarifs Kara\nBeurre brut : 2500 FCFA\n",
        encoding="utf-8",
    )
    subprocess.run(["git", "add", "tarifs.md"], cwd=repo_dir, check=True)
    subprocess.run(
        ["git", "commit", "-m", "Tarifs initiaux"],
        cwd=repo_dir,
        check=True,
    )

    (repo_dir / "tarifs.md").write_text(
        "# Tarifs Kara\nBeurre brut : 25000 FCFA\n",
        encoding="utf-8",
    )
    subprocess.run(["git", "add", "tarifs.md"], cwd=repo_dir, check=True)
    subprocess.run(
        ["git", "commit", "-m", "Erreur de saisie prix"],
        cwd=repo_dir,
        check=True,
    )


def test_discard_working_changes(tmp_path):
    repo_dir = tmp_path / "restore-wt"
    _setup_kara_repo(repo_dir)

    (repo_dir / "tarifs.md").write_text("FICHIER CASSE\n", encoding="utf-8")
    restored = discard_working_changes(repo_dir, "tarifs.md")
    assert restored == "# Tarifs Kara\nBeurre brut : 25000 FCFA\n", (
        f"tarifs.md doit retrouver son état de HEAD : {restored!r}"
    )

    (repo_dir / "non_suivi.txt").write_text("brouillon", encoding="utf-8")
    with pytest.raises(ValueError):
        discard_working_changes(repo_dir, "non_suivi.txt")
    with pytest.raises(ValueError):
        discard_working_changes(repo_dir, "")
    with pytest.raises(ValueError):
        discard_working_changes(tmp_path / "pas-un-depot", "tarifs.md")


def test_unstage_preserving_worktree(tmp_path):
    repo_dir = tmp_path / "restore-staged"
    _setup_kara_repo(repo_dir)

    # Cas 1 : fichier non suivi stagé puis désindexé (repasse en '??')
    (repo_dir / "notes.txt").write_text("Brouillon Aïcha\n", encoding="utf-8")
    subprocess.run(["git", "add", "notes.txt"], cwd=repo_dir, check=True)

    res_new = unstage_preserving_worktree(repo_dir, "notes.txt")
    assert res_new["status_code"] == "??", (
        f"notes.txt désindexé doit redevenir untracked ('??') : {res_new}"
    )
    assert res_new["content_preserved"] is True, "Le contenu sur disque doit être préservé."
    assert res_new["content"] == "Brouillon Aïcha\n", (
        f"Contenu attendu 'Brouillon Aïcha\\n', obtenu : {res_new['content']!r}"
    )

    # Cas 2 : fichier suivi modifié et stagé puis désindexé (repasse en ' M')
    (repo_dir / "tarifs.md").write_text(
        "# Tarifs Kara\nBeurre brut : 2800 FCFA\n",
        encoding="utf-8",
    )
    subprocess.run(["git", "add", "tarifs.md"], cwd=repo_dir, check=True)
    res_mod = unstage_preserving_worktree(repo_dir, "tarifs.md")
    assert res_mod["status_code"] == " M", (
        f"tarifs.md désindexé doit passer en ' M' : {res_mod}"
    )
    assert "2800 FCFA" in res_mod["content"], (
        f"Les modifications locales de tarifs.md doivent rester sur disque : {res_mod['content']!r}"
    )

    with pytest.raises(ValueError):
        unstage_preserving_worktree(repo_dir, "absent.txt")
    with pytest.raises(ValueError):
        unstage_preserving_worktree(repo_dir, "")
    with pytest.raises(ValueError):
        unstage_preserving_worktree(tmp_path / "pas-un-depot", "tarifs.md")


def test_revert_commit_safely(tmp_path):
    repo_dir = tmp_path / "revert-ok"
    _setup_kara_repo(repo_dir)

    # Si le working tree est sale, revert doit refuser
    (repo_dir / "tarifs.md").write_text("Modification non enregistrée\n", encoding="utf-8")
    with pytest.raises(ValueError):
        revert_commit_safely(repo_dir, "HEAD")

    # On restaure puis on revert HEAD
    subprocess.run(["git", "restore", "tarifs.md"], cwd=repo_dir, check=True)
    res = revert_commit_safely(repo_dir, "HEAD")

    assert res["commit_count_before"] == 2, (
        f"2 commits attendus avant revert : {res}"
    )
    assert res["commit_count_after"] == 3, (
        f"git revert doit ajouter un 3e commit sans effacer l'historique : {res}"
    )
    assert res["new_commit_subject"].startswith("Revert "), (
        f"Le message du commit de revert doit commencer par 'Revert ' : {res}"
    )
    assert len(res["new_commit_hash"]) == 40, (
        f"Hash SHA-1 complet de 40 caractères attendu : {res}"
    )
    assert (repo_dir / "tarifs.md").read_text(encoding="utf-8") == (
        "# Tarifs Kara\nBeurre brut : 2500 FCFA\n"
    ), "tarifs.md doit retrouver le prix initial de 2500 FCFA après revert."

    with pytest.raises(ValueError):
        revert_commit_safely(repo_dir, "ref-inexistante")
    with pytest.raises(ValueError):
        revert_commit_safely(repo_dir, "")
    with pytest.raises(ValueError):
        revert_commit_safely(tmp_path / "pas-un-depot", "HEAD")


@pytest.fixture(scope="module")
def empty_repo(tmp_path_factory):
    """Un dépôt vide, créé une seule fois : les fonctions doivent refuser sans rien y changer."""
    repo_dir = tmp_path_factory.mktemp("depot-vide")
    subprocess.run(["git", "init", "-q", "-b", "main"], cwd=repo_dir, check=True)
    return repo_dir


@pytest.mark.parametrize(
    "function", [discard_working_changes, unstage_preserving_worktree, revert_commit_safely]
)
@pytest.mark.parametrize("value", [None, "", "   "])
def test_valeur_vide_refusee(empty_repo, function, value):
    try:
        result = function(empty_repo, value)
    except ValueError:
        return
    except AttributeError as error:
        pytest.fail(
            f"{function.__name__}(…, {value!r}) doit lever ValueError, pas AttributeError "
            f"({error}). Vérifie que la valeur est une chaîne avant d'appeler .strip()."
        )
    pytest.fail(f"{function.__name__}(…, {value!r}) doit lever ValueError. Obtenu : {result!r}")


def test_fichier_suivi_mais_supprime_du_disque(tmp_path):
    repo_dir = tmp_path / "fichier-supprime"
    _setup_kara_repo(repo_dir)
    (repo_dir / "tarifs.md").unlink()

    try:
        result = unstage_preserving_worktree(repo_dir, "tarifs.md")
    except ValueError:
        return
    except FileNotFoundError:
        pytest.fail(
            "tarifs.md n'est plus sur le disque : vérifie-le avec .exists() "
            "et lève ValueError, avant de lire le fichier."
        )
    pytest.fail(f"tarifs.md n'est plus sur le disque : ValueError attendue, obtenu {result!r}")


def test_revert_refuse_si_un_autre_fichier_est_modifie(tmp_path):
    repo_dir = tmp_path / "autre-fichier"
    _setup_kara_repo(repo_dir)
    contact = repo_dir / "contact.md"
    contact.write_text("Koffi\n", encoding="utf-8")
    subprocess.run(["git", "add", "contact.md"], cwd=repo_dir, check=True)
    subprocess.run(["git", "commit", "-m", "Contact"], cwd=repo_dir, check=True)
    contact.write_text("Koffi et Aïcha\n", encoding="utf-8")

    # HEAD~1 ne touche que tarifs.md : Git accepterait, c'est à la fonction de refuser.
    try:
        result = revert_commit_safely(repo_dir, "HEAD~1")
    except ValueError:
        pass
    else:
        pytest.fail(
            "contact.md est modifié sans commit : revert_commit_safely doit lever ValueError "
            f"avant git revert. Obtenu : {result!r}"
        )
    assert contact.read_text(encoding="utf-8") == "Koffi et Aïcha\n", (
        "La modification de contact.md ne doit pas être perdue."
    )
