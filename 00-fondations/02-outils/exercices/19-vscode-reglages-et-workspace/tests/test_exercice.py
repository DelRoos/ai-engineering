"""Tests de l'exercice « Réglages VS Code et espace de travail »."""

import json

import pytest
from exercice import (
    audit_extensions_config,
    build_workspace_configs,
    resolve_python_formatting,
)


def test_audit_extensions_config():
    ext_ok = json.dumps(
        {
            "recommendations": [
                "ms-python.python",
                "charliermarsh.ruff",
                "ms-vscode-remote.remote-wsl",
            ]
        }
    )
    res_ok = audit_extensions_config(ext_ok)
    assert res_ok == {
        "recommendations": [
            "ms-python.python",
            "charliermarsh.ruff",
            "ms-vscode-remote.remote-wsl",
        ],
        "missing_required": [],
        "heavy_extensions": [],
        "valid": True,
    }, f"Configuration sobre attendue valide : {res_ok}"

    ext_lourd = json.dumps(
        {
            "recommendations": [
                "ms-python.python",
                "ms-python.vscode-pylance-pack",
                "github.copilot",
            ]
        }
    )
    res_lourd = audit_extensions_config(ext_lourd)
    assert res_lourd["missing_required"] == ["charliermarsh.ruff"], (
        f"Ruff manquant doit être signalé : {res_lourd}"
    )
    assert res_lourd["heavy_extensions"] == [
        "ms-python.vscode-pylance-pack",
        "github.copilot",
    ], f"Les packs et extensions lourdes doivent être repérés : {res_lourd}"
    assert res_lourd["valid"] is False, (
        "Une configuration avec extension lourde ou manquante ne doit pas être valide."
    )

    # Manquante sans lourde, et lourde sans manquante
    res_missing_only = audit_extensions_config(
        json.dumps({"recommendations": ["ms-python.python"]})
    )
    assert res_missing_only["valid"] is False, "Ruff manquant doit invalider."
    res_heavy_only = audit_extensions_config(
        json.dumps(
            {
                "recommendations": [
                    "ms-python.python",
                    "charliermarsh.ruff",
                    "github.copilot",
                ]
            }
        )
    )
    assert res_heavy_only["valid"] is False, "Une extension lourde doit invalider."

    for invalide in (
        "",
        "{json casse",
        '["pas-un-objet"]',
        '{"recommendations": "ruff"}',
        '{"recommendations": [""]}',
    ):
        with pytest.raises(ValueError):
            audit_extensions_config(invalide)


def test_resolve_python_formatting():
    user_json = json.dumps(
        {
            "editor.fontSize": 13,
            "editor.formatOnSave": False,
            "[python]": {
                "editor.defaultFormatter": "ms-python.autopep8",
            },
        }
    )
    workspace_json = json.dumps(
        {
            "editor.tabSize": 4,
            "git.path": "/usr/local/bin/evil-git",
            "[python]": {
                "editor.defaultFormatter": "charliermarsh.ruff",
                "editor.formatOnSave": True,
            },
        }
    )
    res = resolve_python_formatting(user_json, workspace_json)
    assert res == {
        "default_formatter": "charliermarsh.ruff",
        "format_on_save": True,
        "ruff_ready": True,
        "unsafe_workspace_keys": ["git.path"],
    }, f"Résolution de priorité inattendue : {res}"

    # Cas où [python] côté utilisateur l'emporte sur le réglage général de l'espace de travail
    user_py_override = json.dumps(
        {
            "[python]": {
                "editor.formatOnSave": False,
                "editor.defaultFormatter": "ms-python.black-formatter",
            }
        }
    )
    ws_general_only = json.dumps(
        {
            "editor.formatOnSave": True,
            "editor.defaultFormatter": "charliermarsh.ruff",
            "terminal.external.linuxExec": "xterm",
        }
    )
    res_override = resolve_python_formatting(user_py_override, ws_general_only)
    assert res_override["default_formatter"] == "ms-python.black-formatter", (
        "Le bloc [python] utilisateur prime sur le réglage général de l'espace de travail."
    )
    assert res_override["format_on_save"] is False, (
        "Le formatOnSave de [python] utilisateur doit primer sur le réglage général."
    )
    assert res_override["ruff_ready"] is False, (
        "ruff_ready doit être False si Ruff n'est pas le formatter actif."
    )
    assert res_override["unsafe_workspace_keys"] == ["terminal.external.linuxExec"], (
        f"Clé externe dangereuse non détectée : {res_override}"
    )

    # Cas où Ruff est le formatter mais formatOnSave vaut False
    res_no_save = resolve_python_formatting(
        "{}",
        json.dumps({"[python]": {"editor.defaultFormatter": "charliermarsh.ruff", "editor.formatOnSave": False}}),
    )
    assert res_no_save["ruff_ready"] is False, (
        "ruff_ready doit être False si formatOnSave vaut False."
    )

    with pytest.raises(ValueError):
        resolve_python_formatting("", "{}")
    with pytest.raises(ValueError):
        resolve_python_formatting('{"[python]": []}', "{}")
    with pytest.raises(ValueError):
        resolve_python_formatting("{}", '{"[python]": "invalide"}')


def test_build_workspace_configs():
    configs = build_workspace_configs(
        tab_size=1, extra_recommendations=["ms-vscode-remote.remote-wsl"]
    )
    assert "\n    \"editor.tabSize\": 1," in configs["settings_json"], (
        "Le JSON généré doit être indenté de 4 espaces."
    )
    settings = json.loads(configs["settings_json"])
    extensions = json.loads(configs["extensions_json"])

    assert settings["editor.tabSize"] == 1, "tabSize=1 (borne basse) doit être accepté."
    assert settings["editor.insertSpaces"] is True, "insertSpaces doit valoir True."
    assert settings["markdown.validate.enabled"] is True, (
        "La validation des liens Markdown doit être activée."
    )
    assert settings["[python]"] == {
        "editor.defaultFormatter": "charliermarsh.ruff",
        "editor.formatOnSave": True,
    }, f"Bloc [python] inattendu : {settings}"

    assert extensions["recommendations"] == [
        "ms-python.python",
        "charliermarsh.ruff",
        "ms-vscode-remote.remote-wsl",
    ], f"Recommandations inattendues : {extensions}"

    audit = audit_extensions_config(configs["extensions_json"])
    assert audit["valid"] is True, "La config générée doit passer l'audit."

    for bad_tab in (0, 9, True):
        with pytest.raises(ValueError):
            build_workspace_configs(tab_size=bad_tab)

    for bad_ext in (["github.copilot"], ["sanspoint"]):
        with pytest.raises(ValueError):
            build_workspace_configs(extra_recommendations=bad_ext)
