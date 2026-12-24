"""Tests de l'exercice « Marquer et gérer les versions avec git tag »."""

import subprocess

import pytest
from exercice import (
    create_release_tag,
    delete_local_tag,
    list_and_filter_tags,
)


def _setup_kara_releases(repo_dir):
    """Initialise un dépôt avec deux commits pour tester les tags."""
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

    (repo_dir / "README.md").write_text("# Kara\n", encoding="utf-8")
    subprocess.run(["git", "add", "README.md"], cwd=repo_dir, check=True)
    subprocess.run(["git", "commit", "-m", "Prototype"], cwd=repo_dir, check=True)

    (repo_dir / "catalogue.md").write_text("Beurre brut\n", encoding="utf-8")
    subprocess.run(["git", "add", "catalogue.md"], cwd=repo_dir, check=True)
    subprocess.run(["git", "commit", "-m", "Catalogue v1"], cwd=repo_dir, check=True)


def test_create_list_and_delete_tags(tmp_path):
    repo_dir = tmp_path / "kara-tags"
    _setup_kara_releases(repo_dir)

    head_hash = subprocess.run(
        ["git", "rev-parse", "HEAD"],
        cwd=repo_dir,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()
    parent_hash = subprocess.run(
        ["git", "rev-parse", "HEAD~1"],
        cwd=repo_dir,
        capture_output=True,
        text=True,
        check=True,
    ).stdout.strip()

    # Tag annoté sur HEAD
    tag_v1 = create_release_tag(
        repo_dir,
        "v1.0.0",
        message="Livraison officielle Kara",
    )
    assert tag_v1["annotated"] is True, f"v1.0.0 doit être annoté : {tag_v1}"
    assert tag_v1["target_hash"] == head_hash, (
        f"v1.0.0 doit pointer vers HEAD ({head_hash}), obtenu : {tag_v1['target_hash']}"
    )
    assert "Tagger:" in tag_v1["show_output"], (
        f"Un tag annoté doit afficher Tagger dans git show : {tag_v1['show_output']}"
    )
    assert "Livraison officielle Kara" in tag_v1["show_output"], (
        f"Le message du tag doit apparaître dans git show : {tag_v1['show_output']}"
    )

    # Tag léger temporaire sur HEAD
    tag_tmp = create_release_tag(repo_dir, "v1.1-test")
    assert tag_tmp["annotated"] is False, f"v1.1-test doit être un tag léger : {tag_tmp}"
    assert "Tagger:" not in tag_tmp["show_output"], (
        "Un tag léger ne doit pas contenir de ligne Tagger."
    )

    # Tag annoté rétroactif sur HEAD~1
    tag_v0 = create_release_tag(
        repo_dir,
        "v0.1.0",
        message="Prototype initial",
        target_commit="HEAD~1",
    )
    assert tag_v0["target_hash"] == parent_hash, (
        "Le tag rétroactif doit pointer vers HEAD~1."
    )

    # Liste complète et filtrée
    assert list_and_filter_tags(repo_dir) == ["v0.1.0", "v1.0.0", "v1.1-test"], (
        "La liste complète des tags doit contenir v0.1.0, v1.0.0 et v1.1-test."
    )
    assert list_and_filter_tags(repo_dir, pattern="v1.*") == ["v1.0.0", "v1.1-test"], (
        "Le filtre 'v1.*' ne doit garder que v1.0.0 et v1.1-test."
    )
    assert list_and_filter_tags(repo_dir, pattern="v2.*") == [], (
        "Un filtre sans correspondance doit renvoyer une liste vide."
    )

    # Suppression du tag temporaire
    deleted = delete_local_tag(repo_dir, "v1.1-test")
    assert deleted == {
        "deleted_tag": "v1.1-test",
        "remaining_tags": ["v0.1.0", "v1.0.0"],
    }, f"Résultat inattendu après suppression du tag : {deleted}"

    # Cas d'erreurs : doublon, message vide, suppression d'un tag inexistant
    with pytest.raises(ValueError):
        create_release_tag(repo_dir, "v1.0.0", message="Doublon")
    with pytest.raises(ValueError):
        create_release_tag(repo_dir, "v1.2.0", message="   ")
    with pytest.raises(ValueError):
        create_release_tag(repo_dir, "tag avec espace")
    with pytest.raises(ValueError):
        delete_local_tag(repo_dir, "inexistant")
