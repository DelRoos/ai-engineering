# Relecture élève (Awa) — Chapitre 8 : Enquêter avec Git (`0.2`)

- **Fichier relu** : `00-fondations/02-outils/cours/08-enqueter-avec-git.mdx`
- **Date** : 26 décembre 2026
- **Persona** : Awa, 19 ans, Bafoussam (Windows 10 + WSL, 8 Go RAM, forfait mobile 2 Go/semaine)

## Conditions de la relecture

- Commandes tapées dans un dossier personnel simulé, isolé (`/private/tmp/claude-501/s/900893334087/scratchpad/awa-ch8/home`), avec Git 2.54 sous macOS (Awa aura Git 2.53 sous Ubuntu).
- Identité `Awa Ngono <awa@example.com>`, `init.defaultBranch main`, éditeur `nano`, réglés dans ce dossier seulement.
- `sed -i` adapté à macOS par un petit script (non compté comme blocage).
- Les scripts `verifier-*.sh` ont été écrits sans `nano`. Le message de fusion a été gardé avec `GIT_EDITOR=true`.
- Les solutions des mini-exercices ont été masquées dans une copie du chapitre, puis ouvertes après ma réponse.
- Les cinq schémas ont été regardés en image.

## Vérifications préalables

- Les blocs de création des cinq dépôts fonctionnent. Les exemples donnent le résultat annoncé (aux hash, noms et dates près), sauf le point 1.
- Messages d'erreur reproduits : `bad revision '4'`, `no such path`, `would be overwritten`, `bogus exit code 126`, `not fully merged`, `ambiguous argument`, `--follow requires exactly one pathspec`, `exists on disk, but not in`, `not a git repository`.
- Aucun téléchargement, compte ni dépense.

## Constats classés par gravité

### Bloquant

Aucun. Le chapitre se suit jusqu'au bout et rien n'a été cassé.

### Gênant

1. `08-enqueter-avec-git.mdx:177` (puis `221`, `856`, `1189`, `1537`) — Des blocs à taper contiennent les hash de Koffi et Aïcha.
   - **Ce que j'ai fait** : j'ai copié les blocs tels quels.
   - **Ce que j'attendais** : le commit montré dans le cours.
   - **Ce que j'ai obtenu** : `fatal: ambiguous argument '324ba5a': unknown revision or path not in the working tree.` (même chose pour `af8e0d8`), `fatal: invalid object name 'ecd5a8d'.` (ligne `1189`), `fatal: unable to resolve revision: d590f11` (ligne `1537`), `fatal: not a valid object name` pour le `git branch` de la ligne `856`, qui fait aussi échouer la commande suivante.
   - La consigne « prends ton hash » manque avant les blocs `177`, `221` et `1189`. Elle arrive après la sortie pour `856` (ligne `873`) et `1537` (ligne `1552`). La mention générale « les hash seront différents » est loin au-dessus. L'encadré de la ligne `1699` n'arrive qu'à la fin du chapitre.
   - Même piège à la ligne `1145` : avec le hash du cours, `git show ... > catalogue-avant.md` crée un fichier vide.
   - **Ce qui m'aurait aidée** : une phrase avant chaque bloc (« remplace `324ba5a` par le hash de ta ligne 3 »), comme aux lignes `495` et `792`, ou un repère `<ton-hash>`. Pour `856`, séparer `git reflog -3` des commandes qui utilisent le hash.

### Mineur

