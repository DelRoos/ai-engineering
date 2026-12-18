# Indices — Environnement virtuel et requirements.txt

Lis un seul indice à la fois, puis réessaie.

<details>
<summary>Indice 1 — Chemin de Python dans un venv</summary>

Sous Windows (`platform` commence par `"win"`), `venv` range l'exécutable dans `Scripts/python.exe`. Sous Linux et macOS, il se trouve dans `bin/python`.

</details>

<details>
<summary>Indice 2 — Nettoyer chaque ligne de requirements.txt</summary>

Pour chaque ligne de `text.splitlines()`, coupe d'abord tout ce qui suit `#` avec `raw_line.split("#", 1)[0].strip()`, puis ignore la ligne si elle est vide.

</details>

<details>
<summary>Indice 3 — Erreur fréquente sur l'épinglage</summary>

Un paquet écrit `pytest>=8.0.0` ou `ruff` (sans numéro de version) n'est pas épinglé : seule une contrainte qui commence par `==` fige une version exacte.

</details>
