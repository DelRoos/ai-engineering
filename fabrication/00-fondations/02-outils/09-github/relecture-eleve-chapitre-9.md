# Relecture élève (Awa) — Chapitre 9 : GitHub (`0.2`)

- **Fichier relu** : `00-fondations/02-outils/cours/09-github.mdx`
- **Date** : 26 décembre 2026
- **Persona** : Awa, 19 ans, Bafoussam (Windows 10 + WSL, 8 Go RAM, forfait mobile 2 Go/semaine)

## Conditions de la relecture

- Commandes tapées dans un dossier personnel simulé (`<dossier-temporaire>/awa-ch9/home`), avec Git 2.54, OpenSSH 9.9 et Python 3.15 sous macOS.
- Identité `Awa Ngono <awa@example.com>`, réglée dans ce dossier seulement. `GIT_SSH_COMMAND=false`. Aucune connexion à GitHub, aucun compte.
- Les gestes `push`, `pull`, `fetch`, fork et squash ont été rejoués avec des dépôts nus locaux à la place de GitHub.
- Clé SSH d'essai créée dans mon dossier avec `-f` et `-N` (les questions interactives de `ssh-keygen` n'ont donc pas été vues). Agent d'essai arrêté ensuite. `ssh -T` non lancé.
- `sed -i` à la place de l'éditeur ; `GIT_EDITOR` neutre à la place de nano.
- Les gestes sur le site ont été seulement lus.
- Les huit schémas ont été regardés en image.
- **Limite** : j'ai lu le chapitre d'un bloc, solutions comprises, avant de faire les mini-exercices. Leur réussite ne prouve donc pas qu'ils sont faisables. J'ai vérifié à la place, question par question, que la leçon enseigne la réponse.

## Vérifications préalables

- Les blocs des dépôts d'essai (`kara-compte-github`, `kara-github`, `kara-branches-distantes`, `kara-issues`) fonctionnent. Le terrain avec le dépôt nu marche du début à la fin.
- Messages reproduits : `fetch first`, `divergent branches`, `src refspec main`, `remote origin already exists`, `invalid reference`, `has no upstream branch`, `Not possible to fast-forward` (code 128), `remote upstream already exists` (code 3), erreur de `int("2,5")`.
- Coût : aucun argent demandé. Un téléphone (ou KeePassXC) est nécessaire. Seul téléchargement chiffré : KeePassXC, 66,2 Mo.

## Constats classés par gravité

### Bloquant

Aucun. Rien n'a été cassé. Les points 3 et 4 touchent quand même l'accès au compte et l'identité des commits.

### Gênant

1. `:173-179` et `:662-671` — Des blocs à taper contiennent les comptes inventés.
   - **Ce que j'ai fait** : la leçon 1 me dit « Fais-le une fois ton compte créé », et la leçon 3 me fait préparer `kara-github`. J'allais taper les blocs des exemples.
   - **Ce que j'attendais** : des blocs avec `ton-pseudo`, ou la consigne « lis sans taper ».
   - **Ce que j'aurais obtenu** : `user.email` global réglé sur l'adresse de Koffi (tous mes commits suivants la portent) ; puis `origin` pointant vers `koffi-kara-exemple`, et `error: remote origin already exists.` au mini-exercice `github-2`.
   - « Pour le faire chez toi » (`:695`) arrive après le bloc. La leçon 5 a la bonne note (`:1342`), pas les leçons 1 et 3.
   - **Ce qui m'aurait aidée** : la même note avant ces exemples, ou `ton-pseudo` dans les blocs.

2. `:120` — Aucune application TOTP n'est nommée.
   - **Ce que j'ai fait** : cherché quoi installer sur mon téléphone.
   - **Ce que j'attendais** : un ou deux noms sûrs, avec leur taille.
   - **Ce que j'ai obtenu** : « cherche TOTP app avec free ou open source ». Dans une boutique, je risque une application pleine de publicités ou payante, et je paie des données pour comparer.
   - **Ce qui m'aurait aidée** : un exemple libre, taille et date de relevé.

3. `:135` — Le conseil sur la seconde méthode arrive trop tard.
   - **Ce que j'ai fait** : suivi les huit points. Au point 8, la 2FA est active.
   - **Ce que j'attendais** : savoir avant de scanner qu'il faut un second appareil ou une sauvegarde.
   - **Ce que j'ai obtenu** : « À l'étape 5, scanne le QR code avec deux appareils, ou prends une application qui sauvegarde ses codes ». Le QR code n'est plus à l'écran et l'application est déjà choisie. « Étape 5 » désigne le point 5 de la liste, mais le titre « Étape 5 » parle de l'adresse noreply.
   - **Ce qui m'aurait aidée** : mettre ce paragraphe avant la liste, et écrire « au point 5 ».