2. `:104` — « Pour savoir quand un problème est apparu et pourquoi, le livre Pro Git la juge souvent le meilleur moyen » : relue deux fois. — « Pro Git dit que c'est souvent le meilleur moyen de savoir quand et pourquoi un problème est apparu. »
3. `:142` et `:150` — La différence avec Git 2.56 et le mot *boundary* ne me servent à rien (j'ai Git 2.53). J'attendais seulement la règle du `^`. — Les retirer.
4. `:394-406` — « puis lance le script » : la commande `python3 commande.py` n'apparaît qu'à la ligne `432`. Le bloc de sortie mélange `git log` et le script, sans bloc de commandes. — Un bloc avec les deux commandes.
5. `:522` — Paragraphe très dense sur les codes `126` et `127` : relu trois fois. L'encadré `600-628` le réexplique ensuite, plus clairement. — Deux phrases et un renvoi à l'encadré.
6. `:897` — La sortie montre `checkout: moving from page-equipe to main`, alors que je n'ai jamais créé `page-equipe` (elle n'arrive qu'à l'exercice `reflog-2`, ligne `958`). J'ai cru avoir sauté une étape. Chez moi, la ligne 2 de mon reflog était différente. — Utiliser `page-galerie`, ou dire que la seconde ligne dépend de ce que tu as fait avant.
7. `:1072` — « sans l'option `-E`, des symboles du module 0.1 comme `|` ou `+` y comptent comme de simples caractères » : `-E` n'est expliqué nulle part dans le chapitre, et je ne sais pas quoi en faire. — Retirer la phrase, ou donner un exemple.
8. `:1102` — Le message `--follow requires exactly one pathspec` emploie `pathspec`, défini seulement à la ligne `1429`. — « (un seul chemin) ».
9. `:1437` — « Git sait en effet passer d'un commit à l'état du dossier racine du projet dans cette version » : je n'ai pas compris, et la phrase précédente suffisait. — La supprimer.
10. `:1447` — « Il est en français si ton Ubuntu est réglé en français » : « Il » désigne le message, mais j'ai d'abord pensé au dépôt. — « Ce message s'affiche en français si... ».
11. `:1671-1802` — La section « Erreurs fréquentes » répète surtout ce que les leçons ont déjà dit (hash `100`, `495`, `792` ; `--since` `1179` ; bisect resté ouvert `509` ; `git grep` `1556-1598`). Elle ne m'apprend presque rien. — Un tableau court « message, leçon à relire ».
12. `:1825` et `:1829` (Vocabulaire) — « code de sortie » parle de `sys.exit()`, alors que le chapitre utilise `exit` en shell. « motif » est défini avec `r"\d{4}"`, et la prononciation « pa-teurne » est celle de *pattern*, pas de « motif ». — Adapter les deux lignes.

## Mini-exercices

| Exercice | Résultat | Ce qui a coincé |
| --- | --- | --- |
| `blame-1` | réussi (4/4) | rien |
| `blame-2` | réussi | rien ; prédiction juste pour les lignes 3 et 4 |
| `bisect-1` | réussi (7 puis environ 10) | rien |
| `bisect-2` | réussi | rien ; Git désigne « Horaires du marché » |
| `reflog-1` | réussi (3/3) | rien |
| `reflog-2` | réussi | rien |
| `git-log-avance-1` | réussi | rien |
| `git-log-avance-2` | réussi | rien |
| `git-grep-1` | réussi | rien |
| `git-grep-2` | réussi | rien |

- **Réussis : 10/10. Ratés : 0. Indices : aucun** (les exercices du chapitre ne sont pas encore écrits).

## Ce que l'apprenante sait faire maintenant

Trouver qui a modifié une ligne et pourquoi, trouver le commit qui a cassé un calcul, retrouver un commit ou une branche effacés, filtrer l'historique et chercher un texte dans tout un dépôt, même dans une ancienne version.

## Ce qui m'a plu

- **blame** : l'enquête sur le zéro en trop montre tout de suite pourquoi un bon message de commit compte.
- **bisect** : voir Git trouver seul le commit fautif avec mon script est la partie la plus motivante.
- **reflog** : savoir qu'un `reset --hard` se rattrape m'enlève une vraie peur.
- **log et filtres** : la différence entre `-S` et `-G` est claire grâce à l'encadré sur le savon.
- **git grep** : la comparaison avec `grep -rn` rend l'intérêt évident.
