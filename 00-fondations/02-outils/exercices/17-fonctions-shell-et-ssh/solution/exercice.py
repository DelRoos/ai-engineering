"""Solution de l'exercice : fonctions shell et accès distant SSH."""

from __future__ import annotations

import re

_FUNC_START_RE = re.compile(r"^\s*(?:function\s+)?([A-Za-z_][A-Za-z0-9_]*)\s*\(\s*\)\s*\{(.*)$")
_ASSIGN_RE = re.compile(r"^\s*([A-Za-z_][A-Za-z0-9_]*)=")
_LOCAL_ASSIGN_RE = re.compile(r"^\s*local\s+[A-Za-z_][A-Za-z0-9_]*")


def parse_ssh_config(config_text: str) -> dict[str, dict[str, object]]:
    """Analyse le contenu d'un fichier `~/.ssh/config` en dictionnaire indexé par `Host`."""
    if not isinstance(config_text, str) or not config_text.strip():
        raise ValueError("Le contenu de la configuration SSH ne peut pas être vide.")

    hosts: dict[str, dict[str, object]] = {}
    current_alias: str | None = None

    for raw_line in config_text.splitlines():
        line = raw_line.strip()
        if not line or line.startswith("#"):
            continue

        parts = line.split(None, 1)
        if len(parts) != 2:
            raise ValueError(f"Directive SSH invalide : {line!r}")
        key, value = parts[0].lower(), parts[1].strip()

        if key == "host":
            current_alias = value
            if current_alias not in hosts:
                hosts[current_alias] = {"port": 22}
            continue

        if current_alias is None:
            raise ValueError(f"Directive {parts[0]!r} trouvée avant tout bloc Host.")

        if key == "hostname":
            hosts[current_alias]["hostname"] = value
        elif key == "user":
            hosts[current_alias]["user"] = value
        elif key == "port":
            try:
                port = int(value)
            except ValueError as exc:
                raise ValueError(f"Port SSH invalide : {value!r}") from exc
            if not (1 <= port <= 65535):
                raise ValueError(f"Port SSH hors plage (1-65535) : {port}")
            hosts[current_alias]["port"] = port

    if not hosts:
        raise ValueError("Aucun bloc Host trouvé dans la configuration SSH.")

    for alias, data in hosts.items():
        if "hostname" not in data or "user" not in data:
            raise ValueError(
                f"Le bloc Host {alias!r} doit définir au moins Hostname et User."
            )

    return hosts


def build_transfer_command(
    tool: str,
    source: str,
    target_path: str,
    host_alias: str,
    host_config: dict[str, object] | None = None,
    use_alias: bool = True,
    recursive: bool = False,
) -> str:
    """Construit une commande `scp` ou `rsync` avec ou sans raccourci `~/.ssh/config`."""
    if tool not in {"scp", "rsync"}:
        raise ValueError(f"Outil non supporté : {tool!r} (attendu 'scp' ou 'rsync').")
    for label, val in (
        ("source", source),
        ("target_path", target_path),
        ("host_alias", host_alias),
    ):
        if not isinstance(val, str) or not val.strip():
            raise ValueError(f"Le paramètre {label} ne peut pas être vide.")

    src = source.strip()
    dst_path = target_path.strip()
    alias = host_alias.strip()

    if use_alias:
        dest = f"{alias}:{dst_path}"
        port = 22
    else:
        if not isinstance(host_config, dict):
            raise ValueError("`host_config` est requis lorsque `use_alias` vaut False.")
        hostname = str(host_config.get("hostname", "")).strip()
        user = str(host_config.get("user", "")).strip()
        if not hostname or not user:
            raise ValueError("`host_config` doit contenir 'hostname' et 'user'.")
        port = int(host_config.get("port", 22))
        dest = f"{user}@{hostname}:{dst_path}"

    if tool == "scp":
        parts = ["scp"]
        if not use_alias and port != 22:
            parts.extend(["-P", str(port)])
        if recursive:
            parts.append("-r")
        parts.extend([src, dest])
        return " ".join(parts)

    parts = ["rsync", "-avz"]
    if not use_alias and port != 22:
        parts.extend(["-e", f'"ssh -p {port}"'])
    parts.extend([src, dest])
    return " ".join(parts)


def audit_shell_functions(script_text: str) -> list[dict[str, object]]:
    """Audite les fonctions bash : accolades, `local` et arguments de `return`."""
    if not isinstance(script_text, str) or not script_text.strip():
        raise ValueError("Le contenu du script ne peut pas être vide.")

    findings: list[dict[str, object]] = []
    in_function = False
    brace_depth = 0

    for line_no, raw_line in enumerate(script_text.splitlines(), start=1):
        stripped = raw_line.strip()
        if not stripped or stripped.startswith("#"):
            continue

        func_match = _FUNC_START_RE.match(stripped)
        if func_match and not in_function:
            rest = func_match.group(2)
            brace_error = bool(rest and not rest.startswith(" "))
            if "}" in rest:
                idx_close = rest.rfind("}")
                before_close = rest[:idx_close]
                if idx_close > 0 and (
                    not before_close.endswith(" ")
                    or not before_close.rstrip().endswith(";")
                ):
                    brace_error = True
                if brace_error:
                    findings.append(
                        {
                            "line": line_no,
                            "code": "missing_brace_space",
                            "content": stripped,
                        }
                    )
                continue
            if brace_error:
                findings.append(
                    {
                        "line": line_no,
                        "code": "missing_brace_space",
                        "content": stripped,
                    }
                )
            in_function = True
            brace_depth = 1
            continue

        if in_function:
            if "{" in stripped:
                brace_depth += stripped.count("{")
            if "}" in stripped:
                brace_depth -= stripped.count("}")
                if brace_depth <= 0:
                    in_function = False
                    brace_depth = 0
                continue

            if stripped.startswith("return "):
                arg = stripped[len("return ") :].strip().strip('"').strip("'")
                if arg != "$?":
                    try:
                        code_val = int(arg)
                        valid_code = 0 <= code_val <= 255
                    except ValueError:
                        valid_code = False
                    if not valid_code:
                        findings.append(
                            {
                                "line": line_no,
                                "code": "non_numeric_return",
                                "content": stripped,
                            }
                        )
            elif _ASSIGN_RE.match(stripped) and not _LOCAL_ASSIGN_RE.match(stripped):
                findings.append(
                    {
                        "line": line_no,
                        "code": "global_var_in_function",
                        "content": stripped,
                    }
                )

    return findings
