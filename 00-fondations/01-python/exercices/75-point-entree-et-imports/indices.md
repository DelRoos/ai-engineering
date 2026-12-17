# Indices — Point d'entrée __main__ et chemin d'import

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Nettoyer sys.path même en cas d'erreur</summary>

Utilise un bloc `try ... finally` autour de `importlib.import_module(...)` dans `load_plugin_from_dir`. Mémorise dans un booléen si le dossier était absent de `sys.path` avant l'ajout, afin de ne le retirer que si c'est toi qui l'as ajouté.

</details>

<details>
<summary>Indice 2 — Tester main() sans lancer un sous-processus</summary>

Le paramètre `argv: list[str] | None = None` permet aux tests d'appeler `main(["Amina", "10", "1800"])` directement, tout en utilisant `sys.argv[1:]` lors d'un appel en ligne de commande via `python -m cacao_cli`.

</details>

<details>
<summary>Indice 3 — Erreur fréquente sur les messages d'erreur CLI</summary>

Écris les messages d'usage et d'erreur sur `sys.stderr` (avec `print(..., file=sys.stderr)`), pas sur `sys.stdout`. Et renvoie `1` (ou lève `SystemExit(1)` dans le bloc `if __name__ == "__main__":`) pour signaler l'échec au terminal.

</details>
