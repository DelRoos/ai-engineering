"""Solution de l'exercice : premier script shell, shebang, mode strict et variables."""

from __future__ import annotations

import re

_ASSIGN_SPACES_RE = re.compile(r"^\s*[A-Za-z_][A-Za-z0-9_]*(?:\s+=|=\s+)")


def validate_script_header(script_text: str) -> dict[str, object]:
    """Vérifie le shebang, le mode strict `set -euo pipefail` et les commentaires d'un script."""
    if not isinstance(script_text, str) or not script_text.strip():
        raise ValueError("Le contenu du script ne peut pas être vide.")

    lines = script_text.splitlines()
    first_line = lines[0].strip()

    has_shebang = first_line.startswith("#!")
    shebang = first_line if has_shebang else None
    shebang_portable = first_line == "#!/usr/bin/env bash"

    has_strict_mode = False
    comment_lines = 0

    for idx, raw_line in enumerate(lines):
        stripped = raw_line.strip()
        if idx == 0 and has_shebang:
            continue
        if stripped.startswith("#"):
            comment_lines += 1
            continue
        if stripped == "set -euo pipefail":
            has_strict_mode = True

    issues: list[str] = []
    if not has_shebang:
        issues.append("missing_shebang")
    elif not shebang_portable:
        issues.append("non_portable_shebang")

    if not has_strict_mode:
        issues.append("missing_strict_mode")

    return {
        "has_shebang": has_shebang,
        "shebang_portable": shebang_portable,
        "shebang": shebang,
        "has_strict_mode": has_strict_mode,
        "comment_lines": comment_lines,
        "issues": issues,
        "valid": len(issues) == 0,
    }


def _scan_line_quotes(line: str) -> tuple[bool, bool]:
    """Détecte les variables non protégées et les variables figées entre guillemets simples."""
    in_single = False
    in_double = False
    has_unquoted = False
    has_single_quoted = False

    i = 0
    n = len(line)
    while i < n:
        ch = line[i]
        if ch == "\\" and not in_single and i + 1 < n:
            i += 2
            continue
        if ch == "'" and not in_double:
            in_single = not in_single
            i += 1
            continue
        if ch == '"' and not in_single:
            in_double = not in_double
            i += 1
            continue

        if ch == "$" and i + 1 < n:
            nxt = line[i + 1]
            # On ignore $(...) ici pour se concentrer sur les variables ($VAR, ${VAR}, $1, $@)
            is_var = nxt.isalpha() or nxt in {"_", "{", "@"} or nxt.isdigit()
            if is_var:
                if in_single:
                    has_single_quoted = True
                elif not in_double:
                    has_unquoted = True
        i += 1

    return has_unquoted, has_single_quoted


def diagnose_variable_issues(script_text: str) -> list[dict[str, object]]:
    """Repère les erreurs courantes de variables : espaces autour de `=`, guillemets manquants ou simples."""
    if not isinstance(script_text, str) or not script_text.strip():
        raise ValueError("Le contenu du script ne peut pas être vide.")

    findings: list[dict[str, object]] = []
    for line_no, raw_line in enumerate(script_text.splitlines(), start=1):
        stripped = raw_line.strip()
        if not stripped or stripped.startswith("#"):
            continue

        if _ASSIGN_SPACES_RE.match(raw_line):
            findings.append(
                {
                    "line": line_no,
                    "code": "assignment_spaces",
                    "content": stripped,
                }
            )

        has_unquoted, has_single_quoted = _scan_line_quotes(stripped)
        if has_unquoted:
            findings.append(
                {
                    "line": line_no,
                    "code": "unquoted_variable",
                    "content": stripped,
                }
            )
        if has_single_quoted:
            findings.append(
                {
                    "line": line_no,
                    "code": "single_quoted_variable",
                    "content": stripped,
                }
            )

    return findings


def build_export_script(script_name: str, default_product: str, target_dir: str) -> str:
    """Construit un script bash propre avec shebang portable, mode strict et variables protégées."""
    for label, val in (
        ("script_name", script_name),
        ("default_product", default_product),
        ("target_dir", target_dir),
    ):
        if not isinstance(val, str) or not val.strip():
            raise ValueError(f"Le paramètre {label} ne peut pas être vide.")

    name = script_name.strip()
    product = default_product.strip()
    directory = target_dir.strip()

    lines = [
        "#!/usr/bin/env bash",
        "set -euo pipefail",
        f"# Script {name} : export des lots de la cooperative de Kara",
        "",
        f'PRODUIT_DEFAUT="{product}"',
        f'DOSSIER_CIBLE="{directory}"',
        "DATE_JOUR=$(date +%Y-%m-%d)",
        'PRODUIT="${1:-$PRODUIT_DEFAUT}"',
        "",
        'mkdir -p "$DOSSIER_CIBLE"',
        'echo "Export $PRODUIT vers $DOSSIER_CIBLE le $DATE_JOUR"',
        "exit 0",
        "",
    ]
    return "\n".join(lines)
