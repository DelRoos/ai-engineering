"""Tests de l'exercice « Alias et fichier ~/.bashrc »."""

from pathlib import Path

import pytest
from exercice import expand_alias_command, parse_alias_definition, upsert_bashrc_alias


def test_parse_alias_definition():
    assert parse_alias_definition("alias ll='ls -la'") == ("ll", "ls -la"), (
        "Un alias entre guillemets simples doit renvoyer (nom, commande)."
    )
    assert parse_alias_definition('alias salut="echo Bonjour Kara"') == (
        "salut",
        "echo Bonjour Kara",
    ), "Un alias entre guillemets doubles doit aussi être accepté."
    assert parse_alias_definition("alias py=python3") == ("py", "python3"), (
        "Un mot unique sans guillemets est valide."
    )

    # Erreurs : espaces autour de =, caractères interdits, guillemets non fermés
    for bad in (
        "ll='ls -la'",
        "alias ll = 'ls -la'",
        "alias ll= 'ls -la'",
        "alias a/b='ls'",
        "alias $x='ls'",
        "alias ll='ls -la",
    ):
        with pytest.raises(ValueError):
            parse_alias_definition(bad)


def test_expand_alias_command():
    aliases = {"ls": "ls --color=auto", "gs": "git status"}

    assert expand_alias_command("gs -s", aliases) == "git status -s", (
        "L'alias 'gs' doit être remplacé en gardant les arguments '-s'."
    )
    # Pas de boucle infinie si l'alias porte le même nom que la commande
    assert expand_alias_command("ls -la", aliases) == "ls --color=auto -la", (
        "Un alias du même nom que la commande ne doit être développé qu'une fois."
    )
    # Antislash contourne l'alias
    assert expand_alias_command(r"\ls -la", aliases) == "ls -la", (
        "Un antislash devant la commande doit contourner l'alias."
    )
    assert expand_alias_command("pwd", aliases) == "pwd", (
        "Une commande sans alias doit rester inchangée."
    )
    assert expand_alias_command("   ", aliases) == "", (
        "Une ligne vide doit renvoyer une chaîne vide."
    )


def test_upsert_bashrc_alias(tmp_path: Path):
    bashrc = tmp_path / ".bashrc"
    bashrc.write_text("# Config Koffi\nexport LANG=fr_FR.UTF-8\nalias gs='git status -s'\n", encoding="utf-8")

    # Ajout d'un nouvel alias -> conserve l'existant
    written = upsert_bashrc_alias(bashrc, "ici", "echo $PWD")
    assert written == "alias ici='echo $PWD'", (
        "L'alias écrit doit utiliser des guillemets simples pour préserver $PWD."
    )
    contenu = bashrc.read_text(encoding="utf-8")
    assert "export LANG=fr_FR.UTF-8" in contenu, "Les lignes existantes de .bashrc doivent être conservées."
    assert "alias ici='echo $PWD'" in contenu, "Le nouvel alias doit être ajouté à .bashrc."

    # Mise à jour d'un alias existant -> pas de doublon
    upsert_bashrc_alias(bashrc, "gs", "git status")
    lignes = bashrc.read_text(encoding="utf-8").splitlines()
    gs_lines = [l for l in lignes if l.startswith("alias gs=")]
    assert gs_lines == ["alias gs='git status'"], (
        f"La mise à jour d'un alias doit remplacer la ligne existante : {lignes}"
    )

    with pytest.raises(ValueError):
        upsert_bashrc_alias(bashrc, "bad", "echo 'interdit'")
