# Relecture élève (étape 7) — Chapitre 5 : Sauvegarder et vérifier

- **Fichier relu** : `00-fondations/00-preparer-son-pc/cours/05-sauvegarder-et-verifier.mdx`
- **Persona** : Awa, 19 ans, à Bafoussam, bac scientifique, aucune expérience en code avant cette formation, PC portable Core i3 / 8 Go de RAM sans carte graphique, Windows 10 avec WSL (Ubuntu 26.04.1, compte `awa`, Python 3.14.4, Git 2.53.0), forfait mobile de 2 Go par semaine, apprentissage en autonomie.
- **Prérequis connus** : chapitres 1 à 4 du module 0.0 uniquement.

---

## Bloquants

- [bloquant] `05-sauvegarder-et-verifier.mdx:19` (ainsi que `:37`, `:869-877`, `:911`, `:923-924`) — Incohérence majeure entre le cadre du chapitre et la leçon 1 (`sauvegarder`). L'objectif **O4** (`:19`) me promet que je sais désormais « sauvegarder ton travail en dehors de ton PC avec Git (`commit`, `push`) ou une archive sur clé USB ». Le `<Pourquoi>` (`:37`) annonce « dépôt Git privé ou archive hors ligne », `## Erreurs fréquentes` (`:869-877`) consacre un encadré entier à `git push échoue avec Permission denied ou rejected` en renvoyant explicitement à `(leçon 1)` et en parlant de « jeton d'accès personnel », « dépôt privé » et « archive `.tar.gz` », `<Resume>` (`:911`) reprend « dépôt Git privé ou archive sur clé USB », et `<Vocabulaire>` (`:924`) définit `push (le)` (`git push`). Or la leçon 1 (`:45-172`) n'enseigne **aucune** de ces commandes ni notions : elle dit explicitement (`:89`, `:169`, en accord avec le chapitre 3 `:649`) que GitHub et l'envoi du code viendront plus tard au **module 0.2**, et n'explique que la copie de dossiers vers une clé USB via `explorer.exe .` / `\\wsl$` (ou OneDrive / Time Machine). En lisant les objectifs, le récapitulatif et la première erreur fréquente, je crois avoir sauté une partie du cours et je suis perdue sur ce que je suis censée savoir faire. — Aligner `<Objectifs>`, `<Pourquoi>`, `## Erreurs fréquentes`, `<Resume>` et `<Vocabulaire>` sur le contenu réel de la leçon 1 (copie des dossiers de code sans `.venv` sur clé USB/disque externe via `explorer.exe .` ou `\\wsl$`, en laissant `git commit`, `git push`, les jetons d'accès et les dépôts privés au module 0.2).

- [bloquant] `05-sauvegarder-et-verifier.mdx:202` (ainsi que `:27`, `:207`, `:264`, `:292`, `:378`) — En testant `code --version` dans Ubuntu (WSL) sur le PC, la commande ne se borne pas à afficher un numéro de version hors ligne. Comme VS Code sous Windows s'est mis à jour (ce que le chapitre 3 `:823` dit d'accepter chaque semaine), lancer `code --version` depuis Ubuntu supprime aussitôt l'ancien serveur VS Code dans WSL et déclenche le téléchargement du nouveau (`Updating VS Code Server to version ... / Downloading: 0%... 1%...`, ~217–245 Mo selon le chapitre 3 `:856`), sans prévenir ni demander confirmation. Or `<Prerequis>` (`:27`) affirme : « Aucun téléchargement supplémentaire nécessaire pour la vérification locale. » Sur mon forfait mobile de 2 Go/semaine ou hors ligne à la maison, cette commande soit bloque/échoue sans réseau, soit consomme ~245 Mo par surprise (et prend de longues minutes sur connexion lente). De plus, dans l'Exemple 1 (`:285-290`), la sortie de `code --version` n'apparaît même pas dans le bloc de résultats. — Prévenir que `code --version` dans Ubuntu retélécharge le serveur VS Code (~245 Mo) si VS Code Windows a été mis à jour entre-temps (donc ne la lancer que sur Wi-Fi, ou vérifier plutôt depuis Ubuntu que `code` est trouvé avec `which code` / depuis VS Code Windows via `Aide > À propos` quand on est hors ligne), et montrer un exemple de sortie réelle lorsque le serveur est déjà à jour.