4. `:122` (et `:25`) — La voie KeePassXC s'arrête à l'installeur.
   - **Ce que j'ai fait** : imaginé que je n'ai pas de smartphone.
   - **Ce que j'attendais** : comment obtenir le code à 6 chiffres.
   - **Ce que j'ai obtenu** : la taille de l'installeur et un « MSVC Redistributable » non expliqué, de taille inconnue. Rien sur la création d'une base, d'une entrée ou d'un code TOTP.
   - **Ce qui m'aurait aidée** : les étapes dans un encadré, ou un lien vers une page précise avec le chemin des menus.

5. `:30`, `:143`, `:377` — « Tu as un gestionnaire de mots de passe (module 0.0) ».
   - Le module 0.0 conseille d'en utiliser un (chapitre 5, règle 4), mais je n'ai trouvé ni nom ni installation. Je ne sais pas où ranger la passphrase et les codes.
   - **Ce qui m'aurait aidée** : dire ici quoi utiliser gratuitement (le navigateur, KeePassXC), ou le papier en attendant.

6. `:137-143` puis `:270-276` — Refaire des codes de récupération n'est jamais enseigné.
   - **Ce que j'ai fait** : mini-exercice `compte-github-1`, question 2 (codes publiés dans un README).
   - **Ce que j'attendais** : la réponse dans la leçon.
   - **Ce que j'ai obtenu** : « Generate new recovery codes » n'apparaît que dans la solution. Sans elle, j'aurais seulement effacé le README. L'erreur fréquente (`:2632`) renvoie d'ailleurs à un mini-exercice.
   - **Ce qui m'aurait aidée** : une phrase à l'étape 3 : « S'ils ont fuité, génères-en de nouveaux » avec le chemin.

7. `:705` — Quel « Settings » pour inviter Aïcha ?
   - **Ce que j'ai fait** : depuis les leçons 1 et 2, « Settings » veut dire ma photo de profil puis « Settings ».
   - **Ce que j'attendais** : y trouver « Collaborators ».
   - **Ce que j'aurais obtenu** : rien, car il s'agit des réglages du dépôt, et le texte ne le dit pas.
   - **Ce qui m'aurait aidée** : « sur la page du dépôt, onglet « Settings », puis, à gauche, « Collaborators » ».

8. `:1791` — Il manque le premier bouton de la fusion.
   - **Ce que j'attendais** : savoir où cliquer pour voir les trois méthodes.
   - **Ce que j'ai obtenu** : « Il a « Create a merge commit », « Squash and merge » ou « Rebase and merge » », sans dire qu'ils sont dans le menu déroulant à côté du bouton « Merge pull request ». Je ne saurais pas quoi ouvrir. (Libellé à vérifier dans la doc.)
   - **Ce qui m'aurait aidée** : les clics en liste numérotée, comme pour le fork.

9. `:1853` — `git branch -D` échoue sur la branche courante.
   - **Ce que j'ai fait** : après l'exemple 2, je suis sur `page-points-de-vente`. J'ai suivi : `git status`, puis `git branch -D page-points-de-vente`.
   - **Ce que j'attendais** : la branche effacée.
   - **Ce que j'ai obtenu** : `error: cannot delete branch 'page-points-de-vente' used by worktree at '...'`. Le mot *worktree* m'est inconnu.
   - **Ce qui m'aurait aidée** : écrire `git switch main` avant.

10. `:1847-1851` — `git branch -d` ne refuse pas toujours après le squash.
    - **Ce que j'ai fait** : supprimé la branche du fork comme avec le bouton « Delete branch » (sans fetch), puis `git switch main` et `git branch -d page-points-de-vente`.
    - **Ce que j'attendais** : `error: ... is not fully merged`.
    - **Ce que j'ai obtenu** : `warning: deleting branch ... that has been merged to 'refs/remotes/origin/page-points-de-vente', but not yet merged to HEAD` puis `Deleted branch`. La photo `origin/...` existe encore. Le refus n'arrive que si elle a disparu (`git push origin --delete` ou `git fetch --prune`).
    - **Ce qui m'aurait aidée** : faire `git fetch --prune` avant, ou montrer les deux cas.

### Mineur

