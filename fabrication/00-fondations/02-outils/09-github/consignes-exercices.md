# Consignes communes aux exercices 0.2-ex35 à ex39 (chapitre 9, « GitHub »)

Décidées par l'intégrateur le 26 décembre 2026. Elles reprennent celles du chapitre 8
(`../08-enqueter-avec-git/consignes-exercices.md`) : **lis-les d'abord**, elles s'appliquent toutes
(règles 1 à 11, « Leçons du chapitre 7 », contrôles, trace), avec les changements ci-dessous.
Chaque rédacteur suit aussi `outils/production/consignes/exercice.md` comme liste de contrôle.

## Ce qui change par rapport au chapitre 8

- **Objectif** : `objectifs: [O6]` dans le front matter de `ENONCE.md`.
- **Pas de réseau, pas de GitHub.** Les tests ne touchent jamais `github.com`. Le « dépôt GitHub »
  est un **dépôt nu local** (`git init --bare`) créé dans `tmp_path` ; son URL est son chemin.
  Un fork est un deuxième dépôt nu, cloné du premier (`git clone --bare`). Les URL GitHub
  (`git@github.com:…`) ne servent que dans l'énoncé et dans les fonctions qui traitent du texte.
- **`git push` est permis**, seulement vers un dépôt nu de `tmp_path`. Toujours interdits :
  `git push --force`, `rm -rf`, `git clean`, toute connexion `ssh`, `gh`.
- **Isolation** : en plus des variables du chapitre 8, `GIT_TERMINAL_PROMPT=0` et
  `GIT_SSH_COMMAND=false`, pour qu'aucune commande n'attende un mot de passe ni n'ouvre de connexion.
- **Trace** : `fabrication/00-fondations/02-outils/09-github/journal-exNN.md`.
- **Leçons à lire** : `fabrication/00-fondations/02-outils/09-github/<notion>/lecon.mdx` et le
  chapitre assemblé `00-fondations/02-outils/cours/09-github.mdx`.

## Répartition des exercices

| Exercice | Dossier | Notions entraînées | Idée |
| --- | --- | --- | --- |
| 0.2-ex35 | `35-publier-son-depot` | `github`, `cle-ssh` | Une fonction qui transforme l'URL HTTPS d'un dépôt GitHub en URL SSH (`https://github.com/<compte>/<depot>(.git)` → `git@github.com:<compte>/<depot>.git`, `ValueError` sinon) ; une fonction qui publie un dépôt local : ajoute le remote `origin` s'il manque (erreur s'il existe avec une autre URL), pousse `main` avec la branche amont, et renvoie l'URL utilisée. |
| 0.2-ex36 | `36-branches-distantes` | `branches-distantes` | Une fonction qui dit, après un `fetch`, combien de commits la branche courante a d'avance et de retard sur sa branche amont (erreur si elle n'en a pas) ; une fonction qui récupère la branche d'un collègue depuis `origin` et la crée en local avec son suivi, sans toucher aux autres branches. |
| 0.2-ex37 | `37-contribuer-par-fork` | `fork-pr` | Une fonction qui prépare une contribution dans le clone d'un fork : part de `main` à jour, crée une branche (erreur si elle existe ou si on est resté sur `main`), écrit un fichier, fait un commit avec le message donné, pousse la branche vers `origin` avec son suivi, et renvoie ce qu'il faudra choisir dans le formulaire de PR (base, branche comparée). |
| 0.2-ex38 | `38-garder-son-fork-a-jour` | `upstream` | Une fonction qui ajoute le remote `upstream` (ou vérifie son URL), récupère ses commits, avance `main` du fork **sans commit de fusion** (`--ff-only`), puis pousse `main` vers `origin` ; `ValueError` si `main` a des commits à elle (on ne travaille pas sur `main`), en laissant le dépôt intact. |
| 0.2-ex39 | `39-issues-et-pull-requests` | `issues`, `revue-pr` | Pur Python, sans Git : une fonction qui lit la description d'une PR et renvoie les numéros d'issues qu'elle fermera à la fusion, d'après les mots-clés **que la doc de GitHub liste** (cite la page dans le journal ; la leçon `issues` les donne) ; une fonction qui vérifie qu'un rapport de bug en Markdown contient les rubriques demandées par l'énoncé et renvoie celles qui manquent. |

Les noms exacts des fonctions, leurs arguments et leurs retours sont à toi, tant que l'énoncé les
décrit précisément. L'exercice n'exige rien que les leçons du chapitre n'enseignent ; ce qui manque
(une option de Git, un format de sortie) est expliqué dans l'énoncé, avec un tableau des commandes.

## Mutants à penser pour ce chapitre

- `push` sans `-u` (la branche amont manque : teste `git rev-parse --abbrev-ref <branche>@{upstream}`).
- Remote nommé autrement qu'`origin` ou `upstream`, ou URL non vérifiée.
- `merge` au lieu de `merge --ff-only` (un commit de fusion apparaît : compte les parents).
- `pull` au lieu de `fetch` quand l'énoncé interdit de toucher la branche courante.
- Avance et retard inversés ; `fetch` oublié (le retard reste à 0).
- Mot-clé de fermeture reconnu au milieu d'un mot, ou en ignorant la casse alors que la doc dit le contraire (suis la doc), numéro répété renvoyé deux fois.
- **ex39, d'après la relecture expert de `issues`.** La doc ne dit rien d'un mot-clé placé au
  milieu de la description. Ne teste ce cas que si une source le décrit. Cas sourcés, que tu peux
  tester :
  - les 9 mots-clés ;
  - le deux-points (`Closes: #10`) ;
  - les majuscules ;
  - la syntaxe complète pour chaque issue : `Closes: #14, #15` ne ferme que 14.
  Une PR vers une autre branche que la branche par défaut ne ferme rien.