---

## Gênes

- [gênant] `05-sauvegarder-et-verifier.mdx:740-741` (ainsi que `:784`, `:826`, `:859`) — Contradiction directe avec le chapitre 3 (`03-installer-tes-outils.mdx:487` et `:641-645`). La leçon 5 me dit : « pour **Python** sous Windows : `python.org/downloads` ou le Microsoft Store » (`:740`), puis dans l'Exemple 1 (`:784`) : « À Bafoussam, Awa cherche "télécharger Python Windows" sur son navigateur. ... elle télécharge l'installateur uniquement depuis `python.org/downloads`. » Or au chapitre 3 (`:487`), on m'a formellement dit : « Sous Windows, n'installe pas Python côté Windows. ... La formation fait tout dans Ubuntu ». De même, `:741` dit « pour **Git** et **VS Code** sous Windows : passe uniquement par les sites officiels présentés au chapitre 3 », alors que le chapitre 3 n'a présenté aucun site officiel pour Git sous Windows (il disait de ne pas installer Git for Windows et d'utiliser le Git d'Ubuntu). En lisant que mon propre personnage télécharge Python pour Windows, je doute d'avoir bien suivi le chapitre 3. — Respecter la règle du chapitre 3 : rappeler que sous Windows (WSL), Python et Git s'installent dans Ubuntu via `apt`, que `python.org/downloads` concerne Mac (ou une installation Windows hors formation), et adapter l'Exemple 1 (par exemple Awa refusant un faux site pour **VS Code** au lieu de `code.visualstudio.com`, ou Mariam sur Mac avec `python.org/downloads`).

- [gênant] `05-sauvegarder-et-verifier.mdx:597-599` — La leçon 4 m'invite à cliquer sur **New discussion** sur GitHub pour poser une question, ainsi qu'à « interroger l'agent IA de la formation ». D'une part, je n'ai pas encore de compte GitHub (les chapitres 3 `:701`, 4 `:65` et 5 `:89` reportent sa création au module 0.2) : si je clique sur **New discussion**, GitHub me demande de me connecter ou de créer un compte (avec 2FA obligatoire selon la leçon 5 `:778`). D'autre part, je ne sais pas où se trouve « l'agent IA de la formation » dont parle la ligne 597, et le chapitre 3 m'a justement interdit d'utiliser un assistant IA pour coder à l'étape 0. — Préciser que consulter et chercher dans GitHub Discussions fonctionne sans compte, mais que publier une nouvelle discussion nécessite de créer un compte GitHub gratuit (protégé par 2FA), et expliquer en une phrase où accéder à l'agent IA de la formation (et en quoi il diffère d'un assistant de génération de code).

- [gênant] `05-sauvegarder-et-verifier.mdx:215`, `:320-322` et `:425` — Décalage entre ce qui est expliqué pour `pytest` et ce qu'affiche ou accepte `outils/check.py` :
  1. Ligne 215 parle des codes de sortie (`0`, `1`, `5`) sans dire qu'un code de sortie ne s'affiche pas dans le terminal, et `:320-322` titre `<Erreur titre="check.py ne trouve pas le chemin ou renvoie le code 5">`. En testant `python outils/check.py dossier-inexistant`, le programme affiche `Aucun exercice trouvé dans dossier-inexistant (il faut un dossier tests/).` et renvoie le code de sortie `2` (invisible sans vérifier `$?`), pas `5`.
  2. Ligne 425 présente `-v` et `--tb=short` pour `pytest` juste avant `python outils/check.py <chemin>`, sans donner la commande `pytest <chemin>/tests -v --tb=short` pour les utiliser, ni prévenir que `python outils/check.py` les refuse (`unrecognized arguments: -v`, car `check.py` propose `--details`). — Expliquer qu'un code de sortie reste interne au terminal, aligner l'encadré d'erreur sur le vrai message de `check.py`, et préciser comment passer `-v`/`--tb=short` à `pytest` directement (ou `--details` à `check.py`).