11. `:1941` — « Il y a deux semaines, Aïcha a fait un fork » : ni les horaires ni le savon n'y sont, et les points de vente fusionnés à la leçon 6 ont disparu. J'ai relu pour comprendre que c'est une autre histoire. Même flottement à `:1824-1825` (commit « Ajout du catalogue » jamais vu) et `:1898` (`page-recettes`, fusionnée et supprimée à la leçon 4, redevient une PR). La note générale (`:63`) parle des dépôts, pas de l'histoire. — Une phrase : « Nouvelle situation ».
12. `:269` / `:275` — La réponse sur Fanta dépend de la liste SMS pour le Burkina Faso. La leçon ne cite que le Togo et le Cameroun. — Ajouter le Burkina à `:122`, ou changer de pays.
13. `:154` — GitHub « bloque l'envoi » : le message n'est pas montré, et la correction n'est pas reliée à `--amend --reset-author`. Je ne saurais pas le reconnaître au push.
14. `:387` et `:415` — « L'option `-f` y donnait le fichier » : je n'ai pas tapé `-f`. « les chemins montrés sont ceux d'Awa » dans l'exemple de Koffi : confus.
15. `:693` — « Une ligne coupée ici donne le poids de ce push » : relue deux fois. — « Ce push pèse 334 octets. »
16. `:1381` — « La doc écrit DEFAULT à la place de son nom... Aïcha la laisse cochée, ou la coche » : je ne sais pas quoi faire de la phrase. — « Coche « Copy the main branch only ». »
17. `:1488` — « révéler des secrets et donner accès à d'autres branches » : inquiétant et abstrait. — Dire d'abord : sans fichiers GitHub Actions, tu peux la laisser.
18. `:1682`, `:1688`, `:2372`, `:2403` — Il manque le lieu : à quoi ressemble l'icône de suggestion, où se trouve « Submit review », comment on s'assigne une issue.
19. `:2165-2167` — Paragraphes très denses dans l'erreur « Not possible to fast-forward » : relus trois fois, avec la peur de `--hard`. — Deux listes numérotées, une par cas.
20. `:2586` (et les autres « À relire ») — « leçon 9.3 » : les leçons sont appelées « leçon 1 » à « leçon 8 » dans le chapitre. — Ajouter les titres.

## Mini-exercices

Solutions vues à la première lecture : « réussi » veut dire que les commandes rejouées marchent et que la leçon suffit.

| Exercice | Résultat | Ce qui a coincé |
| --- | --- | --- |
| `compte-github-1` | partiel (2/3 sûrs) | question 2 impossible sans la solution (point 6) ; question 1 dépend d'un fait absent (point 12) |
| `compte-github-2` | réussi | rien |
| `cle-ssh-1` | réussi | rien |
| `cle-ssh-2` | réussi | commandes non lancées jusqu'à `ssh -T` |
| `github-1` | réussi | rien |
| `github-2` | non faisable pendant cette relecture (compte réel) | rejoué avec un dépôt nu : marche ; piège si l'exemple 1 a été tapé (point 1) |
| `branches-distantes-1` | réussi | rien |
| `branches-distantes-2` | réussi | rien |
| `fork-pr-1` | réussi | rien |
| `fork-pr-2` | réussi (sur le papier) | rien |
| `revue-pr-1` | réussi | rien |
| `revue-pr-2` | réussi (sur le papier) | histoire de `page-recettes` (point 11) |
| `upstream-1` | réussi | rien |
| `upstream-2` | réussi | rien |
| `issues-1` | réussi (6/6) | rien |
| `issues-2` | réussi | rien |

- **Indices : aucun** (les exercices du chapitre ne sont pas encore écrits).

## Ce que l'apprenante sait faire maintenant

Publier un dépôt, échanger des commits, lire `origin/main`, proposer et relire une pull request, garder un fork à jour et écrire une issue ; les gestes sur le site restent à essayer avec un vrai compte.

## Ce qui m'a plu

- **compte** : l'image du mobile money fait comprendre la double authentification tout de suite.
- **clé SSH** : le cachet de la coopérative montre pourquoi la clé privée reste chez moi.
- **push et pull** : le push refusé est expliqué sans panique, et rien n'est perdu.
- **branches distantes** : le terrain avec le dépôt nu me laisse tout essayer sans données ni compte.
- **fork et PR** : le tableau des trois copies lève la confusion.
- **relecture** : les trois historiques côte à côte rendent le squash évident.
- **upstream** : les trois gestes sont faciles à retenir.
- **issues** : le total `250025002500` rattache le rapport de bug à ce que je connais de Python.
