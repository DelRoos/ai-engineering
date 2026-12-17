# Indices — Journal de caisse avec else et finally

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Une piste</summary>

1. Le bloc `else:` s'exécute uniquement si le bloc `try:` s'est terminé sans exception.
2. Le bloc `finally:` s'exécute **toujours**, même si `try`, `except` ou `else` contient un `return`, et même si une exception non attrapée remonte.

</details>

<details>
<summary>Indice 2 — La méthode</summary>

Dans `execute_with_cleanup`, mets uniquement `result = action()` dans `try:`. Place `return ("erreur", None)` dans `except (ValueError, ZeroDivisionError):`, `cleanup_log.append("succes")` et `return ("ok", result)` dans `else:`, et `cleanup_log.append("nettoyage")` dans `finally:`.

</details>

<details>
<summary>Indice 3 — Presque la solution</summary>

Pour `process_daily_file`, ouvre le fichier avec `with open(file_path, "r", encoding="utf-8") as file:` à l'intérieur du `try:`, parcours les lignes, ignore `if not stripped:` puis `total += int(stripped)`. Gère `except (FileNotFoundError, ValueError):` pour ajouter `"echec"` et renvoyer `-1`, puis `else:` pour `"valide"` et `return total`, puis `finally:` pour `"termine"`.

</details>

<details>
<summary>L'ordre dans cleanup_log ou status_log n'est pas le bon ?</summary>

Vérifie que `"succes"` (ou `"valide"`) est bien ajouté dans `else:` et `"nettoyage"` (ou `"termine"`) dans `finally:`. Python exécute `else:` avant `finally:`.

</details>
