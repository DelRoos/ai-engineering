"""Tests de l'exercice « Point d'entrée __main__ et chemin d'import »."""

import subprocess
import sys
from pathlib import Path

import cacao_cli
import cacao_cli.__main__ as cli_main
import pytest
from cacao_cli import build_cli_report, compute_harvest_value, load_plugin_from_dir


def test_calcul_et_rapport():
    with pytest.raises(ValueError):
        compute_harvest_value(0.0, 1500)
    with pytest.raises(ValueError):
        compute_harvest_value(-5.0, 1500)
    with pytest.raises(ValueError):
        compute_harvest_value(10.0, 0)
    with pytest.raises(ValueError):
        compute_harvest_value(10.0, -200)

    # 12.35 * 1450 = 17907.5 -> arrondi à 17908
    total = compute_harvest_value(12.35, 1450)
    assert total == 17908, f"Recette attendue 17908 FCFA, obtenu {total!r}."
    assert compute_harvest_value(0.5, 1500) == 750, (
        "Un poids compris entre 0 et 1 kg doit être accepté."
    )
    assert compute_harvest_value(2.0, 1) == 2, (
        "Un prix unitaire de 1 FCFA doit être accepté."
    )

    with pytest.raises(ValueError):
        build_cli_report("   ", 10.0, 1500)

    report = build_cli_report("  Kouassi  ", 8.25, 1600)
    assert report == "Kouassi : 8.2 kg -> 13200 FCFA", (
        f"Rapport inattendu : {report!r}."
    )


def test_load_plugin_from_dir_et_sys_path(tmp_path: Path):
    with pytest.raises(FileNotFoundError):
        load_plugin_from_dir(tmp_path / "absent", "inconnu")

    plugin_dir = tmp_path / "plugins_locaux"
    plugin_dir.mkdir()
    (plugin_dir / "bonus_ivoire.py").write_text(
        "def bonus(kg):\n    return kg * 50\n",
        encoding="utf-8",
    )

    with pytest.raises(ValueError, match="vide"):
        load_plugin_from_dir(plugin_dir, "   ")

    resolved_str = str(plugin_dir.resolve())
    sys_path_before = list(sys.path)
    try:
        mod = load_plugin_from_dir(plugin_dir, "bonus_ivoire")
        assert mod.bonus(4) == 200, (
            f"Le module importé doit renvoyer 200, obtenu {mod.bonus(4)!r}."
        )
        assert resolved_str not in sys.path, (
            "load_plugin_from_dir doit retirer le dossier ajouté à sys.path après import."
        )
    finally:
        sys.modules.pop("bonus_ivoire", None)
        sys.path[:] = sys_path_before

    # Vérifie que plugin_dir est inséré en tête de sys.path (index 0)
    other_dir = tmp_path / "autre_dossier"
    other_dir.mkdir()
    (other_dir / "shadow_mod.py").write_text("VAL = 1\n", encoding="utf-8")
    (plugin_dir / "shadow_mod.py").write_text("VAL = 2\n", encoding="utf-8")
    sys.path.insert(0, str(other_dir.resolve()))
    try:
        shadow = load_plugin_from_dir(plugin_dir, "shadow_mod")
        assert shadow.VAL == 2, (
            "Le dossier passé à load_plugin_from_dir doit être prioritaire dans sys.path."
        )
    finally:
        sys.modules.pop("shadow_mod", None)
        if str(other_dir.resolve()) in sys.path:
            sys.path.remove(str(other_dir.resolve()))
        if resolved_str in sys.path:
            sys.path.remove(resolved_str)

    # Si le dossier était déjà dans sys.path, il doit y rester
    (plugin_dir / "bonus_deja_present.py").write_text(
        "RATE = 75\n",
        encoding="utf-8",
    )
    sys.path.append(resolved_str)
    try:
        mod2 = load_plugin_from_dir(plugin_dir, "bonus_deja_present")
        assert mod2.RATE == 75, "La constante RATE du module importé doit valoir 75."
        assert resolved_str in sys.path, (
            "Un dossier déjà présent dans sys.path ne doit pas être supprimé."
        )
    finally:
        sys.modules.pop("bonus_deja_present", None)
        if resolved_str in sys.path:
            sys.path.remove(resolved_str)


def test_main_fonction_et_execution_module(capsys):
    # L'import du module __main__ ne doit rien afficher
    assert cli_main.main(["Amina", "10", "1800"]) == 0, (
        "main() avec 3 arguments valides doit renvoyer le code de sortie 0."
    )
    captured = capsys.readouterr()
    assert captured.out.strip() == "Amina : 10.0 kg -> 18000 FCFA", (
        f"Sortie stdout inattendue : {captured.out!r}."
    )

    assert cli_main.main(["Amina", "10"]) == 1, (
        "main() avec un nombre d'arguments incorrect doit renvoyer 1."
    )
    err_args = capsys.readouterr().err
    assert "Usage" in err_args, (
        f"Le message d'usage doit être écrit sur stderr, obtenu {err_args!r}."
    )

    assert cli_main.main(["Amina", "pas_un_nombre", "1800"]) == 1, (
        "main() avec un poids non numérique doit renvoyer 1."
    )
    assert "Erreur" in capsys.readouterr().err, (
        "Une erreur de conversion doit écrire un message sur stderr."
    )

    assert cli_main.main(["Amina", "-3", "1800"]) == 1, (
        "main() avec un poids négatif doit renvoyer 1."
    )
    assert "Erreur" in capsys.readouterr().err, (
        "Une erreur métier doit écrire un message sur stderr."
    )

    # Exécution réelle via python -m cacao_cli
    package_root = Path(cacao_cli.__file__).resolve().parent.parent
    ok_proc = subprocess.run(
        [sys.executable, "-m", "cacao_cli", "Seydou", "6.5", "2000"],
        cwd=package_root,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    assert ok_proc.returncode == 0, (
        f"python -m cacao_cli doit réussir (code 0), obtenu {ok_proc.returncode} : {ok_proc.stderr}"
    )
    assert ok_proc.stdout.strip() == "Seydou : 6.5 kg -> 13000 FCFA", (
        f"Sortie CLI inattendue : {ok_proc.stdout!r}."
    )

    bad_proc = subprocess.run(
        [sys.executable, "-m", "cacao_cli", "Seydou"],
        cwd=package_root,
        capture_output=True,
        text=True,
        encoding="utf-8",
        check=False,
    )
    assert bad_proc.returncode == 1, (
        f"python -m cacao_cli avec arguments manquants doit renvoyer 1, obtenu {bad_proc.returncode}."
    )
