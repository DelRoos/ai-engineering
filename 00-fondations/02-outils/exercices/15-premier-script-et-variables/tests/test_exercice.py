"""Tests de l'exercice « Premier script shell et variables »."""

import pytest
from exercice import (
    build_export_script,
    diagnose_variable_issues,
    validate_script_header,
)


def test_validate_script_header():
    bon_script = (
        "#!/usr/bin/env bash\n"
        "set -euo pipefail\n"
        "# Sauvegarde des ventes de Kara\n"
        "# Deuxieme commentaire\n"
        'echo "Pret"\n'
    )
    res_ok = validate_script_header(bon_script)
    assert res_ok == {
        "has_shebang": True,
        "shebang_portable": True,
        "shebang": "#!/usr/bin/env bash",
        "has_strict_mode": True,
        "comment_lines": 2,
        "issues": [],
        "valid": True,
    }, f"Un script conforme doit être valide : {res_ok}"

    script_bin_bash = "#!/bin/bash\necho ok\n"
    res_bin = validate_script_header(script_bin_bash)
    assert res_bin["has_shebang"] is True, "Le shebang #!/bin/bash doit être détecté."
    assert res_bin["shebang_portable"] is False, (
        "#!/bin/bash n'est pas le shebang portable #!/usr/bin/env bash."
    )
    assert res_bin["has_strict_mode"] is False, "set -euo pipefail est absent."
    assert res_bin["issues"] == ["non_portable_shebang", "missing_strict_mode"], (
        f"Problèmes attendus pour #!/bin/bash sans mode strict : {res_bin['issues']}"
    )
    assert res_bin["valid"] is False, "Un script sans mode strict ne doit pas être valide."

    script_ligne_vide = "\n#!/usr/bin/env bash\nset -euo pipefail\n"
    res_vide = validate_script_header(script_ligne_vide)
    assert res_vide["has_shebang"] is False, (
        "Un shebang précédé d'une ligne vide en ligne 1 n'est pas reconnu par le système."
    )
    assert "missing_shebang" in res_vide["issues"], (
        "missing_shebang doit être signalé si la ligne 1 est vide."
    )

    for invalide in ("", "   \n\t"):
        with pytest.raises(ValueError):
            validate_script_header(invalide)


def test_diagnose_variable_issues():
    script_fautif = (
        "#!/usr/bin/env bash\n"
        "# Ce commentaire avec $IGNORED et NOM = 1 ne compte pas\n"
        'VILLE = "Kara Nord"\n'
        "mkdir $VILLE\n"
        "echo '$VILLE'\n"
        'echo "$VILLE"\n'
    )
    diags = diagnose_variable_issues(script_fautif)
    codes = [(d["line"], d["code"]) for d in diags]
    assert codes == [
        (3, "assignment_spaces"),
        (4, "unquoted_variable"),
        (5, "single_quoted_variable"),
    ], f"Diagnostics inattendus : {diags}"

    script_egal_droite = 'LOT= "kar02"\nprintf "%s\\n" $@\n'
    diags_droite = diagnose_variable_issues(script_egal_droite)
    assert [(d["line"], d["code"]) for d in diags_droite] == [
        (1, "assignment_spaces"),
        (2, "unquoted_variable"),
    ], f"L'espace après '=' et $@ sans guillemets doivent être détectés : {diags_droite}"

    with pytest.raises(ValueError):
        diagnose_variable_issues("   ")


def test_build_export_script():
    script = build_export_script("export_lome.sh", "Savon noir", "/var/backups/kara")
    header = validate_script_header(script)
    assert header["valid"] is True, (
        f"Le script généré doit avoir un en-tête valide : {header}"
    )
    assert header["comment_lines"] >= 1, (
        "Le script généré doit contenir au moins un commentaire explicatif."
    )
    assert diagnose_variable_issues(script) == [], (
        "Le script généré ne doit contenir aucune erreur de variable."
    )
    assert "Savon noir" in script, "Le produit par défaut doit apparaître dans le script."
    assert "/var/backups/kara" in script, "Le dossier cible doit apparaître dans le script."
    assert "DATE_JOUR=$(date +%Y-%m-%d)" in script, (
        "La capture de date $(date +%Y-%m-%d) doit figurer dans le script."
    )
    assert "exit 0" in script, "Le script doit se terminer proprement par exit 0."

    for args in (("", "Savon", "/tmp"), ("ok.sh", "   ", "/tmp"), ("ok.sh", "Savon", "")):
        with pytest.raises(ValueError):
            build_export_script(*args)
