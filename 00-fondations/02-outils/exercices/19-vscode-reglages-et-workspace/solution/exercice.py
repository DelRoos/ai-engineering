"""Solution de l'exercice : réglages VS Code et extensions de l'espace de travail."""

from __future__ import annotations

import json

_REQUIRED_EXTENSIONS = ("ms-python.python", "charliermarsh.ruff")
_HEAVY_KEYWORDS = ("pack", "copilot", "tabnine", "kite")
_UNSAFE_WORKSPACE_KEYS = {
    "git.path",
    "terminal.external.linuxExec",
    "terminal.external.windowsExec",
    "terminal.external.osxExec",
}


def _is_heavy_extension(ext_id: str) -> bool:
    """Indique si l'identifiant correspond à un pack ou à une extension lourde."""
    lowered = ext_id.lower()
    return any(keyword in lowered for keyword in _HEAVY_KEYWORDS)


def _parse_json_object(raw_json: str, label: str) -> dict[str, object]:
    """Parse une chaîne JSON et vérifie qu'elle représente un objet JSON."""
    if not isinstance(raw_json, str) or not raw_json.strip():
        raise ValueError(f"Le contenu JSON ({label}) ne peut pas être vide.")
    try:
        data = json.loads(raw_json)
    except json.JSONDecodeError as exc:
        raise ValueError(f"JSON invalide ({label}) : {exc.msg}") from exc
    if type(data) is not dict:
        raise ValueError(f"La racine du JSON ({label}) doit être un objet {{...}}.")
    return data


def audit_extensions_config(extensions_json: str) -> dict[str, object]:
    """Vérifie `.vscode/extensions.json` : extensions requises et absence d'ajouts lourds."""
    data = _parse_json_object(extensions_json, "extensions.json")
    recommendations = data.get("recommendations")
    if not isinstance(recommendations, list) or not all(
        isinstance(item, str) and item.strip() for item in recommendations
    ):
        raise ValueError(
            "La clé 'recommendations' doit contenir une liste de chaînes non vides."
        )

    cleaned = [item.strip() for item in recommendations]
    missing_required = [ext for ext in _REQUIRED_EXTENSIONS if ext not in cleaned]
    heavy_extensions = [ext for ext in cleaned if _is_heavy_extension(ext)]

    return {
        "recommendations": cleaned,
        "missing_required": missing_required,
        "heavy_extensions": heavy_extensions,
        "valid": len(missing_required) == 0 and len(heavy_extensions) == 0,
    }


def resolve_python_formatting(
    user_settings_json: str,
    workspace_settings_json: str,
) -> dict[str, object]:
    """Calcule la configuration Python effective selon les priorités de VS Code."""
    user_cfg = _parse_json_object(user_settings_json, "user settings")
    workspace_cfg = _parse_json_object(workspace_settings_json, "workspace settings")

    user_py = user_cfg.get("[python]", {})
    workspace_py = workspace_cfg.get("[python]", {})
    if type(user_py) is not dict or type(workspace_py) is not dict:
        raise ValueError("Le bloc '[python]' doit être un objet JSON.")

    # Ordre de priorité VS Code : utilisateur -> espace de travail -> [python] utilisateur -> [python] espace de travail
    layers = (user_cfg, workspace_cfg, user_py, workspace_py)

    default_formatter: str | None = None
    format_on_save = False
    for layer in layers:
        if "editor.defaultFormatter" in layer:
            val = layer["editor.defaultFormatter"]
            default_formatter = val if isinstance(val, str) else None
        if "editor.formatOnSave" in layer:
            format_on_save = bool(layer["editor.formatOnSave"])

    unsafe_workspace_keys = [
        key for key in workspace_cfg if key in _UNSAFE_WORKSPACE_KEYS
    ]

    return {
        "default_formatter": default_formatter,
        "format_on_save": format_on_save,
        "ruff_ready": default_formatter == "charliermarsh.ruff" and format_on_save is True,
        "unsafe_workspace_keys": unsafe_workspace_keys,
    }


def build_workspace_configs(
    tab_size: int = 4,
    extra_recommendations: list[str] | None = None,
) -> dict[str, str]:
    """Génère `.vscode/settings.json` et `.vscode/extensions.json` pour le projet."""
    if isinstance(tab_size, bool) or not isinstance(tab_size, int) or not (1 <= tab_size <= 8):
        raise ValueError("tab_size doit être un entier compris entre 1 et 8.")

    recommendations = list(_REQUIRED_EXTENSIONS)
    if extra_recommendations is not None:
        for ext in extra_recommendations:
            if not isinstance(ext, str) or "." not in ext or " " in ext.strip():
                raise ValueError(
                    f"Identifiant d'extension invalide : {ext!r} (format attendu : editeur.nom)."
                )
            ext_clean = ext.strip()
            if _is_heavy_extension(ext_clean):
                raise ValueError(
                    f"Extension lourde ou pack refusé sur 8 Go de RAM : {ext_clean!r}."
                )
            if ext_clean not in recommendations:
                recommendations.append(ext_clean)

    settings_obj = {
        "editor.tabSize": tab_size,
        "editor.insertSpaces": True,
        "markdown.validate.enabled": True,
        "[python]": {
            "editor.defaultFormatter": "charliermarsh.ruff",
            "editor.formatOnSave": True,
        },
    }
    extensions_obj = {"recommendations": recommendations}

    return {
        "settings_json": json.dumps(settings_obj, indent=4, ensure_ascii=False),
        "extensions_json": json.dumps(extensions_obj, indent=4, ensure_ascii=False),
    }
