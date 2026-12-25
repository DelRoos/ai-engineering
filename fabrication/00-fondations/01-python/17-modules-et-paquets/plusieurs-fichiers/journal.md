# Journal de production — `0.1/plusieurs-fichiers`

## Plan

- **Décisions** :
  - Continuer le fil rouge du stand de beignets de Fatou et Ibrahima au marché de Sandaga (Dakar) issu du chapitre 16 (`concevoir-classes`), dont le fichier unique `sandaga_core.py` dépasse 300 lignes.
  - Couvrir en profondeur : définition d'un module `.py` et son espace de nommage privé, nommage PEP 8 des fichiers, les trois syntaxes d'import (`import`, `from ... import`, `as`), pourquoi éviter `from ... import *`, rangement des imports en 3 groupes selon PEP 8, exécution unique à l'import, et mécanisme + résolution des imports circulaires.
  - Laisser `sys.path`, `__init__.py` et `if __name__ == "__main__"` aux leçons suivantes du chapitre 17 (`paquets`, `chemin-import`, `main`).
- **Écarté** :
  - Ne pas montrer d'imports relatifs (`from . import ...`) qui supposent un paquet (`paquets`).
  - Ne pas montrer `importlib.reload()` comme usage courant ; mentionner seulement l'exécution unique à l'import.
- **Doutes** : aucun ; tous les faits sont sourcés sur la documentation officielle Python 3 et PEP 8.

## Rédaction

- **Décisions** :
  - Analogie des carnets de comptes séparés au stand de Sandaga, avec sa limite explicite (ordre de lecture séquentiel de haut en bas en Python).
  - Trois exemples progressifs : (1) découpage `pricing.py` + `main.py` avec `import` et `from ... import`, (2) `config.py` + `display.py` + `main.py` avec `as` et preuve de l'exécution unique, (3) reproduction d'un import circulaire `orders.py` / `billing.py` et correction via `models.py`.
  - Toutes les sorties des exemples multi-fichiers ont été relevées en vrai le 17 décembre 2026 dans un dossier temporaire avec Python 3.
  - Schéma SVG `assets/plusieurs-fichiers-schema.svg` en `viewBox="0 0 360 320"`, police >= 14 px, couleurs moyennes (`#3b82f6`, `#14b8a6`, `#64748b`) lisibles sur fond clair et sombre.
- **Écarté** :
  - Blocs Python dans `<MiniExercice>` non marqués `{/* ne pas exécuter */}` : vérifions avec `contenu.py --executer` s'il faut les marquer ou non (ils importent `taxes`, qui n'existe pas dans l'environnement isolé).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Lorsque ton programme grandit, le découper en plusieurs fichiers facilite… » | f1 |
| « Chaque fonction vit alors à un seul endroit, et plusieurs scripts peuvent l'utiliser… » | f1 |
| « En Python, un module (module) est simplement un fichier contenant des définitions… » | f2 |
| « Le nom du module correspond au nom du fichier sans l'extension .py. » | f2 |
| « Choisis des noms courts et entièrement en minuscules. » | f12 |
| « Tu peux ajouter un tiret bas (_) entre deux mots si cela rend le nom plus lisible… » | f12 |
| « Chaque module possède son propre espace de nommage (namespace) privé. » | f4 |
| « Cet espace sert d'environnement global pour toutes les fonctions écrites dans ce fichier. » | f4 |
| « Elle ajoute uniquement le nom pricing dans l'espace de nommage du fichier courant… » | f3 |
| « Elle copie le nom choisi directement dans ton fichier, sans introduire le nom pricing. » | f5, f6 |
| « La troisième forme ajoute le mot-clé as pour créer un alias (alias) local… » | f9 |
| « Elle importe tous les noms du module sauf ceux qui commencent par un tiret bas (_). » | f7 |
| « Ce raccourci remplit ton fichier avec une liste de noms invisible… » | f8 |
| « Il peut aussi écraser par erreur une variable déjà présente et empêche les outils d'analyse… » | f16 |
| « Place toujours tes imports tout en haut du fichier, juste après la docstring… » | f14 |
| « Écris un seul module par ligne avec import… » | f13 |
| « PEP 8 recommande aussi de classer tes imports en trois groupes, séparés par une ligne vide » | f15 |
| « Un module peut contenir des définitions de fonctions et de classes, mais aussi des instructions… » | f10 |
| « Python ne les exécute qu'une seule fois, lors du tout premier chargement… » | f10 |
| « Si main.py importe config, puis importe display qui importe aussi config… » | f11 |
| « Il réutilise le module déjà chargé en mémoire pour gagner du temps. » | f11 |
| « Mais orders.py n'a pas encore atteint la ligne class Order: : Python s'arrête donc avec une ImportError. » | f17 |
| « La meilleure solution consiste à restructurer le code pour casser la boucle. » | f18 |
| « Utiliser import orders au lieu de from orders import Order permet souvent au module de finir… » | f17 |
| « En dernier recours, tu peux déplacer l'import fautif à l'intérieur de la fonction… » | f19 |
