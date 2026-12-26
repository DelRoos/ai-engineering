# Relecture expert (étape 8) — `0.2/bisect` — 26 décembre 2026

Relecteur : sous-agent `relecteur-expert`, sans le contexte de la rédaction.
Pages ouvertes : b9d69b59599a9774.txt (git-bisect, page générale), 0ac9d8c0b5d47814.txt (Pro Git, Déboguer avec Git), b20c2a4ef6f8d706.txt (git-bisect-lk2009), 88f1fb2f3ba59882.txt (gitglossary), 4246138eaf3335ee.txt (git-bisect/fr).
Pages lues en plus (téléchargées dans le scratchpad, hors du dépôt, le 26 décembre 2026) : `git-scm.com/docs/git-bisect/2.53.0` et `/2.54.0` (les deux redirigent vers `/2.52.0`, que l'historique de la page annonce valable de 2.52.0 à 2.54.1 : « 2.52.1 → 2.54.1 no changes »), `git-scm.com/docs/gitglossary/2.53.0`, et les notes de version de Git 2.36.0 (`Documentation/RelNotes/2.36.0.adoc`, dépôt git/git sur GitHub).

## Contrôles relancés par le relecteur

- `contenu.py` sur la leçon seule, sans `--lecon` : 16 bloquants, tous sur le front matter et les sections du cadre (normal pour une leçon isolée). Avec `--lecon 00-fondations/02-outils bisect` : 0 bloquant, 0 alerte.
- `sources.py` : 0 bloquant, 14 alertes `fait-sans-renvoi`, toutes sur les prix inventés du fil rouge ou la date des relevés : rien à corriger.
- Reprise de textes : aucune suite de 8 mots identiques à une source, hors noms de commandes (`git bisect start git bisect bad…`).
- Dépôt d'essai reconstruit avec Git 2.54.0 et Python 3.15.0 (macOS, `LANG=C`, `sed -i ''`). Historique, total faux (7660), sessions à la main et avec `run`, erreur 2 et mini-exercice 2 : mêmes sorties que les relevés (hors hash, les dates n'étant pas fixées chez moi).
- Rejoués en plus : fichier modifié avec la session à la main ; code de sortie 128 ; code 127 au deuxième test ; code 127 au premier test avec un bon commit qui rend 0 ; script aux fins de ligne CRLF ; `sed -i` sous la forme GNU avec le `sed` de macOS ; message `Permission denied` avec `/bin/dash` (le `/bin/sh` d'Ubuntu).
- Schéma rendu à 360 px avec `rsvg-convert` : juste, lisible, conforme au texte (tests 1, 2, 3 sur f783b6d, 39496e9 et 2198cd0).

## Bloquant

Aucun.

## Important (majeur)

- [majeur] lecon.mdx:82 — Texte actuel : « Il affiche alors `Your local changes to the following files would be overwritten by checkout` et ne démarre pas la session (relevé le 26 décembre 2026). » C'est vrai seulement pour la forme en une ligne `git bisect start HEAD v1.0`, celle du relevé. Avec la session à la main que la leçon enseigne juste après (`start`, `bad`, `good v1.0`), `start` et `bad` réussissent ; seul `good v1.0` échoue (code 1). **La session est ouverte** : `git status` affiche `You are currently bisecting, started from branch 'main'`, et `git bisect log` liste `start`, `bad` et `good`. Preuve : rejoué avec Git 2.54.0, `prix.py` modifié. `git bisect reset` répond `Already on 'main'` et garde la modification (`M prix.py`). Correction : « Git refuse de sortir le commit et affiche `… would be overwritten by checkout`. Si tu as tapé `git bisect start` avant, la session est pourtant ouverte : tape `git bisect reset`. Ta modification reste sur `main`. Fais un commit ou un `git stash`, puis recommence. » Ajouter aussi la raison de fond, en une phrase : une modification d'un fichier que les commits testés ne changent pas suivrait Git dans chaque commit, et fausserait les tests.

- [majeur] lecon.mdx:170-174 et 263 — Règle des codes 126 et 127 incomplète. Le tableau les classe dans « mauvais ». La ligne 174 dit « Pour Git, ils voudraient donc dire « mauvais » ». L'erreur 2 montre ensuite un arrêt, présenté comme un constat propre à « Git 2.54 ». Awa ne sait donc pas quand Git compte 126 ou 127 comme « mauvais », ni quand il s'arrête. Les deux textes ne se contredisent pas, mais la règle réelle manque. Preuves :
  - doc versionnée (2.52.0, valable pour 2.53 et 2.54), section « Bisect run » : 126 et 127 « are normal errors in the script, as far as bisect run is concerned » ;
  - notes de version de Git 2.36.0, lues le 26 décembre 2026 : « A user can forget to make a script file executable before giving it to "git bisect run". In such a case, all tests will exit with 126 or 127 error codes, even on revisions that are marked as good. Try to recognize this situation and stop iteration early. » Le comportement existe donc depuis 2.36, et la version d'Awa (2.53) l'a ;
  - rejoué avec Git 2.54.0 : un script qui rend 127 au deuxième test relance la vérification sur le bon commit. Il y obtient 0, puis compte le commit testé comme mauvais et poursuit. Un script qui rend 127 au premier test, avec 0 sur le bon commit, donne un **faux coupable** (« Horaires du marché » au lieu de « Ajout du prix de l'huile »).

  Correction :
  - remplacer « voudraient donc dire » par la règle : « La documentation les compte comme « mauvais ». Mais un script non exécutable rendrait alors chaque commit mauvais. Depuis Git 2.36, Git vérifie : quand il reçoit 126 ou 127, il relance le script sur le bon commit. S'il y obtient le même code, il s'arrête (erreur ci-dessous). Sinon, il compte le commit comme mauvais. » ;
  - à la ligne 263, écrire « Git (depuis la version 2.36) » au lieu de « Git 2.54 » ;
  - ajouter le renvoi aux notes de version 2.36.0, après lecture avec `lire_page.py`, et un fait dans `sources.yaml` ;
  - garder la conclusion pratique : essayer le script à la main avant `git bisect run`.

- [majeur] lecon.mdx:343 et sources.yaml (`doc-git-bisect`) — Règle commune 17 non suivie : la leçon cite la page générale `git-scm.com/docs/git-bisect`. Elle décrit la dernière version : le texte gardé (b9d69b59599a9774.txt) contient `--reset-when-found`, option absente de la page 2.52.0, qui vaut pour 2.52.0 à 2.54.1 (l'historique de la page indique un changement en 2.55.0). `git-scm.com/docs/git-bisect/2.53.0` redirige vers `/2.52.0`. J'ai comparé chaque passage cité par la leçon : les codes 0, 1 à 127 sauf 125, 125, « Any other exit code will abort », la phrase sur 126 et 127, « 675 revisions… (roughly 10 steps) » puis « 337… (roughly 9 steps) », `reset`, le commit sauté voisin, le script hors du dépôt, `git bisect start HEAD v1.2`, « any property ». Ils sont **identiques** dans la page 2.52.0. Il n'y a donc aucun écart de contenu. La définition de *detached HEAD* de `gitglossary/2.53.0` est elle aussi identique. Correction : relire `https://git-scm.com/docs/git-bisect/2.52.0` avec `lire_page.py`, citer cette page (titre avec « 2.52.0 », en précisant qu'elle vaut jusqu'à 2.54.1), et le noter au journal. Ne pas ajouter `--reset-when-found` à la leçon : Git 2.53 ne l'a pas.

- [majeur] lecon.mdx:172 — Texte actuel : « `128` à `255` | Git arrête tout de suite la recherche ». Il manque ce qu'Awa doit faire ensuite. Rejoué avec Git 2.54.0 (script `exit 128`) : `error: bisect run failed: exit code 128 from '…' is < 0 or >= 128`. Après cela, `git status` affiche `HEAD detached at …` et `You are currently bisecting`. La session reste ouverte, comme dans l'erreur 2. Correction : « Git arrête `git bisect run`, mais la session reste ouverte : termine-la avec `git bisect reset` ». On peut aussi le dire une fois, sous le tableau, pour tous les arrêts (codes 128 à 255, erreur 2).

## Mineur

- [mineur] lecon.mdx:84 — « Une session suit quatre commandes », mais le paragraphe n'en nomme que trois (`start`, `bad`, `good v1.0`). Correction : « Une session commence par trois commandes » (ou nommer la quatrième, `git bisect reset`, qui vient plus loin).
- [mineur] lecon.mdx:64 — « La leçon sur `git blame` t'aide quand tu sais déjà où se situe le problème ». La source dit « peut aider » (f37) : la nuance est perdue (défaut 2). Correction : « peut t'aider ».
- [mineur] lecon.mdx:70 — « révision » est employé (« 675 révisions ») une phrase avant sa définition (défaut 7). Correction : mettre « Une révision (*revision*) est ici une version du projet, c'est-à-dire un commit » avant la phrase sur la documentation.
- [mineur] lecon.mdx:174 — « Les trois premières lignes viennent de la documentation de `git bisect`. La dernière vient d'un article… » La documentation couvre aussi la dernière ligne (« Any other exit code will abort the bisect process », f16). Ces deux phrases de méta-commentaire n'aident pas Awa. Correction : les supprimer, et mettre un seul renvoi `doc-git-bisect` (version 2.52.0) sous le tableau.
- [mineur] lecon.mdx:176 — « Git ne pourra plus dire lequel est le premier mauvais ». La doc dit « unable to tell **exactly** which ». En pratique, Git donne une liste de candidats (lk2009, ligne 699 : « The first bad commit could be any of: »). Correction : « Git ne pourra plus dire exactement lequel ; il te donnera une liste de candidats à examiner ».
- [mineur] lecon.mdx:244 — L'erreur 1 dit qu'après le `bad` trop rapide, « Git conclut ». Le relevé montre une étape de plus : Git sort « Message de remerciement » (e2f8e15), Koffi répond `good`, puis Git conclut (défaut 15). Correction : « Au test suivant, sur « Message de remerciement », il répond `good`. Git conclut : … »
- [mineur] lecon.mdx:258 — Sous Ubuntu, `/bin/sh` est `dash`, et la ligne affichée aura un numéro : `'/home/awa/verifier-total.sh': 1: /home/awa/verifier-total.sh: Permission denied`. Preuve : reproduit avec le `/bin/dash` de macOS, appelé comme Git appelle le shell (`sh -c '<cmd> "$@"' '<cmd>'`) : code 126 et ce message. Ce n'est pas un relevé fait avec Git sous Ubuntu. Correction : remplacer la ligne par cette forme, ou dire « (sous Ubuntu, un `1:` peut s'ajouter) ».
- [mineur] lecon.mdx:252-276 — L'erreur 2 ne traite que 126. Le même arrêt, `bogus exit code 127 for good revision`, apparaît si le chemin du script est mal tapé, par exemple `~/verifier-totale.sh`. Il apparaît aussi si le fichier a été écrit sous Windows avec des fins de ligne CRLF. Preuve : rejoué, un script CRLF donne `env: bash\r: No such file or directory`, code 127 (`/usr/bin/env: 'bash\r'…` sous Ubuntu). Correction : une phrase dans la cause : « Avec 127, la commande est introuvable : vérifie le chemin du script ».
- [mineur] lecon.mdx:159 — « HEAD détaché » est bien expliqué, mais sans gras ni entrée de glossaire. Awa le revoit dans `git status` (`HEAD detached at`) et l'a croisé sans définition au chapitre 7 (07-les-branches.mdx:1282, 1290). Correction : écrire « **detached HEAD** (HEAD détaché) », catégorie A, et le proposer au glossaire. Définition fidèle au glossaire de Git (lignes 637-645 et 737) : « HEAD contient directement l'identifiant d'un commit, et non plus le nom d'une branche ». La leçon `reflog` n'a qu'à y renvoyer.
- [mineur] lecon.mdx:159 — « la leçon sur le reflog montre comment le retrouver » : la leçon `reflog` actuelle ne parle pas de HEAD détaché (aucune occurrence de « détach » ni de « detach »). Correction : « la leçon sur le reflog montre comment retrouver un commit qui n'est sur aucune branche ». On peut aussi donner le geste sûr, déjà enseigné : avant `git bisect reset`, `git branch <nom>` donne un nom à un commit fait par erreur.
- [mineur] lecon.mdx:161 — « tu restes dans un état mal défini » (Pro Git) reste vague pour Awa. Correction : dire concrètement ce qui se passe. Tu restes en HEAD détaché sur un ancien commit, et tes fichiers montrent cette ancienne version. La session survit à la fermeture du terminal, et `git status` te le rappelle (`You are currently bisecting`).
- [mineur] lecon.mdx:288 — « 2 multiplié dix fois par lui-même donne 1 024 ». Au sens strict, cela fait 2 puissance 11. Correction : « dix 2 multipliés entre eux (2 × 2 × … × 2) donnent 1 024 ».
- [mineur] lecon.mdx:338 (et Glossaire proposé du journal) — Définition de « premier mauvais commit » : « Le plus ancien commit où le comportement cherché apparaît ». Elle contredit la ligne 76 (il peut y en avoir plusieurs, lk2009 f41). Correction : « Commit qui introduit le comportement cherché : il l'a, et le commit juste avant lui ne l'a pas. C'est celui que `git bisect` désigne à la fin. »
- [mineur] lecon.mdx:35 — `sed -i 's/800/80/' prix.py` est la bonne forme pour Ubuntu (WSL), comme au chapitre 7 et dans la leçon `sed`. Le journal et l'en-tête du relevé disent bien que `sed -i ''` a été lancé sous macOS. Mais sur un Mac, qui est un système accepté, la commande échoue (`sed: 1: "prix.py": extra characters at the end of p command`, constaté). Le bloc continue, et le commit « Ajout du prix de l'huile » est créé **sans** le bug : toute la leçon tombe à plat. Correction : une demi-phrase sous le bloc, « (sur macOS : `sed -i '' 's/800/80/' prix.py`, voir la leçon `sed`) ».
- [mineur] lecon.mdx:196 — « Tout autre résultat donne le code 1, même un plantage de Python ». C'est juste pour ce script, mais un commit qui plante pour une autre raison serait alors compté « mauvais ». Correction (facultative) : une demi-phrase, « si un commit ne peut pas être testé pour une autre raison, un script plus fin renverrait 125 », avec le renvoi au tableau.
- [mineur] lecon.mdx:153-157 — La sortie de `git status` est coupée : la ligne `nothing to commit, working tree clean` du relevé manque, et la coupe n'est pas annoncée (défaut 11). Correction : ajouter la ligne, ou écrire « (extrait) » avec `…`.
- [mineur] assets/bisect-schema.svg — Le résultat (2198cd0) n'est pas repéré sur la ligne des commits : il faut déduire que c'est le cercle du test 3. Correction (facultative) : un anneau en pointillé autour du cercle `cx="460"`, du même style que le cadre du résultat.

## Points signalés par le rédacteur : verdicts

- **« bogus exit code 126 »** : le comportement est documenté depuis Git 2.36 (notes de version). Il ne dépend donc pas d'un simple constat sur 2.54. Il est compatible avec la doc (« mauvais ») une fois la règle complète écrite : voir le deuxième majeur. Session restée ouverte : confirmé.
- **HEAD détaché sans gras** : à mettre en gras et à proposer au glossaire dans cette leçon (catégorie A, `detached HEAD`), parce que c'est la première leçon où Awa le voit dans `git status`. La leçon `reflog` y renvoie (voir les mineurs sur la ligne 159).
- **Glossaire proposé** : `bisect` (A, « baï-sèkt ») : utile et bien classé. `premier mauvais commit` (B, *first bad commit*) : utile, car Git l'écrit en anglais dans sa sortie ; corriger sa définition (mineur, ligne 338). `recherche dichotomique` (B, *binary search*) : utile, terme général qui resservira, bien classé. Ajouter `detached HEAD` (A).
- **`sed -i`** : forme GNU juste pour la cible (Ubuntu) et transparente au journal. Ajouter la demi-phrase pour macOS (mineur, ligne 35).

## Points vérifiés et justes

- La session est fermée par `git bisect reset` dans l'exemple 1 (ligne 161), l'exemple 2, la correction de l'erreur 1, l'erreur 2 et le mini-exercice 2. HEAD détaché montré par `git status` pendant la session.
- Codes 0, 1 à 127 sauf 125, 125 et 128 à 255 : conformes à la doc 2.52.0 (2.53 et 2.54) et à lk2009. Script `verifier-total.sh` (`#!/usr/bin/env bash`, `$(…)`, `head -n 1`, `[[ == ]]`, `exit`) : tout est vu au chapitre 4, tourne sous bash, et rend 1 pour tout autre résultat. Ajouter `set -euo pipefail` par habitude ne change rien au code rendu.
- Script placé hors du dépôt (f19), et `git bisect start HEAD v1.0`, mauvais commit d'abord (f35).
- Calculs : 3 × 2 500 + 2 × 800 = 9 100 ; 3 × 2 500 + 2 × 80 = 7 660 ; 6 suspects, 3 tests ; 100 suspects, 7 réponses ; 1 000 suspects, 10 réponses.
- Mini-exercice 1 : une seule réponse défendable. Mini-exercice 2 : il fait écrire du code et marche sur le dépôt d'Awa ; la solution est juste (rejouée).
- Règles 3, 4, 11, 13, 14, 15 et 16 du chapitre respectées. Ton neutre aux lignes 5, 149 et 248. Aucune commande dangereuse, aucun secret, aucune donnée personnelle.
- Licences : Pro Git (CC BY-NC-SA) et la doc de Git (GPL-2.0) sont seulement paraphrasées. Les citations sont courtes et le schéma est original.
- Longueur et phrases : `contenu.py --lecon` au vert ; 1 879 mots selon le journal.

## Faits non vérifiés

- Sorties avec Git 2.53 sous Ubuntu 26.04 (WSL) : aucun relevé sous Linux. La ligne `Permission denied` avec `dash` est émulée, pas relevée avec Git.
- Quand Git relance le script sur le bon commit : à chaque 126 ou 127, ou seulement au premier ? Constaté au deuxième test dans mon essai, mais je n'ai pas lu le code source.
- Langue des messages de Git dans un Ubuntu WSL neuf.
- Licence de Pro Git (CC BY-NC-SA 3.0) : reprise de la leçon `stash`, non écrite dans les pages lues.
