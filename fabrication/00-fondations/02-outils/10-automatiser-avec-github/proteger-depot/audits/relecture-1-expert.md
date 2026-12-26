# Relecture 1 — expert — `0.2/proteger-depot` — 2026-12-26

**Verdict : 0 bloquant, 5 majeurs, 10 mineurs.** Les 52 citations, les 31 phrases sourcées et les
libellés de l'interface sont, pour l'essentiel, fidèles aux pages lues. Les défauts sérieux sont des
situations où l'apprenante se bloque, ou croit avoir retiré un secret.

Essais faits en local (Git, dossier temporaire, aucun accès à GitHub). Lignes : `lecon.mdx`.

## Bloquants

Aucun.

## Majeurs

- **[majeur] M1 — l. 56, 101, 198-206, 271 — Piège non annoncé : un contrôle exigé qui ne porte plus le même nom bloque toutes les PR.**
  - Preuve : la règle retient un nom de job (`ee50936da33c6420` : « Workflow: The name format is <job name>. »). La leçon 10.1 crée le job `verifier` ; la leçon 10.4 crée le job `tests`. Or la l. 271 annonce que « la leçon suivante remplace ce contrôle ». Si Awa remplace le workflow dans un dépôt protégé, `verifier` n'est plus jamais envoyé : la PR reste en attente. Avec « Do not allow bypassing » coché, elle ne peut plus fusionner, même la PR qui fait le remplacement. La doc décrit le même symptôme pour un contrôle jamais lancé : « the pull request is blocked with "Waiting for status to be reported." » (`71e790addf76d15f`). L'application au job renommé est une déduction, à écrire sans renvoi. La leçon 10.4 n'en parle pas non plus.
  - Même symptôme pour une PR venue d'un fork tant que le workflow n'a que `push` : la l. 101 dit la limite, pas la conséquence (la PR reste bloquée).
  - Correction : ajouter une `<Erreur>` « Ma pull request attend un contrôle qui n'arrive jamais ». Cause : job renommé ou supprimé, ou workflow non déclenché. Remède : « Settings » > « Branches » > « Edit », retirer l'ancien nom, choisir le nouveau après un passage vert, enregistrer. Compléter l. 101 et l. 271. Signaler le point à la leçon 10.4.

- **[majeur] M2 — l. 11-20, 45, 61-84 — Le dépôt d'essai ne permet pas de suivre l'exemple 1.**
  - Preuve : le bloc de départ ne crée ni remote ni workflow. Commandes exécutées telles quelles : `git push` donne `fatal: No configured push destination.` (code 128), puis `git push -u origin ajout-savon` donne `fatal: 'origin' does not appear to be a git repository` (code 128). Dans `scripts/releve.sh`, le rédacteur a ajouté `git remote add origin …` et un premier push, absents de la leçon. « Pousse d'abord ton workflow » (l. 45) ne dit pas lequel, ni dans quel dépôt. « Les parties locales » (l. 20) ne sont pas nommées.
  - Correction : dire dans quel dépôt créer la règle (celui de la leçon 10.1, `kara-github-actions`, qui a déjà le job `verifier`, est le plus simple), ou donner la création du dépôt public vide, `git remote add origin`, le workflow et le premier push. Dire que les commandes `git push` de l'exemple 1 exigent GitHub et que, sans compte, on lit l'exemple 1 et on fait l'exemple 2.

