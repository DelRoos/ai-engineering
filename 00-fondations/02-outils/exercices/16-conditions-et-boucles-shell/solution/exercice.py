"""Solution de l'exercice : conditions et boucles en shell."""

from __future__ import annotations

import fnmatch
import re
import shlex

_VAR_RE = re.compile(r"\$\{([A-Za-z_][A-Za-z0-9_]*)\}|\$([A-Za-z_][A-Za-z0-9_]*)")
_BRACKET_OPEN_RE = re.compile(r"(?:^|\s)\[(?!\[|\s)")
_BRACKET_CLOSE_RE = re.compile(r"(?<!\s|\])\]")
_DOUBLE_BRACKET_CONTENT_RE = re.compile(r"\[\[\s*(.+?)\s*\]\]")


def _expand_vars(token: str, variables: dict[str, object]) -> str:
    """Remplace $VAR et ${VAR} par leur valeur dans `variables`."""
    def _repl(match: re.Match[str]) -> str:
        name = match.group(1) or match.group(2)
        val = variables.get(name, "")
        return str(val)

    return _VAR_RE.sub(_repl, token)


def _strip_outer_quotes(token: str) -> tuple[str, bool]:
    """Retire les guillemets externes et indique si le motif était protégé."""
    if len(token) >= 2 and token[0] == token[-1] and token[0] in {'"', "'"}:
        return token[1:-1], True
    return token, False


def _eval_atomic(
    tokens: list[str],
    is_double: bool,
    files: dict[str, dict[str, object]],
    variables: dict[str, object],
) -> bool:
    """Évalue une expression atomique (unaire ou binaire) dans `[ ... ]` ou `[[ ... ]]`."""
    if not tokens:
        raise ValueError("Expression conditionnelle vide.")

    if tokens[0] == "!":
        return not _eval_atomic(tokens[1:], is_double, files, variables)

    if len(tokens) == 2:
        op, raw_arg = tokens
        arg_unquoted, _ = _strip_outer_quotes(raw_arg)
        val = _expand_vars(arg_unquoted, variables)
        entry = files.get(val)
        if op == "-e":
            return entry is not None
        if op == "-f":
            return entry is not None and entry.get("type") == "file"
        if op == "-d":
            return entry is not None and entry.get("type") == "dir"
        if op == "-s":
            return (
                entry is not None
                and entry.get("type") == "file"
                and int(entry.get("size", 0)) > 0
            )
        if op == "-z":
            return len(val) == 0
        if op == "-n":
            return len(val) > 0
        raise ValueError(f"Opérateur unaire inconnu : {op!r}")

    if len(tokens) == 3:
        raw_left, op, raw_right = tokens
        left_u, _ = _strip_outer_quotes(raw_left)
        right_u, right_quoted = _strip_outer_quotes(raw_right)
        left = _expand_vars(left_u, variables)
        right = _expand_vars(right_u, variables)

        if op in {"=", "=="}:
            if is_double and not right_quoted:
                return fnmatch.fnmatchcase(left, right)
            return left == right
        if op == "!=":
            if is_double and not right_quoted:
                return not fnmatch.fnmatchcase(left, right)
            return left != right

        if op in {"-eq", "-ne", "-lt", "-le", "-gt", "-ge"}:
            try:
                a = int(left)
                b = int(right)
            except ValueError as exc:
                raise ValueError(
                    f"Comparaison entière impossible entre {left!r} et {right!r}."
                ) from exc
            ops = {
                "-eq": a == b,
                "-ne": a != b,
                "-lt": a < b,
                "-le": a <= b,
                "-gt": a > b,
                "-ge": a >= b,
            }
            return ops[op]

        raise ValueError(f"Opérateur binaire inconnu : {op!r}")

    raise ValueError(f"Expression conditionnelle mal formée : {' '.join(tokens)!r}")


def _split_tokens_preserving_quotes(inner: str) -> list[str]:
    """Découpe une expression en jetons tout en conservant les guillemets."""
    lexer = shlex.shlex(inner, posix=False)
    lexer.whitespace_split = True
    return list(lexer)