- [gênant] `05-sauvegarder-et-verifier.mdx:106`, `:126` et `:316` — Commandes incomplètes ou en contradiction avec le chapitre 4 :
  - Ligne 106 (Exemple 2) : « Dans Ubuntu, il crée d'abord une copie propre de ses fichiers d'exercices dans `~/sauvegarde-cours` » — je n'ai jamais appris à copier un dossier dans Ubuntu (`cp -r` n'a été vu ni aux chapitres 1 à 4 ni ici).
  - Ligne 126 : « (ou exclut `.venv`). Tu recréeras `.venv` en une commande avec `pip install -r outils/requirements.txt`. » Outre la faute (`exclut` → `exclus`), on ne recrée **pas** `.venv` en une commande `pip install` : comme appris au chapitre 4, il faut d'abord `python3 -m venv .venv`, puis `source .venv/bin/activate`, puis `pip install -r outils/requirements.txt` (et `--no-index --find-links ~/paquets` hors ligne). Même chose ligne 316 : si je suis hors ligne chez moi, relancer `pip install -r outils/requirements.txt` seul échoue. — Retirer ou illustrer `cp -r` à la ligne 106, corriger « exclus », et rappeler les trois commandes (plus l'option hors ligne `~/paquets`) aux lignes 126 et 316.

- [gênant] `05-sauvegarder-et-verifier.mdx:66`, `:216`, `:768`, `:810`, `:926` — Termes techniques utilisés avant d'être définis :
  - **clés d'API** (`:66`) : jamais expliqué dans les chapitres 1 à 5 (une débutante ne sait pas ce qu'est une API ni une clé d'API).
  - **Flake8** (`:216`) et **linter** (`:926`) : deux termes de jargon non définis (dire simplement « un vérificateur de style (*linter*) » et éviter « de style Flake8 »).
  - **`curl`**, **`wget`**, **`sh`** (`:768`) : jamais vus auparavant (gloser `curl`/`wget` en « des outils qui téléchargent depuis Internet » et `sh` en « un autre shell comme `bash` »).
  - **token** (`:810`) : utilisé en anglais dans le titre avant même « jeton d'accès » (`:812`).

- [confort] `05-sauvegarder-et-verifier.mdx:57` (et `:222`, `:409`, `:581`, `:760`) — Les liens d'images `./assets/...svg` pointent vers `cours/assets/` qui n'existe pas dans le dépôt (les fichiers sont dans `../assets/`), donc les schémas ne s'affichent pas si j'ouvre le fichier dans VS Code ou sur GitHub (même comportement que dans les chapitres précédents).

