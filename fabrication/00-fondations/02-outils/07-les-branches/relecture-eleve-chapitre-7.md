# Relecture élève (Awa) — Chapitre 7 : Les branches (`0.2`)

- **Fichier relu** : `00-fondations/02-outils/cours/07-les-branches.mdx`
- **Date** : 25 décembre 2026
- **Persona** : Awa, 19 ans, Bafoussam (Windows 10 + WSL, 8 Go RAM, forfait mobile 2 Go/semaine)

## Conditions de la relecture

- Commandes tapées dans un dossier personnel simulé (`/home/awa`), isolé, avec Git 2.54 sous macOS (Awa aura Git 2.53 sous Ubuntu).
- Réglages du chapitre 6 : nom Awa, adresse `@example.com`, `init.defaultBranch main`, éditeur `nano`.
- Faute de pouvoir taper dans `nano`, `GIT_EDITOR` pointait sur un petit script qui écrivait le message demandé, ou sur `true` pour « enregistrer sans rien changer ».
- `sed -i` adapté en `sed -i ''` pour macOS (non compté comme blocage).
- Les fichiers en conflit ont été corrigés par script ou avec `echo`, à la place de `nano`.
- Les huit schémas ont été regardés en image.

## Vérifications préalables

- Les blocs de création de dépôt et les exemples des huit leçons donnent le résultat annoncé (aux identifiants, noms et dates près), sauf les points ci-dessous.
- Les messages d'erreur principaux ont été reproduits à l'identique : `invalid reference`, `would be overwritten`, `not fully merged`, `unmerged files`, `needs merge`.
- Aucun téléchargement, compte ni dépense nécessaire.

## Constats classés par gravité

### Bloquant

Aucun. Le chapitre se suit jusqu'au bout.

### Gênant

1. `07-les-branches.mdx:1443` (puis `1500`, `1535`, `1570`, `1691`) — Les blocs de la leçon cherry-pick contiennent les hash de l'auteur (`bf30dec`, `e2182df 344fa59`, `d30a6a4`, `e0150cd`, `5ac1c52 477bee4`). J'ai copié le bloc de l'exemple 1 : `fatal: bad revision 'bf30dec'`. La phrase « remplace les hash par ceux que tu vois » n'arrive qu'à la ligne `1462`, après le bloc et sa sortie. De plus, `git log main..catalogue` et `git cherry-pick bf30dec` sont dans le même bloc. — Ce qui m'aurait aidée : la consigne avant le premier bloc, et une commande séparée après `git log`, avec un repère du type `<hash-du-correctif>` (ou un rappel avant chaque bloc concerné).
2. `07-les-branches.mdx:2231-2254` — Exemple 3 des messages de commit : « Aïcha ajoute la page contact », puis `nano` s'ouvre. Aucune commande ne crée `contact.md` ni ne fait `git add`, alors que la ligne `2113` annonce que le dépôt sert aux exemples 2 et 3. Si je tape `git commit` tout de suite après l'exemple 2, il n'y a rien à enregistrer. J'ai dû inventer les commandes. — Ce qui m'aurait aidée : un bloc `echo ... > contact.md`, `git add contact.md`, `git commit`.
3. `07-les-branches.mdx:2430` (schéma `workflows-branches-schema.svg`) — La branche `hotfix-1.0.1` touche `develop` à son **début** et `main` à son début et à sa fin. J'ai compris qu'elle part de `main` et de `develop`, puis revient dans `main` seulement. Le texte (ligne `2424`) dit l'inverse : elle part de `main` et revient dans les deux. — Ce qui m'aurait aidée : le trait vers `develop` à la fin de la branche, et des flèches.

### Mineur