- **[majeur] M3 — l. 183-190 — Retrait d'un secret : la recette laisse des cas où il reste dans le commit, et ne fait rien vérifier.**
  - Cas du `.env` envoyé par erreur, le plus courant. Essai : `.env` suivi, ajout de `.env` à `.gitignore`, puis `git commit --amend --all` : `git show HEAD:.env` affiche encore `K=valeur-secrete-exemple`. « Corrige le fichier » pousse sinon Awa à effacer sa clé de son propre `.env`. Il faut `git rm --cached .env` (chapitre 6) avant l'amend ; essai : le commit ne contient plus `.env`, le fichier reste sur le disque.
  - `git reset --soft` garde l'ancienne version, avec le secret, dans la staging area. Si elle oublie `git add`, le commit neuf contient encore la clé. Le journal a vérifié avec `git log -S`, mais la leçon ne le montre pas. Or push protection ne rattrape pas une clé qu'elle ne reconnaît pas.
  - `HEAD~2` est trompeur s'il y a une fusion dans l'intervalle. Essai : après `git merge main`, `git reset --soft HEAD~2` met le fichier d'Aïcha dans la staging area, et le commit neuf l'absorbe. Sur un dépôt de deux commits, `HEAD~2` échoue (`unknown revision`, code 128).
  - Correction : ajouter le cas « fichier entier à retirer » (`git rm --cached`) ; faire lancer avant le push une vérification, par exemple `git log --oneline -S "<début de la clé>"` (chapitre 8), qui ne doit plus rien afficher pour les commits à envoyer, ou `git show` ; limiter `HEAD~2` à une branche sans fusion dans ces commits. Préciser à la l. 190 ce que « git add » doit reprendre.

