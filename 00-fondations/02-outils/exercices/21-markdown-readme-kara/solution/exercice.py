"""Solution de l'exercice : valider et générer un README.md GFM pour Kara."""

from __future__ import annotations

import re

_IMAGE_RE = re.compile(r"!\[([^\]]*)\]\(([^)\n]+)\)")
_LINK_RE = re.compile(r"(?<!!)\[([^\]]+)\]\(([^)\n]+)\)")
_TABLE_SEP_RE = re.compile(r"^\s*\|?(?:\s*:?-{3,}:?\s*\|)+\s*:?-{3,}:?\s*\|?\s*$")
_TASK_RE = re.compile(r"^\s*-\s+\[([ xX])\]\s+.+$")


def _is_absolute_local_path(url: str) -> bool:
    """Détecte les chemins locaux absolus qui cassent sur GitHub."""
    cleaned = url.strip()
    if re.match(r"^[A-Za-z]:\\", cleaned):
        return True
    return cleaned.startswith(("/Users/", "/home/", "file://"))


def validate_markdown_readme(markdown_text: str) -> dict[str, object]:
    """Vérifie la structure GFM complète d'un fichier README.md."""
    if not isinstance(markdown_text, str) or not markdown_text.strip():
        raise ValueError("Le contenu Markdown ne peut pas être vide.")

    lines = markdown_text.splitlines()
    has_h1 = False
    has_h2 = False
    has_table = False
    images: list[dict[str, str]] = []
    links: list[dict[str, str]] = []
    code_blocks: list[str] = []
    tasks_done = 0
    tasks_todo = 0
    absolute_local_paths: list[str] = []

    in_code_block = False
    fence_char = ""
    fence_len = 0

    for idx, line in enumerate(lines):
        stripped = line.strip()

        # Gestion des blocs de code clôturés (``` ou ~~~)
        if not in_code_block:
            if stripped.startswith(("```", "~~~")):
                fence_char = stripped[0]
                fence_len = len(stripped) - len(stripped.lstrip(fence_char))
                lang = stripped[fence_len:].strip()
                code_blocks.append(lang)
                in_code_block = True
                continue
        else:
            if (
                stripped.startswith(fence_char * fence_len)
                and stripped.strip(fence_char) == ""
            ):
                in_code_block = False
                fence_char = ""
                fence_len = 0
            continue

        if line.startswith("# "):
            has_h1 = True
        elif line.startswith("## "):
            has_h2 = True

        # Images et liens (en ignorant les backticks en ligne)
        line_no_inline_code = re.sub(r"`[^`]+`", "", line)
        for alt, url in _IMAGE_RE.findall(line_no_inline_code):
            images.append({"alt": alt, "url": url})
            if _is_absolute_local_path(url):
                absolute_local_paths.append(url)
        for text, url in _LINK_RE.findall(line_no_inline_code):
            links.append({"text": text, "url": url})
            if _is_absolute_local_path(url):
                absolute_local_paths.append(url)

        # Listes de tâches GFM
        task_match = _TASK_RE.match(line)
        if task_match:
            if task_match.group(1).lower() == "x":
                tasks_done += 1
            else:
                tasks_todo += 1

        # Tableau GFM : ligne précédente avec |, précédée d'une ligne vide (ou début)
        if idx >= 1 and _TABLE_SEP_RE.match(line) and "|" in lines[idx - 1]:
            preceded_by_blank = idx == 1 or lines[idx - 2].strip() == ""
            if preceded_by_blank:
                has_table = True

    missing_alt_images = sum(1 for img in images if not img["alt"].strip())
    unlabeled_code_blocks = sum(1 for lang in code_blocks if not lang)

    issues: list[str] = []
    if not has_h1:
        issues.append("missing_h1")
    if not has_h2:
        issues.append("missing_h2")
    if not has_table:
        issues.append("missing_table")
    if not images:
        issues.append("missing_image")
    if missing_alt_images > 0:
        issues.append("empty_alt_text")
    if not links:
        issues.append("missing_link")
    if not code_blocks:
        issues.append("missing_code_block")
    if unlabeled_code_blocks > 0:
        issues.append("unlabeled_code_block")
    if tasks_done + tasks_todo == 0:
        issues.append("missing_task_list")
    if absolute_local_paths:
        issues.append("absolute_local_path")

    return {
        "has_h1": has_h1,
        "has_h2": has_h2,
        "has_table": has_table,
        "images": images,
        "missing_alt_images": missing_alt_images,
        "links": links,
        "code_blocks": code_blocks,
        "unlabeled_code_blocks": unlabeled_code_blocks,
        "tasks": {"done": tasks_done, "todo": tasks_todo},
        "absolute_local_paths": absolute_local_paths,
        "issues": issues,
        "valid": len(issues) == 0,
    }


def _escape_pipe(value: str) -> str:
    """Échappe les barres verticales dans une cellule GFM."""
    return value.replace("|", r"\|")


def build_price_table(products: list[dict[str, object]]) -> str:
    """Construit un tableau GFM de tarifs avec prix alignés à droite."""
    if not isinstance(products, list) or not products:
        raise ValueError("La liste des produits ne peut pas être vide.")

    rows = [
        "| Produit | Conditionnement | Prix (FCFA) |",
        "| :--- | :--- | ---: |",
    ]
    for item in products:
        name = item.get("name")
        unit = item.get("unit")
        price = item.get("price_fcfa")
        if not isinstance(name, str) or not name.strip():
            raise ValueError("Chaque produit doit avoir un nom non vide.")
        if not isinstance(unit, str) or not unit.strip():
            raise ValueError("Chaque produit doit avoir un conditionnement non vide.")
        if isinstance(price, bool) or not isinstance(price, int) or price < 0:
            raise ValueError("Le prix en FCFA doit être un entier positif ou nul.")

        rows.append(
            f"| {_escape_pipe(name.strip())} | {_escape_pipe(unit.strip())} | {price} |"
        )

    return "\n".join(rows)


def build_kara_readme(
    project_title: str,
    logo_path: str,
    logo_alt: str,
    guide_path: str,
    products: list[dict[str, object]],
    run_command: str,
    tasks: list[tuple[str, bool]],
) -> str:
    """Génère un README.md GFM complet pour la coopérative de Kara."""
    for label, val in (
        ("project_title", project_title),
        ("logo_path", logo_path),
        ("logo_alt", logo_alt),
        ("guide_path", guide_path),
        ("run_command", run_command),
    ):
        if not isinstance(val, str) or not val.strip():
            raise ValueError(f"Le paramètre {label} ne peut pas être vide.")

    if _is_absolute_local_path(logo_path) or _is_absolute_local_path(guide_path):
        raise ValueError("Les chemins logo_path et guide_path doivent être relatifs.")

    if not isinstance(tasks, list) or not tasks:
        raise ValueError("La liste des tâches ne peut pas être vide.")

    task_lines: list[str] = []
    for label, done in tasks:
        if not isinstance(label, str) or not label.strip():
            raise ValueError("Chaque tâche doit avoir un libellé non vide.")
        mark = "x" if done else " "
        task_lines.append(f"- [{mark}] {label.strip()}")

    table = build_price_table(products)

    sections = [
        f"# {project_title.strip()}",
        f"![{logo_alt.strip()}]({logo_path.strip()})",
        f"Consulte le [guide d'utilisation]({guide_path.strip()}) avant de démarrer.",
        "## Tarifs de la coopérative",
        table,
        "## Lancement",
        f"```bash\n{run_command.strip()}\n```",
        "## Avancement",
        "\n".join(task_lines),
    ]
    return "\n\n".join(sections) + "\n"
