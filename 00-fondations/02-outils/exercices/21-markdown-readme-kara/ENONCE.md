---
id: "0.2-ex21"
titre: "README Markdown GFM pour la coopérative de Kara"
module: "0.2"
objectifs: [O3]
difficulte: 2
type: exercice
statut: relu
version: 1
mise_a_jour: 2026-12-27
---

# README Markdown GFM pour la coopérative de Kara

**Objectif évalué** : O3 (valider et générer un `README.md` GFM complet : titres, tableau de prix, liens, image avec texte alternatif, bloc de code clôturé, liste de tâches).

## Contexte

À Lomé, Koffi et Aïcha préparent la page d'accueil `README.md` du dépôt de la coopérative de karité de Kara. La présidente la lira sur GitHub. Pour éviter les erreurs classiques (titre sans espace après `#`, tableau sans ligne séparateur, image sans texte alternatif, chemin Windows `C:\...`, bloc de code sans langage), ils créent un validateur et un générateur de `README.md` GFM. Ils ajoutent une règle de style : une ligne vide avant chaque tableau, comme le conseille la documentation de GitHub.

## Ce que tu dois faire

Ouvre `starter/exercice.py` et complète les trois fonctions suivantes :

### 1. `validate_markdown_readme(markdown_text)`

Analyse un document Markdown (lève `ValueError` si `markdown_text` est vide) en ignorant l'intérieur des blocs de code clôturés (```` ``` ```` ou `~~~`) pour l'analyse de structure, et renvoie un dictionnaire avec :

- `"has_h1"` : présence d'au moins un titre `# ` (espace obligatoire après `#`) ;
- `"has_h2"` : présence d'au moins un titre `## ` ;
- `"has_table"` : présence d'un tableau GFM (ligne d'en-tête avec `|`, suivie d'une ligne séparateur avec `---`, **précédée d'une ligne vide** ou en tout début de fichier). La ligne vide est ici une règle de style : GitHub peut afficher le tableau sans elle, mais ta fonction doit alors renvoyer `False` ;
- `"images"` : liste de `{"alt": ..., "url": ...}` ; `"missing_alt_images"` : nombre d'images dont `alt.strip() == ""` ;
- `"links"` : liste de `{"text": ..., "url": ...}` (hors images) ;
- `"code_blocks"` : liste des langages indiqués après les backticks/tildes d'ouverture (`""` si absent) ; `"unlabeled_code_blocks"` : nombre de blocs sans langage ;
- `"tasks"` : `{"done": nb_coches, "todo": nb_a_faire}` pour `- [x]` / `- [X]` et `- [ ]` ;
- `"absolute_local_paths"` : liste des URL de liens ou d'images commençant par `X:\`, `/Users/`, `/home/` ou `file://` ;
- `"issues"` : codes parmi `"missing_h1"`, `"missing_h2"`, `"missing_table"`, `"missing_image"`, `"empty_alt_text"`, `"missing_link"`, `"missing_code_block"`, `"unlabeled_code_block"`, `"missing_task_list"`, `"absolute_local_path"` ;
- `"valid"` : `True` si `issues` est vide.

### 2. `build_price_table(products)`

Prend une liste non vide de dictionnaires `{"name": str, "unit": str, "price_fcfa": int}` (lève `ValueError` si vide, nom/conditionnement vide, ou prix négatif/booléen) et renvoie un tableau GFM avec :

- en-tête `| Produit | Conditionnement | Prix (FCFA) |` ;
- séparateur `| :--- | :--- | ---: |` (prix alignés à droite) ;
- chaque `|` dans `name` ou `unit` échappé en `\|`.

### 3. `build_kara_readme(project_title, logo_path, logo_alt, guide_path, products, run_command, tasks)`

Valide les paramètres (chaînes non vides, chemins `logo_path` et `guide_path` relatifs, `tasks` non vide) et génère un `README.md` complet qui passe `validate_markdown_readme(readme)["valid"] is True` :

- `# {project_title}`, image `![{logo_alt}]({logo_path})`, lien vers `guide_path` ;
- section `## Tarifs de la coopérative` avec `build_price_table(products)` ;
- section `## Lancement` avec un bloc clôturé `bash` contenant `run_command` ;
- section `## Avancement` avec les tâches `- [x]` ou `- [ ]`.

## Exemples

```python
>>> build_price_table([{"name": "Beurre brut", "unit": "5 kg", "price_fcfa": 12500}])
'| Produit | Conditionnement | Prix (FCFA) |\n| :--- | :--- | ---: |\n| Beurre brut | 5 kg | 12500 |'
```

## Vérifier ton travail

Depuis la racine du dépôt :

```bash
python outils/check.py 00-fondations/02-outils/exercices/21-markdown-readme-kara
```

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre le dossier `solution/` qu'après avoir réussi, pour comparer ta façon de faire.
