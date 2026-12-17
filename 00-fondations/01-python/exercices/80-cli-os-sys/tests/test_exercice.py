"""Tests de l'exercice « Export coopératif : parler au système avec os et sys »."""

import os
import sys

import pytest
from exercice import (
    inspect_runtime,
    parse_cli_args,
    read_env_setting,
    require_valid_args,
)


def test_read_env_setting(monkeypatch: pytest.MonkeyPatch):
    with pytest.raises(ValueError):
        read_env_setting("   ")

    monkeypatch.delenv("OUAGA_MODE", raising=False)
    assert read_env_setting("OUAGA_MODE") == "test", (
        "Une variable absente doit renvoyer la valeur par défaut 'test'."
    )
    assert read_env_setting("OUAGA_MODE", default="local") == "local", (
        "Une variable absente doit renvoyer le défaut personnalisé."
    )

    monkeypatch.setenv("OUAGA_MODE", "   ")
    assert read_env_setting("OUAGA_MODE", default="secours") == "secours", (
        "Une variable contenant uniquement des espaces doit renvoyer la valeur par défaut."
    )

    monkeypatch.setenv("OUAGA_MODE", "  production  ")
    assert read_env_setting("OUAGA_MODE") == "production", (
        "La valeur lue dans l'environnement doit être nettoyée avec strip()."
    )


def test_parse_cli_args():
    with pytest.raises(ValueError):
        parse_cli_args(["export.py"])
    with pytest.raises(ValueError):
        parse_cli_args(["export.py", "karite.csv"])
    with pytest.raises(ValueError):
        parse_cli_args(["export.py", "   ", "25"])
    with pytest.raises(ValueError):
        parse_cli_args(["export.py", "karite.csv", "dix"])
    with pytest.raises(ValueError):
        parse_cli_args(["export.py", "karite.csv", "0"])
    with pytest.raises(ValueError):
        parse_cli_args(["export.py", "karite.csv", "-3"])

    result = parse_cli_args(["export.py", "  karite_ouaga.csv  ", "45"])
    assert result == ("karite_ouaga.csv", 45), (
        f"Couple attendu ('karite_ouaga.csv', 45), obtenu {result!r}."
    )
    assert parse_cli_args(["export.py", "karite.csv", "1"]) == ("karite.csv", 1), (
        "Une limite égale à 1 doit être acceptée."
    )


def test_inspect_runtime():
    info = inspect_runtime()
    assert info == {
        "cwd": os.getcwd(),
        "os_name": os.name,
        "platform": sys.platform,
        "python_ok": sys.version_info >= (3, 11),
    }, f"Informations système inattendues : {info!r}."


def test_require_valid_args_stderr_et_exit(capsys: pytest.CaptureFixture[str]):
    assert require_valid_args(["export.py", "mil.csv", "12"]) == ("mil.csv", 12), (
        "Des arguments valides doivent être renvoyés sans lever SystemExit."
    )

    with pytest.raises(SystemExit) as exc_info:
        require_valid_args(["export.py", "mil.csv"])
    assert exc_info.value.code == 1, (
        f"En cas d'erreur d'arguments, sys.exit(1) est attendu, obtenu {exc_info.value.code!r}."
    )

    captured = capsys.readouterr()
    assert captured.out == "", (
        "Le message d'erreur ne doit pas être écrit sur stdout."
    )
    assert "Erreur" in captured.err and len(captured.err.strip()) > 0, (
        "Le message d'erreur doit être affiché sur sys.stderr."
    )
