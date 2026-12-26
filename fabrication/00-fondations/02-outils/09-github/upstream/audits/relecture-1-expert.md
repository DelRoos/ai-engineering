# Relecture expert (étape 8) — `0.2/upstream` — 26 décembre 2026

Relecteur : sous-agent `relecteur-expert`, sans le contexte de la rédaction.
Pages ouvertes (`fabrication/pages/`) : a6c8ccd3232b13f8.txt (Syncing a fork), 36325f97716f4b12.txt (Configuring a remote…), 56e73670431a6b8a.txt (Fork a repository), 9d3aa7646f67ca9d.txt (Forks), 610e088b28537270.txt (GitHub glossary), 781b065ab4a14cde.txt (Pro Git fr, Contribution à un projet), 02b730c7e40b9ead.txt (git-fetch 2.53.0), 290ec40f6410a394.txt (git-merge 2.53.0), 5d474f32374a69c5.txt (git-remote 2.53.0), f7680f04b30213b4.txt (gitglossary 2.53.0), 745f7db5a41d4855.txt (git-config 2.53.0, déjà dans le cache).
Page lue en plus avec `lire_page.py`, le 26 décembre 2026 : `docs.github.com/en/rest/branches/branches` (14fdff142604848b.txt, section « Sync a fork branch with the upstream repository »). Elle est désormais dans le cache.
Recherches web, le 26 décembre 2026 : comportement de **Sync fork** quand le fork a des commits à lui (changelog de GitHub, renommage « Fetch upstream » en « Sync fork ») ; texte des lignes `hint:` de `advice.diverging` (fils de la liste de diffusion de Git).

## Contrôles relancés par le relecteur

