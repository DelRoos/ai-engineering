# Relecture élève (Awa) : chapitre 10 « Automatiser avec GitHub »

Date : 26 décembre 2026. Fichier relu : `00-fondations/02-outils/cours/10-automatiser-avec-github.mdx`.

Conditions : essais locaux sur macOS (pas WSL), Python 3.15, `HOME` isolé, dépôt nu local à la place de GitHub. Aucune action sur GitHub. Les exercices 40 à 43 ne sont pas dans cette relecture (cours seul).

## Bilan

0 bloquant, 4 gênants, 9 mineurs. Je peux aller au bout du chapitre.

## Gênants

1. **Leçon 5, ligne 1327** (`echo "requests==2.32.3" >> requirements.txt`). J'ai créé `requirements.txt` dans VS Code à la leçon 4. Si je n'ai pas appuyé sur Entrée après la dernière ligne (VS Code n'ajoute pas ce saut de ligne par défaut, et le cours ne l'a pas réglé), j'obtiens `ruff==0.17.6requests==2.32.3`. Essayé : `pip` répond `ERROR: Invalid requirement`. Cette erreur n'est pas prévue. Aide : faire ajouter la ligne dans l'éditeur, ou faire vérifier avec `cat requirements.txt` et dire quoi corriger.
2. **Leçon 3, lignes 695 à 702** (« Tu peux rejouer la scène dans `kara-github-actions` »). Le bloc n'a pas de `cd ~/kara-github-actions`. Je sors de la leçon 2, donc mon terminal est sans doute dans `kara-github-pages`. Le commit part alors dans le mauvais dépôt, le push passe, et `catalogue.md` arrive sur mon site. Je crois que la protection ne marche pas. Aide : ajouter `cd ~/kara-github-actions` (et `git switch main`) en tête du bloc.
3. **Leçon 4, lignes 1232 à 1246** (mini-exercice `workflow-tests-1`). La première erreur à trouver (`3.10` sans guillemets lu comme le nombre `3.1`) n'est enseignée nulle part avant. « Le minimum de YAML » ne parle ni de nombre ni de texte. L'exemple met `"3.14"` entre guillemets sans dire pourquoi, et la seule allusion est « ses guillemets » dans un tableau (ligne 1166). La clé `with:` n'est pas expliquée non plus (ligne 1043). Aide : une phrase sur les guillemets et `with:` après le workflow.
4. **Leçon 3, ligne 894** (`run: |`, mini-exercice `proteger-depot-2`). Le signe `|` n'est expliqué ni avant ni après. Je ne sais pas si c'est une faute à corriger (on me demande de trouver des défauts). Aide : « `|` : les lignes en retrait qui suivent forment un texte de plusieurs commandes ».

## Mineurs

1. **Leçon 1, lignes 85 à 92** (mots nouveaux). Neuf mots : event, workflow, runner, job, step, action, puis CI, YAML, badge. C'est beaucoup, mais le schéma, l'image de la contrôleuse et le YAML de l'exemple me les ont fait retenir. Je ne les réduirais pas. Seul accroc : ligne 89, « Chaque job reçoit la sienne » emploie *job* avant sa définition (ligne 90). *CI* manque aussi dans le tableau `<Vocabulaire>`.
2. **Leçons 1, 3 et 4, YAML** (lignes 100 à 109, 796, 1028). Les quatre règles suffisent pour l'exemple 1. Ensuite viennent sans règle : la liste entre crochets `[main]`, les clés vides `push:` et `pull_request:`, `${{ }}`. Les explications locales m'ont suffi pour recopier, pas pour écrire seule.
3. **Leçon 1, lignes 334 à 370** (`github-actions-2`). Rien ne dit s'il faut garder le troisième step et le committer. Il reste un fichier modifié dans le dépôt, qui me suit jusqu'à la leçon 3. Si j'ai essayé `25 000` pour la question 3, rien ne dit de remettre le prix.
4. **Leçon 3, ligne 733** (« Require branches to be up to date »). La case n'est pas dans le tableau de l'exemple 1. Je ne sais pas si je dois la cocher avant « Create » ou si elle l'est déjà. « Garde-la » ne suffit pas.
5. **Leçon 3, ligne 858, et leçon 4, ligne 1059** (`pull_request:` dans `verifier-site.yml`). La leçon 3 dit « La leçon suivante te fera ajouter ». La leçon 4 dit « Koffi remplace ». Dois-je le faire dans mon dépôt ? Et `main` y est protégée, donc il faudrait passer par une PR.
6. **Leçon 3, lignes 758 à 806** (`kara-proteger-depot`). Je ne sais pas si je dois créer `avertir.yml` dans ce dossier, qui n'est pas un dépôt Git. Même flou pour `liens.py` à la leçon 2 (dossier non précisé).
7. **Leçon 4, ligne 1095** : « comme dans la leçon sur `git push` » ne dit pas quelle leçon (chapitre 9).
8. **Leçon 5, ligne 1516** (`dependabot-2`). Sur `essai-fatou`, le fichier `.github/dependabot.yml` de l'exemple 2 existe déjà. L'énoncé ne dit pas de le remplacer.
9. **Lignes 34 à 38 et 75 à 77** : l'histoire de Koffi est racontée deux fois presque avec les mêmes phrases.

