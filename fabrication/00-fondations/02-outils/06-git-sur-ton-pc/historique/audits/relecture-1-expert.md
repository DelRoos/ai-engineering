# Relecture expert — `0.2/historique`

Aucun défaut **bloquant** ni **majeur** n'a été trouvé.

Contrôles automatiques exécutés :
- `python outils/contenu.py --lecon 0.2 historique ..\ai-engineer-fabrication\00-fondations\02-outils\06-git-sur-ton-pc\historique\lecon.mdx --executer` : **RÉUSSI** (0 bloquant, 0 alerte).
- `python outils/production/sources.py ..\ai-engineer-fabrication\00-fondations\02-outils\06-git-sur-ton-pc\historique` : **RÉUSSI** (0 bloquant, 6 alertes `fait-sans-renvoi` correspondant aux 6 sorties relevées et datées du 23 décembre 2026 dans les `<Exemple>`).
- Exécution réelle des commandes `git status`, `git status -s`, `git diff`, `git diff --staged` dans un dépôt temporaire : sorties identiques à celles de la leçon.
- Longueur : 1 797 mots hors blocs de code (cible : 1 200 à 2 000 mots).

## Constats

- [mineur] `sources.yaml:117-120` et `lecon.mdx:13,45` — Citation incomplète pour `f13` (`git-doc-show`) — L'affirmation `f13` indique « par défaut, il affiche HEAD », et `lecon.mdx:45` écrit « Sans argument, `git show` affiche `HEAD`[^git-doc-show] », mais la `citation` extraite dans `sources.yaml:120` (« Shows one or more objects (blobs, trees, tags and commits). ») ne mentionne pas `HEAD` — Compléter la citation de `f13` dans `sources.yaml` avec l'extrait de la documentation `git-show` qui précise la valeur par défaut `HEAD` (ou sourcer aussi `git-doc-status` / `f1` pour la définition de `HEAD` à la ligne 13, déjà présent).
- [mineur] `lecon.mdx:254` — Information hors question dans la solution du mini-exercice 1 — La question 2 porte uniquement sur `MM catalogue.md`, mais la réponse 2 ajoute l'explication de `?? tarifs-2027.csv` alors qu'aucune des trois questions ne le demande — Retirer cette phrase de la réponse 2 ou ajouter une question sur `tarifs-2027.csv` dans l'énoncé du mini-exercice.

## Notes sur les termes nouveaux proposés pour `docs/glossaire.md`

- `HEAD` (catégorie A), `working tree` (catégorie A), `hash` (catégorie A) : catégories et définitions cohérentes avec le cours et `docs/glossaire.md`. Penser à préciser le genre et la prononciation lors de l'ajout dans `docs/glossaire.md` (par exemple `hash (le)` / « hache », `working tree (le)` / « weur-king tri », `HEAD` / « hèd »).

## Faits non vérifiés

Aucun.
