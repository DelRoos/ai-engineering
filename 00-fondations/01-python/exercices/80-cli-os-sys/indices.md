# Indices — Export coopératif : parler au système avec os et sys

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Lire une variable d'environnement même si elle vaut ""</summary>

`os.getenv(name, default)` renvoie `""` (et non `default`) si la variable existe mais est vide. Lis plutôt `os.getenv(cleaned_name, "").strip()`, puis renvoie `value if value else default`.

</details>

<details>
<summary>Indice 2 — Tester la version de Python sans analyser sys.version</summary>

Compare directement le tuple `sys.version_info >= (3, 11)` plutôt que de découper la chaîne `sys.version`.

</details>

<details>
<summary>Indice 3 — Erreur fréquente sur les flux de sortie</summary>

Par défaut, `print()` écrit sur `sys.stdout`. Passe `file=sys.stderr` à `print(...)` avant d'appeler `sys.exit(1)` pour ne pas polluer la sortie normale du script.

</details>