- **[majeur] M4 — l. 55, 105, 107 — « Require approvals » : la leçon suppose la case décochée d'avance, alors que l'erreur bloque.**
  - Preuve : l. 105 « Laisse-la donc décochée ». Le journal reconnaît ce doute (« sans dire si la page la coche d'avance »), mais la leçon ne le dit pas (défaut 4, « doute caché », de `consignes/redaction.md`). De mémoire, l'interface classique la coche avec une approbation dès qu'on active « Require a pull request before merging » ; ni la doc ni deux recherches web du 26 décembre 2026 ne le confirment ni ne l'infirment. Seule, avec la case cochée et sans contournement, Awa ne fusionne plus rien.
  - Correction : écrire une consigne vraie dans les deux cas : « Vérifie que cette case est décochée ; si elle est déjà cochée, décoche-la avant de cliquer sur « Create ». »

- **[majeur] M5 — l. 125-165 — Le workflow modèle envoie le SMS à chaque push, sur toutes les branches.**
  - Preuve : le script annonce « Prévient la présidente par SMS que le site a changé », mais `on: push` réagit à « n'importe quelle branche » (leçon 10.1). Avec la méthode enseignée ici (une branche par changement), la présidente reçoit un SMS avant toute relecture, puis un autre à la fusion. Avec un vrai service, chaque SMS peut coûter.
  - Correction : filtrer sur `main` (`on:` / `push:` / `branches: [main]`), avec une phrase d'explication et le relevé YAML refait. À défaut, prendre un message qui convient à toutes les branches.

## Mineurs

- **[mineur] m1 — l. 107, 219 — Il manque l'enregistrement.** `34d72532f2262115` : « Click Save changes. » Sans ce clic, la règle ne change pas et le blocage reste. Ajouter « Save changes » aux deux endroits.
- **[mineur] m2 — l. 70-77 — Le message montré n'est pas celui du cas de Koffi.** Son commit n'a jamais été contrôlé et il manque la pull request ; le message de la doc concerne un contrôle en échec. La leçon le dit à moitié (« elle change selon la condition qui manque »). Dire clairement que chez lui la raison sera sans doute l'absence de pull request ou de contrôle, et que l'essentiel est `GH006`.
- **[mineur] m3 — l. 33 — Renvoi incomplet.** « Chaque job de ton workflow en produit un » n'est pas dans `gh-regles-depannage`, qui ne prouve que le nom. La preuve est dans `gh-checks-depannage` : « Every job in a workflow run creates its own check run automatically ». Ajouter le fait et le renvoi.
- **[mineur] m4 — l. 45 — La phrase dit un peu plus que la source.** La citation dit que le contrôle « must have completed successfully […] during the past seven days », pas que la liste ne propose que ceux-là. Écrire « Pour être exigé, un contrôle doit avoir réussi… », puis la conséquence pour la liste comme une déduction.
- **[mineur] m5 — l. 41 — Le dépôt privé n'est pas traité.** La source réserve les dépôts privés aux offres payantes. Ajouter : « Avec le compte gratuit, un dépôt privé n'a pas cette protection. »
- **[mineur] m6 — l. 95 — Cas « squash » ou « rebase » sans suite.** Le fast-forward ne vaut que pour un merge commit. La leçon 9.6 enseigne les trois façons ; avec les deux autres, le `main` local diverge et `git pull` ne suffit plus. Une phrase : « Ici, ne choisis pas les deux autres façons : ton `main` local divergerait. »
- **[mineur] m7 — l. 99 — « Tu peux la garder » sans dire l'état de départ.** Selon la doc, c'est le comportement par défaut (« This is the default behavior for required status checks »). Le dire. Rappeler aussi de se placer sur sa branche avant `git merge origin/main` : lancée sur `main`, la commande ne met pas la branche à jour.
- **[mineur] m8 — l. 139 — Clé tapée dans le terminal.** Avec la fausse valeur, aucun risque ; avec une vraie clé, `export …="clé"` reste dans l'historique du shell. Ajouter « seulement avec une fausse valeur ; une vraie clé se lit depuis `.env` ».
- **[mineur] m9 — l. 194 — Après la révocation, que faire de l'ancien commit ?** La doc (étape 7) dit que le secret peut rester dans l'historique et que le nettoyer est une opération destructrice. Une phrase suffit : une fois la clé révoquée, ne réécris pas l'historique et n'utilise pas `git push --force` (règle 24).
- **[mineur] m10 — l. 22 — Titre « Pourquoi un badge rouge n'arrête personne ».** La section ne parle ensuite que du workflow. Préférer « un workflow rouge ».

## Vérifié et juste

- Tableau des faits : les 31 phrases sourcées, sauf m3 et m4. Libellés et chemins des menus (« Branches », « Secrets and variables », « New repository secret », « Name », « Secret », « Add secret ») conformes aux pages lues.
- Approbation de sa propre PR, règle non appliquée à l'administrateur par défaut, secret absent = texte vide, masquage non garanti, droit d'écriture = lecture de tous les secrets, secrets non transmis depuis un fork, push protection active par défaut pour les dépôts publics.
- Même avec « Do not allow bypassing », le propriétaire peut encore modifier ou supprimer la règle : la sortie de secours de la l. 107 est réelle.
- Sécurité : révocation d'abord, lien de contournement déconseillé, aucune valeur au format d'une vraie clé, pas de `push --force`.
- `avertir.sh` exécuté : les deux sorties sont celles de la leçon. Trois blocs YAML valides selon le relevé du rédacteur (`audits/releves/yaml.txt`, lu, non relancé).
- `sources.py` : 0 bloquant, 4 alertes, toutes sur des dates de relevé ou d'interface. `contenu.py` : 16 bloquants attendus sur une leçon non assemblée (front matter et sections du chapitre).
- Schéma rendu et regardé : juste et lisible.
- Règles 27, 29, 31, 32, 34, 36 respectées ; aucun contenu recopié au-delà de courtes citations ; docs GitHub en CC BY 4.0.
- Glossaire : « branche protégée », « status check » et « push protection » sont absents, mais proposés au journal ; à intégrer avant l'assemblage.
- Longueur : 2 076 mots par un comptage brut qui inclut titres et tableaux. Les ajouts demandés obligent sans doute à couper ailleurs : recompter avec l'outil.

## Non vérifié

- État par défaut de « Require approvals » dans l'interface (M4).
- Texte exact du refus quand il manque une pull request (m2) : aucune page lue ne le donne.
- Affichage exact d'une PR dont le contrôle exigé a été renommé (M1) : déduit de la doc.
- Comportement réel de GitHub et de push protection : aucune action sur GitHub (règle 19).