def evaluate_shell_condition(expr: str, env: dict[str, object] | None = None) -> bool:
    """Évalue une condition bash `[ ... ]` ou `[[ ... ]]` dans un environnement simulé."""
    if not isinstance(expr, str) or not expr.strip():
        raise ValueError("L'expression conditionnelle ne peut pas être vide.")

    text = expr.strip()
    if text.startswith("[[") and text.endswith("]]"):
        is_double = True
        inner = text[2:-2]
        if not inner.startswith(" ") or not inner.endswith(" "):
            raise ValueError("Des espaces sont requis après `[[` et avant `]]`.")
        inner = inner.strip()
    elif text.startswith("[") and text.endswith("]"):
        is_double = False
        inner = text[1:-1]
        if not inner.startswith(" ") or not inner.endswith(" "):
            raise ValueError("Des espaces sont requis après `[` et avant `]`.")
        inner = inner.strip()
    else:
        raise ValueError("L'expression doit être entourée de `[ ... ]` ou `[[ ... ]]`.")

    env = env or {}
    files = env.get("files", {})
    variables = env.get("vars", {})
    if not isinstance(files, dict) or not isinstance(variables, dict):
        raise TypeError("`env['files']` et `env['vars']` doivent être des dictionnaires.")

    tokens = _split_tokens_preserving_quotes(inner)
    if not is_double and ("&&" in tokens or "||" in tokens):
        raise ValueError("Les opérateurs `&&` et `||` ne sont pas valides dans `[ ... ]`.")

    # Découpe sur || puis && (priorité standard)
    or_groups: list[list[str]] = []
    cur: list[str] = []
    for tok in tokens:
        if tok == "||":
            or_groups.append(cur)
            cur = []
        else:
            cur.append(tok)
    or_groups.append(cur)

    for or_part in or_groups:
        and_groups: list[list[str]] = []
        cur_and: list[str] = []
        for tok in or_part:
            if tok == "&&":
                and_groups.append(cur_and)
                cur_and = []
            else:
                cur_and.append(tok)
        and_groups.append(cur_and)

        if all(_eval_atomic(part, is_double, files, variables) for part in and_groups):
            return True
    return False


def audit_conditions_and_loops(script_text: str) -> list[dict[str, object]]:
    """Détecte les erreurs de crochets, les opérateurs texte sur des nombres et les blocs non fermés."""
    if not isinstance(script_text, str) or not script_text.strip():
        raise ValueError("Le script ne peut pas être vide.")

    findings: list[dict[str, object]] = []
    if_balance = 0
    loop_balance = 0

    for line_no, raw_line in enumerate(script_text.splitlines(), start=1):
        stripped = raw_line.strip()
        if not stripped or stripped.startswith("#"):
            continue

        if _BRACKET_OPEN_RE.search(stripped) or _BRACKET_CLOSE_RE.search(stripped):
            findings.append(
                {
                    "line": line_no,
                    "code": "missing_bracket_space",
                    "content": stripped,
                }
            )

        for match in _DOUBLE_BRACKET_CONTENT_RE.finditer(stripped):
            inner = match.group(1)
            tokens = _split_tokens_preserving_quotes(inner)
            if ">" in tokens or "<" in tokens:
                findings.append(
                    {
                        "line": line_no,
                        "code": "string_op_for_number",
                        "content": stripped,
                    }
                )
                break

        first_word = stripped.split()[0]
        if first_word == "if":
            if_balance += 1
        elif first_word == "fi" or stripped.endswith("; fi"):
            if_balance -= 1

        if first_word in {"for", "while"}:
            loop_balance += 1
        elif first_word == "done" or stripped.endswith("; done"):
            loop_balance -= 1

    if if_balance != 0:
        findings.append(
            {
                "line": 0,
                "code": "unclosed_if",
                "content": "Bloc if/fi déséquilibré",
            }
        )
    if loop_balance != 0:
        findings.append(
            {
                "line": 0,
                "code": "unclosed_loop",
                "content": "Boucle for/while sans done correspondant",
            }
        )

    return findings


def build_check_pages_script(pages_dir: str, min_stock: int) -> str:
    """Construit un script bash de contrôle des fiches Markdown et du stock minimal."""
    if not isinstance(pages_dir, str) or not pages_dir.strip():
        raise ValueError("`pages_dir` ne peut pas être vide.")
    if not isinstance(min_stock, int) or isinstance(min_stock, bool) or min_stock < 0:
        raise ValueError("`min_stock` doit être un entier positif ou nul.")

    directory = pages_dir.strip()
    lines = [
        "#!/usr/bin/env bash",
        "set -euo pipefail",
        "# Controle les fiches Markdown et le stock minimal de la cooperative de Kara",
        "",
        f'PAGES_DIR="{directory}"',
        f'STOCK="${{1:-{min_stock}}}"',
        "",
        'if [[ ! -d "$PAGES_DIR" ]]; then',
        '    echo "Erreur : dossier $PAGES_DIR absent" >&2',
        "    exit 1",
        "fi",
        "",
        f'if [[ "$STOCK" -lt {min_stock} ]]; then',
        '    echo "Alerte : stock faible ($STOCK sacs)" >&2',
        "    exit 1",
        "fi",
        "",
        'for fichier in "$PAGES_DIR"/*.md; do',
        '    if [[ -f "$fichier" && -s "$fichier" ]]; then',
        '        echo "OK : $fichier"',
        "    else",
        '        echo "A completer : $fichier"',
        "    fi",
        "done",
        "",
        "exit 0",
        "",
    ]
    return "\n".join(lines)