- [confort] `05-sauvegarder-et-verifier.mdx:77` — À la racine de `ai-engineering`, `Ctrl+A` puis `Ctrl+clic` sur `.venv` sélectionne aussi `.git`, `docs/`, `outils/`, etc. (sans gravité, ~4,2 Mo, mais différent de « tes dossiers de travail » / Exemple 1 « ses dossiers d'exercices » alors que les exercices sont dans `00-fondations/`, `01-ml/`, etc.).

- [confort] `05-sauvegarder-et-verifier.mdx:249` — L'exemple `python outils/check.py 00-fondations/01-python` répond aujourd'hui `Aucun exercice trouvé` car `01-python/` ne contient pas encore `exercices/`. Préciser « une fois le module commencé » évite de penser à une erreur locale.

- [confort] `05-sauvegarder-et-verifier.mdx:395`, `:445`, `:606`, `:663`, `:776` — Petites aides bienvenues pour une débutante totale : expliquer brièvement « fonction » (`:395`) et signaler qu'on peut ignorer `in <module>` (`:445`) ; rappeler comment taper l'accent grave `` ` `` sur clavier AZERTY Windows (`AltGr + 7`, `:606`, `:663`) ; gloser en une phrase ce qu'est un gestionnaire de mots de passe avec un exemple gratuit (`:776`).

---

## Ce qui aide

- **Progression et ton rassurant** : la leçon 2 sur `templates/exercice` dédramatise la croix rouge `✗` (`NotImplementedError`) avant même de coder le premier exercice, ce qui évite de paniquer au module 0.1.
- **Méthode « de bas en haut » (leçon 3)** : le découpage **QUOI → OÙ → CHEMIN** et le piège de la `SyntaxError` décalée (`while True print(...)`) sont très clairs et immédiatement applicables, même sans connaître Python.
- **Dépannage structuré (leçon 4)** : les quatre vérifications de base (`pwd`, `(.venv)`, orthographe, terminal rouvert) et le modèle de question claire avec bloc `` ``` `` répondent directement aux erreurs les plus fréquentes.
- **Sécurité adaptée au débutant (leçon 5)** : l'interdiction claire de `sudo pip install` et de `curl ... | bash` est bien justifiée par les droits du superutilisateur et le fonctionnement de `.venv`.
- **Commandes Python/test fidèles** : `python outils/check.py templates/exercice` et `ruff check templates/exercice/starter` donnent exactement les sorties annoncées (`✗ templates/exercice : 6 failed ... NotImplementedError` et `All checks passed!`).

---

## Verdict

**Relecture : bloquant** (2 bloquants, 5 gênants, 4 conforts à corriger avant validation).

### Vérification des commandes (environnement réel)

1. `code --version` dans Ubuntu (WSL) : **a déclenché un téléchargement inattendu** (`Updating VS Code Server... / Downloading: 0%... 1%...`), contredisant `<Prerequis>` (« Aucun téléchargement supplémentaire nécessaire »).
2. `python outils/check.py templates/exercice` : **conforme** (`✗ templates/exercice : 6 failed in 0.17s / → NotImplementedError: À toi de jouer : calcule la moyenne des ventes.`).
3. `ruff check templates/exercice/starter` (et `ruff check templates/exercice`) : **conforme** (`All checks passed!`).
4. `python outils/check.py dossier-inexistant` : affiche `Aucun exercice trouvé dans dossier-inexistant (il faut un dossier tests/).` avec code de sortie **`2`** (et non `5`).
5. `pytest templates/exercice/tests -q --tb=short` : affiche `FFFFFF` et `6 failed in 0.22s`, conforme à la description de `pytest` direct en leçon 3 (`F` pour échec).

### Mini-exercices (faits avant de lire les solutions)

- `sauvegarder-1` (leçon 1) : **Réussi**
- `sauvegarder-2` (leçon 1) : **Réussi**
- `verification-1` (leçon 2) : **Réussi**
- `verification-2` (leçon 2) : **Réussi**
- `lire-erreur-1` (leçon 3) : **Réussi**
- `lire-erreur-2` (leçon 3) : **Réussi**
- `depanner-1` (leçon 4) : **Réussi**
- `depanner-2` (leçon 4) : **Réussi**
- `securite-1` (leçon 5) : **Réussi**
- `securite-2` (leçon 5) : **Réussi**

### Ce que je sais faire maintenant

Je sais sauvegarder mes fichiers Ubuntu sur une clé USB via `explorer.exe .` sans copier `.venv`, vérifier mes outils Python (`python`, `git`, `pytest`, `ruff`, `check.py` et `ruff check`) dans `.venv`, lire un message d'erreur Python de bas en haut, chercher ou formuler une demande d'aide structurée, et éviter les pièges courants (`sudo pip install`, `curl | bash`, faux sites de téléchargement) — mais la discordance entre les objectifs annoncés (`git commit`/`push`) et la leçon 1, ainsi que le téléchargement déclenché par `code --version` dans WSL, m'empêchent de valider ce chapitre tel quel en autonomie.