4. `07-les-branches.mdx:1466-1477` — En reprenant deux fois le même commit, mon terminal affiche en plus : `You are currently cherry-picking commit ...` et `(all conflicts fixed: run "git cherry-pick --continue")`. La sortie du cours ne montre pas ces lignes, et elles conseillent `--continue` alors que le cours dit `--skip`. — Une phrase : « Git propose aussi `--continue` : ignore-le, tape `--skip` ».
5. `07-les-branches.mdx:896-905` — Le bloc de l'exemple 3 ne contient ni `git merge ajout-pot` ni l'ouverture de `nano`. Ces deux gestes sont seulement dans le paragraphe, à la troisième personne. En copiant le bloc après l'exemple 2, rien ne se fusionne. — Mettre `git merge ajout-pot` et `nano catalogue.md` dans les commandes, et écrire la ligne finale attendue avant le bloc.
6. `07-les-branches.mdx:2066-2083` — Les blocs `git log --oneline` et `git show b088116` ressemblent à des commandes à taper, mais aucun dépôt ne correspond (il est créé après, ligne `2113`, et avec d'autres commits). — Écrire « lis seulement, ne tape rien ».
7. `07-les-branches.mdx:1199` — « Pendant un rebase, tu es parti de ta branche. Pourtant, la partie `HEAD` montre `main` » : je l'ai relu trois fois. — Par exemple : « Tu as lancé le rebase depuis ta branche, mais en haut (`HEAD`) tu lis la version de `main`. Ta version est en bas. »
8. `07-les-branches.mdx:1195-1196` — « Git n'essaie alors pas de deviner. Il s'arrête alors sur le commit » : répétition de « alors » qui gêne la lecture.
9. `07-les-branches.mdx:1615` — « Les lignes qui commencent par `#`, comme `# Conflicts:`, sont ignorées : Git l'écrit lui-même dans ce message. » Je ne sais pas ce que désigne « l' ». — « Git ajoute lui-même `# Conflicts:` ; les lignes en `#` sont ignorées. »
10. `07-les-branches.mdx:1536` — `git log -1` est utilisé ici, mais `-1` n'est expliqué qu'à la ligne `2163`.
11. `07-les-branches.mdx:2201` et `2211` — `parser`, `bogue`, `@commitlint/config-conventional` et « la casse » ne sont pas expliqués. Le nom du paquet `@commitlint/...` ne m'apprend rien ; on peut le retirer.
12. `07-les-branches.mdx:2412-2426` — « serveur de vérification », « construction du projet », « production » et « CI/CD » restent abstraits. Le sigle CI/CD n'est pas développé et son explication arrive deux phrases après son premier emploi.
13. `07-les-branches.mdx:1629` — « Atlassian » est cité sans dire ce que c'est (une entreprise qui publie des tutoriels Git).
14. `07-les-branches.mdx:380` (schéma fusion) — Les flèches vont de l'ancien vers le récent, alors que le schéma de la leçon 1 (ligne `113`) les dessine vers le parent. Le texte le précise, mais j'ai hésité.
15. `07-les-branches.mdx:2641-2745` — La section « Erreurs fréquentes » répète presque mot pour mot des encadrés déjà lus dans les leçons (lignes `289`, `604`, `630`, `935`, `1305`). Elle ne m'apprend presque rien de neuf. — La raccourcir à un tableau « message, leçon à relire ».

## Mini-exercices

- **Réussis sans aide : 14/14** — `fusionner-1`, `fusionner-2`, `conflits-1`, `conflits-2`, `rebase-1`, `rebase-2`, `cherry-pick-1`, `cherry-pick-2`, `stash-1`, `stash-2`, `messages-commit-1`, `messages-commit-2`, `workflows-branches-1`, `workflows-branches-2`.
- **Non comptés : 2** — `branches-1` et `branches-2` : leurs solutions se sont affichées pendant ma première lecture, avant ma réponse. Les commandes de `branches-2` donnent bien le refus annoncé, puis la suppression avec `-D`.
- **Ratés : 0.**
- **Indices** : aucun (les exercices du chapitre ne sont pas encore écrits).

## Ce que l'apprenante sait faire maintenant

Créer et fusionner des branches, résoudre ou abandonner un conflit, rebaser ses commits locaux, reprendre un seul commit, mettre son travail de côté, écrire et corriger un message de commit, et choisir un workflow pour une petite équipe.
