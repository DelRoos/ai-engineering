"""Tests de l'exercice « Se repérer dans les dossiers et fichiers cachés »."""

import pytest
from exercice import list_visible_entries, resolve_cd


def test_resolve_cd_relatif_et_absolu():
    assert resolve_cd("/tmp/karite-kara/scripts", None, "../pages") == (
        "/tmp/karite-kara/pages",
        "/tmp/karite-kara/scripts",
    ), "cd ../pages depuis /tmp/karite-kara/scripts doit mener à /tmp/karite-kara/pages."

    assert resolve_cd("/tmp/karite-kara/pages", "/tmp/karite-kara/scripts", "./sous/./dossier/..") == (
        "/tmp/karite-kara/pages/sous",
        "/tmp/karite-kara/pages",
    ), "Les repères '.' et '..' doivent être normalisés dans le chemin relatif."

    assert resolve_cd("/tmp/karite-kara/pages", None, "/var/log/nginx") == (
        "/var/log/nginx",
        "/tmp/karite-kara/pages",
    ), "Un chemin commençant par '/' est absolu et ignore le dossier courant."

    assert resolve_cd("/a", None, "../../..") == (
        "/",
        "/a",
    ), "Remonter au-delà de la racine '/' doit rester sur '/'."


def test_resolve_cd_tilde_vide_et_tiret():
    assert resolve_cd("/tmp/projet", None, "~", home="/home/koffi") == (
        "/home/koffi",
        "/tmp/projet",
    ), "cd ~ doit mener au dossier personnel home."

    assert resolve_cd("/tmp/projet", None, "~/karite/assets", home="/home/koffi") == (
        "/home/koffi/karite/assets",
        "/tmp/projet",
    ), "cd ~/karite/assets doit partir du dossier personnel home."

    assert resolve_cd("/tmp/projet", None, "", home="/home/koffi") == (
        "/home/koffi",
        "/tmp/projet",
    ), "Une cible vide doit ramener au dossier personnel home."

    assert resolve_cd("/tmp/karite-kara/pages", "/tmp/karite-kara/scripts", "-") == (
        "/tmp/karite-kara/scripts",
        "/tmp/karite-kara/pages",
    ), "cd - doit basculer vers OLDPWD et mémoriser l'ancien dossier courant."

    with pytest.raises(ValueError, match="OLDPWD"):
        resolve_cd("/tmp/karite-kara", None, "-")


def test_list_visible_entries_options_ls():
    entries = ["README.md", ".gitignore", "pages", ".git", "scripts", ".", ".."]

    assert list_visible_entries(entries) == ["README.md", "pages", "scripts"], (
        "Sans option, ls doit masquer les fichiers cachés commençant par '.' ainsi que '.' et '..'."
    )

    assert list_visible_entries(entries, almost_all=True) == [
        ".git",
        ".gitignore",
        "README.md",
        "pages",
        "scripts",
    ], "Avec almost_all=True (ls -A), les fichiers cachés sont inclus mais '.' et '..' sont exclus."

    assert list_visible_entries(["README.md", ".env"], show_all=True) == [
        ".",
        "..",
        ".env",
        "README.md",
    ], "Avec show_all=True (ls -a), '.' et '..' doivent toujours apparaître avec les fichiers cachés."