- `contenu.py` sur la leçon seule, sans `--lecon` : 16 bloquants, tous sur le front matter et les sections du cadre (normal pour une leçon isolée). Avec `--lecon 00-fondations/02-outils upstream` : 0 bloquant, 0 alerte.
- `sources.py` : 0 bloquant, 11 alertes `fait-sans-renvoi`, toutes sur la date des relevés ou sur le commit fictif « Tarifs 2027 » : rien à corriger.
- `tableau-faits.md` : les 22 phrases sourcées relues face à leur citation. Proximité faible (lignes 11, 17, 20) : vérifiées dans les pages, justes (la ligne 17 est l'intro de la liste, les étapes suivent f23 à f25).
- Relevé (`audits/releves/releve-complet.txt`) comparé ligne à ligne aux blocs `text` de la leçon : identique. Scripts relus : le faux `ssh` lance `git-upload-pack`/`git-receive-pack` dans les dépôts nus locaux, aucune connexion à github.com (règle 19). Aucun chemin réel dans les fichiers gardés (règle 13).
- Rejoué avec Git 2.54.0 (dépôts nus locaux, chemins de fichiers, scratchpad) le cas **« commit déjà poussé »** de l'erreur 2, non relevé par le rédacteur. Résultats :
  - avant toute action, `git status -sb` affiche `## main...origin/main` : « up to date », sans « ahead » ;
  - le `git reset --hard upstream/main` suivi de `git push origin main` est bien refusé (`hint: use 'git pull' before pushing again.`) : la phrase « ton prochain push serait refusé » est juste ;
  - `git merge upstream/main` sans `--ff-only` crée `Merge remote-tracking branch 'upstream/main'` ; le push vers le fork passe ;
  - **à la mise à jour suivante**, `git merge --ff-only upstream/main` refuse de nouveau (`fatal: Not possible to fast-forward, aborting.`), et refusera à chaque fois : voir le deuxième majeur.
- Schéma rendu à 360 px avec `rsvg-convert` : juste, lisible, accordé au texte (trois gestes numérotés, pointillés légendés). Le sens ne repose pas sur la couleur seule.

## Bloquant

Aucun.

## Important (majeur)

- [majeur] lecon.mdx:160 (et 147) — Texte actuel : « Les deux chemins mènent au même résultat. » C'est vrai seulement quand le `main` du fork n'a aucun commit à lui. Sinon, les deux chemins divergent :
  - en ligne de commande, `--ff-only` refuse (f20, erreur 2) ;
  - sur GitHub, **Update branch** ne fait pas de fast-forward. En cas de conflit, la doc dit que GitHub propose une pull request (f26). Sans conflit, la page « Syncing a fork » ne dit rien. La référence de l'API (`merge-upstream`, « Sync a branch of a forked repository ») prévoit une réponse 409 « because of a merge conflict » et un champ `merge_type` : GitHub fusionne donc quand la branche a divergé. Le changelog de GitHub (renommage en « Sync fork ») ajoute qu'en cas de conflit l'interface propose de contribuer, de jeter ses changements (*discard*) ou de régler le conflit.

  La phrase de la ligne 147 (« Si les changements créent des conflits, GitHub te propose d'ouvrir une pull request ») ne dit pas non plus à Awa ce que cela signifie, ni quoi faire (défaut 5, « cas sans verdict »).

  Correction : « Quand le `main` de ton fork n'a aucun commit à lui, les deux chemins mènent au même résultat. » Et, ligne 147 : « Si GitHub parle de conflits, c'est que le `main` de ton fork a des commits à lui : vois l'erreur 2 plus bas. » Ne pas décrire le bouton *discard* : la page de la doc ne le documente pas.

- [majeur] lecon.mdx:231 — Texte actuel : « Si le commit est déjà sur ton fork, ne fais pas ce reset : ton prochain push serait refusé. Lance plutôt `git merge upstream/main`, sans `--ff-only`. […] Puis pousse vers ton fork. Ensuite, travaille sur des branches. » Trois manques dans ce cas (défaut 5) :
  1. **Comment savoir qu'on est dans ce cas.** `git status` affiche alors `Your branch is up to date with 'origin/main'` au lieu de `ahead … by 1 commit` (rejoué, Git 2.54.0). La leçon ne donne le signe que pour l'autre cas (ligne 220).
  2. **Après.** Le `main` du fork garde pour toujours « Tarifs 2027 » et le merge commit. À chaque mise à jour suivante, `git merge --ff-only upstream/main` refuse de nouveau (rejoué). Awa retombe donc dans l'erreur 2, sans issue, puisque les trois gestes de l'« À retenir » (ligne 290) ne marchent plus pour elle. Et toute branche partie de ce `main` emporte ces deux commits dans sa pull request.
  3. **Conflit possible.** Le plan cite f19 (« If your local branch had unique commits, you may need to resolve conflicts »). La leçon annonce un merge commit et l'éditeur, mais pas le conflit possible.

  Correction proposée (environ 60 mots) : « Tu le sais parce que `git status` dit `up to date with 'origin/main'`. […] S'il y a un conflit, règle-le comme au chapitre 7. À partir de là, ton `main` garde ce commit : chaque mise à jour se fera avec `git merge upstream/main`, sans `--ff-only`, tant que Koffi n'a pas intégré ce commit. Pour proposer ce commit à Koffi, ouvre une pull request depuis `main`. » Si le rédacteur veut donner la parade « crée tes branches depuis `upstream/main` (`git switch -c page-x upstream/main`) », il lui faut une source lue. Pas de `--force` (règle 24) : la leçon a raison de ne pas l'offrir.

## Mineur

- [mineur] lecon.mdx:42 — Choix de `--ff-only` (point du rédacteur) : **justifié**, cohérent avec l'exercice 0.2-ex38 (`consignes-exercices.md`, mutant « `merge` au lieu de `merge --ff-only` »). La doc de Git 2.53 le conseille même dans un cas voisin (git-merge 2.53.0, ligne 1004 : « pass --ff-only when you do not have any work on your own », à propos de « synchronizing with an upstream release point »). Mais l'explication manque une moitié : la leçon ne dit pas que la doc de GitHub fait taper `git merge upstream/main`, ni ce que ferait cette commande sur un `main` qui a un commit à lui. Awa lira la page de GitHub, verra une autre commande, et ne saura pas laquelle croire. Correction : « La doc de GitHub tape `git merge upstream/main`, sans option. Si ton `main` avait un commit à lui, cette commande créerait sans prévenir un merge commit. Avec `--ff-only`, Git refuse au lieu de mélanger. » Renvoi facultatif vers git-merge 2.53.0 (nouveau fait).

- [mineur] lecon.mdx:86 — Texte actuel : « Git l'a créée pendant le fetch (constaté le 26 décembre 2026) ». Point du rédacteur : **confirmé pour Git 2.53** par la doc. git-config 2.53.0 (745f7db5a41d4855.txt, lignes 8066-8071), `remote.<name>.followRemoteHEAD` : « The default value is "create", which will create remotes/<name>/HEAD if it exists on the remote, but not locally ». Correction : remplacer le constat par un renvoi à git-config 2.53.0 (nouveau fait dans `sources.yaml`). Ajouter « comme `origin/HEAD` dans la leçon « Les branches distantes » », que 9.4 explique déjà (branches-distantes/lecon.mdx:105).

- [mineur] lecon.mdx:203-211 — Lignes `hint:` relevées avec Git 2.54 (point du rédacteur). Le conseil `advice.diverging` existe dans Git 2.53 (git-config 2.53.0, ligne 1991 : « Shown when a fast-forward is not possible »), et la sous-commande `git config set` aussi (ligne 883). Le texte exact n'est pas dans la doc : je n'ai pas pu le vérifier pour 2.53. La règle 6 du chapitre couvre ce point (le cadre dira que les `hint:` peuvent changer). Rien à changer dans la leçon.

- [mineur] lecon.mdx:164 — Texte actuel : « Pro Git le dit clairement : ne fais jamais de commit directement sur la branche principale de ton fork. » Dans Pro Git (781b065ab4a14cde.txt, lignes 928-930), la phrase conclut un cas précis : `master` suit `progit/master` et pousse vers `origin`. Git ne prévient alors pas d'un commit sur `master` (« Vous devrez donc prendre garde… »). La raison donnée (« cette branche appartient effectivement au dépôt en amont ») vaut pour tout fork, mais « clairement » et l'absence de condition renforcent la source (défauts 2 et 10). Correction : « Pro Git conseille de ne jamais faire de commit directement sur la branche principale de ton fork, car elle appartient en fait au dépôt en amont. » Ajouter la raison concrète, qui manque à la section (défaut 9) : « Sinon, chaque branche partie de ce `main` emporte ton commit dans sa pull request. »

- [mineur] lecon.mdx:166 — « fusionner la branche cible dans ta branche » : la leçon ne donne pas la commande. Awa ne sait pas que « la branche cible » est ici son `main` à jour. Correction : « après les trois gestes, `git switch page-contact` puis `git merge main` ».

- [mineur] lecon.mdx:229 — La branche `page-tarifs` est créée, puis la leçon n'en dit plus rien (défaut 5). Correction, une demi-phrase : « Pour proposer ces tarifs, pousse `page-tarifs` vers ton fork et ouvre une pull request (leçon « Fork et pull request »). »

- [mineur] lecon.mdx:141-149 — « GitHub peut aussi mettre ton fork à jour » et « Ce bouton met à jour ton fork » : la doc parle de la synchronisation d'**une branche** (titre « Syncing a fork branch from the web UI » ; API : « Sync a branch of a forked repository »). Correction : « met à jour la branche affichée de ton fork, en général `main` ».

- [mineur] lecon.mdx:149 — `git pull` après **Sync fork** : correct dans le cas relevé (fast-forward). Pour la cohérence avec la décision du chapitre sur `git pull` (journal du chapitre, 9.3) : si Awa a suivi le conseil de 9.3 (`git config --global pull.rebase false`) et que son `main` a un commit local, ce `git pull` fusionne sans prévenir. C'est tout ce que `--ff-only` voulait éviter. Sans ce réglage, Git 2.53 s'arrête sur `fatal: Need to specify how to reconcile divergent branches`. Correction, une phrase : « Si `git pull` s'arrête sur des branches divergentes, ou crée un merge commit, ton `main` avait un commit à lui : vois l'erreur 2. »

- [mineur] lecon.mdx:17 — « il reste relié à ce dépôt de départ » puis « ta copie vit sa vie, indépendante de l'original » : la juxtaposition peut dérouter Awa (relié ou indépendant ?). Correction : « Relié, parce que GitHub connaît le lien (pull request, bouton Sync fork) ; indépendant, parce que son contenu ne suit pas l'original. »

- [mineur] lecon.mdx:19 — « GitHub te prévient par un message » laisse penser à une notification ou à un e-mail. Pro Git (ligne 882) : « GitHub vous en informe avec un message comme : » ; ce message est affiché sur la page du fork. Correction : « GitHub l'indique par un message sur la page de ton fork ».

- [mineur] lecon.mdx:7 — « L'exercice de fin de chapitre te fera tout pratiquer sur ton PC, sans GitHub » (point du rédacteur). L'exercice 0.2-ex38 (`consignes-exercices.md`, ligne 30) fait écrire une fonction qui enchaîne `remote add`, `fetch`, `merge --ff-only` et `push` sur des dépôts locaux. « tout » promet trop : ni Sync fork ni la correction de l'erreur 2 n'y sont. Et le chapitre a cinq exercices (ex35 à ex39), pas un seul. Correction : « Un exercice de fin de chapitre (0.2-ex38) te fera pratiquer ces commandes sur ton PC, avec des dépôts locaux à la place de GitHub. » À revérifier quand ex38 sera écrit.

- [mineur] lecon.mdx:62-86 — Règle 4 du chapitre : la leçon dit que les nombres d'objets changeront (ligne 84), mais pas que les **hash** seront différents chez Awa. Correction, une demi-phrase sous l'exemple 1 : « chez toi, les hash et les nombres d'objets seront différents ».

- [mineur] Pratique (suggestion, facultative) — La leçon 9.4 fait pratiquer Awa avec un remote dont l'adresse est un chemin du PC (branches-distantes/lecon.mdx:29). Ici, tout se lit sans rien taper. Un court bloc « pour essayer chez toi », avec deux dépôts nus `kara-upstream`, rendrait le mécanisme tangible avant l'exercice. Il coûte des mots : à ne faire que si les coupes ci-dessous le permettent.

- [mineur] Longueur — 1 916 mots pour un plafond de 2 000. Les corrections ci-dessus ajoutent environ 150 mots. Coupes possibles : la ligne 45 (« Les trois gestes suivent l'image du tableau… », redite de la ligne 21) ; la deuxième moitié de la ligne 23 (redite de l'erreur 2) ; la dernière phrase de la ligne 160 (« Choisis la ligne de commande… »), à garder seulement sous la condition du premier majeur ; la phrase de méta-commentaire de la ligne 19 (« Le texte exact a pu changer depuis »), à fondre en « un message comme ».

## Points signalés par le rédacteur : verdicts

- **`--ff-only` contre `git merge upstream/main`** : choix justifié (sécurité, cohérence avec ex38, conseil voisin de git-merge 2.53). Explication à compléter : dire que la doc de GitHub omet l'option, et ce que ferait la commande sans elle (mineur, ligne 42).
- **Lignes `hint:` et `upstream/HEAD`** : `upstream/HEAD` est confirmé pour 2.53 par git-config 2.53.0 (à citer, mineur ligne 86). Le conseil `advice.diverging` et `git config set` existent en 2.53 ; le texte exact des `hint:` n'est pas vérifiable dans la doc. Le cadre du chapitre le couvre (règle 6).
- **Cas « commit déjà poussé » non relevé** : rejoué par le relecteur. Les commandes sont justes (le push après reset est refusé ; le merge puis le push passent). Mais le cas est incomplet : voir le deuxième majeur.
- **« L'exercice de fin de chapitre te fera tout pratiquer »** : à nuancer et à revérifier quand ex38 sera écrit (mineur, ligne 7).
- **Glossaire : `upstream` (A)** : utile et bien classé. Le double sens avec *upstream branch* est traité (défaut 16). Prononciation « eup-strim » cohérente avec « eup-grède » (glossaire, *upgrade*). Définition fidèle à f1 et f29. Le « Also called origin » du glossaire de GitHub a été écarté à raison (journal) : il contredit les pages pratiques. **Sync fork** et **Update branch** sont des libellés d'interface (règle 21), pas des termes à ajouter.
- **Longueur** : dans la cible ; prévoir les coupes ci-dessus pour absorber les corrections.

## Points vérifiés et justes

- `git remote add upstream <url>` (f6, f10), `git remote -v` avant et après (f7, relevé), `error: remote upstream already exists.` et code 3 (f12, relevé).
- `git fetch` sans nom de remote va vers `origin`, sauf branche amont réglée ailleurs (f14) ; `git fetch upstream` crée `upstream/main` (f10, f15, relevé `* [new branch] main -> upstream/main`).
- `git merge --ff-only` : fast-forward si possible, sinon refus et code non nul (f20) ; 128 relevé ; « Rien n'a changé dans le dépôt » (status relevé : ahead 1, propre). Conseils `hint:` : la mise en garde (« les deux créent un historique différent de celui de Koffi ») est juste pour `--no-ff` comme pour `rebase`.
- Push vers `origin` nécessaire après la synchronisation en ligne de commande (f21) ; relevé `34cddd1..79e1261  main -> main`.
- Étapes de **Sync fork** et **Update branch**, accès en écriture, proposition de pull request en cas de conflit : conformes à la page (f22 à f26), interface datée une fois (règle 21).
- Erreur 1 : `git status` compare à `origin/main`, même après `git fetch upstream` (relevé). Erreur 2, cas non poussé : `git status` avant le reset, ce que `--hard` efface, la branche `page-tarifs` qui garde le commit (règles 8 et 12) ; sorties identiques au relevé.
- Double sens d'« upstream » : remote contre branche amont (f29, f30), cohérent avec 9.4 (branches-distantes/lecon.mdx:131-133).
- Renvois aux leçons voisines : « Fork et pull request » (clone du fork, `origin`), « Les branches distantes » (`git push -u`, `origin/HEAD`), « Envoyer et récupérer ton travail : push et pull » (définition de remote), leçon `branches` (`main..branche`, 07-les-branches/branches/lecon.mdx:71) : tous présents.
- Mini-exercices : une seule réponse défendable chacun ; le second fait écrire les commandes, et la solution suit le relevé (MINI2).
- Aucun `--force` (règle 24), aucun `rm -r`, aucun secret, comptes fictifs de la règle 22. Docs de GitHub en anglais uniquement (règle 18), docs de Git versionnées 2.53.0 (règle 17).
- Licences : doc de GitHub (CC BY 4.0) paraphrasée ; Pro Git (CC BY-NC-SA 3.0) cité en deux courts extraits (« This branch is 5 commits behind progit:master », « dépôt en amont ») ; doc de Git (GPL-2.0) paraphrasée ; schéma original.

## Faits non vérifiés

- Ce que fait **Update branch** quand le `main` du fork a des commits à lui, **sans** conflit (merge commit créé par GitHub ?) : non documenté dans la page « Syncing a fork ». Déduit de la référence de l'API (409, `merge_type`), sans aucun essai sur GitHub (règle 19).
- Le bouton *discard* proposé en cas de conflit : vu seulement dans un résultat de recherche (changelog de GitHub), page non lue avec `lire_page.py`.
- Texte exact des lignes `hint:` de `advice.diverging` avec Git 2.53 ; aucun relevé sous Ubuntu 26.04.
- Libellé actuel du message « This branch is N commits behind » sur la page d'un fork (Pro Git seulement ; la leçon le signale).
- « GitHub ne la met jamais à jour tout seul », en décembre 2026 : Pro Git seulement. Aucune page de GitHub lue ne parle d'une mise à jour automatique.