## Les points demandés

- **Passage d'un dépôt d'essai à l'autre.** Le tableau des lignes 62 à 69 est très clair. La leçon 4 et la leçon 5 donnent le `cd`. Le seul piège vu est le `cd` absent de la leçon 3 (gênant 2).
- **Me bloquer en protégeant `main`.** Le risque est bien traité : « Require approvals », la case « Do not allow bypassing », « Edit » puis « Save changes », le contrôle introuvable, le contrôle renommé. Je saurais en sortir. La suite « branche, PR, *merge commit*, `git pull` » donne bien un fast-forward en local.
- **Sans compte.** Leçon 1 : tout sauf push, « Actions » et badge. Leçon 2 : pages, liens, commit. Leçon 3 : exemple 2 et les deux mini-exercices. Leçons 4 et 5 : jusqu'au commit. Les 10 mini-exercices se font sans compte. Je ne verrais jamais un workflow tourner : le cours le dit honnêtement.
- **Gestes sur GitHub.** Avec le texte, je pense savoir : créer le dépôt et pousser (chapitre 9), lire « Actions », copier le badge, activer Pages, créer la règle, créer un secret, activer les alertes Dependabot et traiter une PR. Non essayé.

## Commandes essayées

Conformes à ce qui est annoncé : `cat index.md` (codes 0 et 1), `git revert --no-edit HEAD`, `git push` sans nouveau commit (`Everything up-to-date`), `liens.py`, `grep` des liens en `/`, `avertir.sh`, `pytest` et `ruff` (vert, puis `3400 == 7700` et `F841`), `ModuleNotFoundError` avec `pytest` seul, `check.py templates/exercice` (6 échecs, code 1) et chemin inconnu (code 2), `pip list --outdated`, `git diff`. `check.py` a été lancé sur une copie de `outils/` et `templates/`.

## Mini-exercices

| Mini-exercice | Fait avant la solution | Résultat |
| --- | --- | --- |
| `github-actions-1` | oui | réussi |
| `github-actions-2` | oui | réussi |
| `github-pages-1` | oui | réussi |
| `github-pages-2` | oui (liens essayés, publication non) | réussi |
| `proteger-depot-1` | non : solution affichée par erreur dans la même lecture | non noté ; faisable avec le texte |
| `proteger-depot-2` | oui | réussi (sauf le sens de `\|`) |
| `workflow-tests-1` | non : même erreur de ma part | non noté ; la question des guillemets n'est pas faisable (gênant 3) |
| `workflow-tests-2` | non : même erreur de ma part | non noté ; faisable avec le texte |
| `dependabot-1` | non : même erreur de ma part | non noté ; faisable avec le texte |
| `dependabot-2` | oui | réussi |

Six réussis sur six faits à l'aveugle. Aucun indice utilisé (le cours n'en a pas).

## Ce que je sais faire maintenant

Je sais écrire un workflow simple qui lance mes tests, lire un échec par son code de sortie, protéger `main` sans m'enfermer, garder une clé hors des fichiers et lire une PR de Dependabot avant de fusionner.
