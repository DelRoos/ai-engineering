"""Se sert de tes trois fonctions (starter/exercice.py) sur ton vrai dépôt, sans réseau.

Depuis la racine du dépôt :
    python .../mon_badge.py workflow <exercice> <exercice>…   écrit le fichier du workflow
    python .../mon_badge.py badge <ton-pseudo> [depot]        affiche le Markdown du badge
    python .../mon_badge.py verifier <ton-pseudo> [depot]     dit ce qui manque à ton clone
"""

import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[3]
ORIGINAL_URL = "https://github.com/DelRoos/ai-engineering"
ADVICE = {
    "origin": "le remote origin ne désigne pas ton fork (étape 4)",
    "upstream": "le remote upstream ne désigne pas le dépôt de la formation (étape 4)",
    "branche": "la branche mes-exercices n'existe pas (étape 2)",
    "workflow": "le dernier commit de mes-exercices ne contient pas le workflow (étape 6)",
    "push": "ton dernier commit n'est pas sur origin/mes-exercices (étape 7)",
}

sys.path.insert(0, str(HERE / "starter"))
from exercice import WORKFLOW_PATH, build_badge, build_workflow, find_missing


def write_workflow(paths: list[str]) -> None:
    """Écrit le workflow dans le dépôt, si chaque chemin mène bien à un exercice."""
    text = build_workflow(paths)
    for path in paths:
        if not (ROOT / path / "tests").is_dir():
            raise ValueError(f"{path} n'est pas un exercice : vérifie le chemin.")
    file = ROOT / WORKFLOW_PATH
    file.parent.mkdir(parents=True, exist_ok=True)
    file.write_text(text, encoding="utf-8")
    print(f"Fichier écrit : {WORKFLOW_PATH}")


def check(account: str, repo: str) -> int:
    """Affiche les points qui manquent au clone, et renvoie 0 s'il n'en manque aucun."""
    missing = find_missing(ROOT, f"https://github.com/{account}/{repo}", ORIGINAL_URL)
    for point in missing:
        print(f"✗ {point} : {ADVICE[point]}")
    if missing:
        return 1
    print("✓ Ton clone est prêt. Le badge, lui, se regarde sur GitHub.")
    return 0


def main(args: list[str]) -> int:
    """Lit la commande et ses arguments, puis appelle la bonne fonction."""
    if len(args) >= 2 and args[0] == "workflow":
        write_workflow(args[1:])
        return 0
    if len(args) in (2, 3) and args[0] in ("badge", "verifier"):
        account = args[1]
        repo = args[2] if len(args) == 3 else "ai-engineering"
        if args[0] == "verifier":
            return check(account, repo)
        print(build_badge(account, repo))
        return 0
    print(__doc__, file=sys.stderr)
    return 2


if __name__ == "__main__":
    try:
        sys.exit(main(sys.argv[1:]))
    except NotImplementedError as error:
        sys.exit(f"Une fonction de starter/exercice.py n'est pas encore écrite. {error}")
    except ValueError as error:
        sys.exit(f"Erreur : {error}")
