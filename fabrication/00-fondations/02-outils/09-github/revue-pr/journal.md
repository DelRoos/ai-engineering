# Journal de fabrication — `0.2/revue-pr`

## Recherche — 2026-12-26

### Décisions
- Recherches lancées : « docs.github.com reviewing proposed changes in a pull request Files changed comment on a line », « docs.github.com about pull request merges squash and merge rebase and merge », « relire une pull request GitHub revue de code approuver demander des modifications », « docs.github.com incorporating feedback in your pull request "Commit suggestion" », « docs.github.com merging a pull request "Delete branch" "Confirm merge" », « docs.github.com pull-requests concepts giving reviews respectful feedback code review », « docs.github.com "Delete branch" after pull request merged restore deleted branch "Restore branch" ».
- La doc de GitHub a été réorganisée (`/pull-requests/how-tos/…`, `/reference/…`, `/concepts/…`) : je cite les URL actuelles en anglais, toutes lues avec `lire_page.py` le 26 décembre 2026 (règle commune 18). Licence CC BY 4.0 : fichier LICENSE du dépôt `github/docs`, déjà dans le cache (lu le 25 décembre 2026, « Attribution 4.0 International »).
- Pages retenues : « About pull requests » (onglets, pourquoi relire), « Pull request reviews » (qui peut relire, les trois décisions), « Reviewing proposed changes in a pull request » (procédure, commentaires en attente, Viewed, Request changes informatif, pas d'auto-approbation), « Quickstart for reviewing pull requests » (suggestion en un clic, Submit review), « Commenting on a pull request » (Comment contre Start a review, notifications, Resolve conversation), « Incorporating feedback » (Commit suggestion, co-auteur, redemander une relecture), « Pull request merges » (les trois méthodes), « Merging a pull request » (boutons, confirmation, message, Delete branch facultatif, fast-forward pour squash et rebase, fermer une PR), « Deleting and restoring branches in a pull request », « Giving reviews ».
- Pro Git fr, 6.2 « Contribution à un projet » (CC BY-NC-SA 3.0, paraphrasé seulement) : répondre en poussant sur la même branche, notification du propriétaire, équivalence Files changed / `git diff master...<branche>`.
- Ton de la revue (règle commune 26) : Google Engineering Practices, « How to write code review comments », lu en Markdown brut sur `raw.githubusercontent.com` (la page `google.github.io` a dépassé le délai). Licence CC BY 3.0 vérifiée dans le fichier LICENSE du dépôt (« Attribution 3.0 Unported »), lu le 26 décembre 2026.

### Écarté
- Pages `docs.github.com/fr/…` (traduction automatique, règle 18) et pages Enterprise Server (versions différentes de github.com).
- Copilot (revue automatique, Copilot Chat) : hors étape 0 (pas d'assistant de code IA, AGENTS.md § 6).
- Codespaces, merge queue, rulesets, CODEOWNERS, stacked PRs : hors niveau.
- « Allowing changes to a pull request branch created from a fork » : Koffi n'a pas besoin de pousser sur la branche d'Aïcha dans le scénario.
- `google.github.io/eng-practices/…` : injoignable (délai dépassé) ; remplacé par la même page en Markdown sur GitHub.
- « Managing the automatic deletion of branches » : pas lu (404 sur l'URL tentée) ; la leçon n'en parle pas.

### Doutes
- Deux pages de la doc ne nomment pas le bouton d'envoi pareil : « Review changes » puis « Submit review » (procédure) ; « Submit review » seul (démarrage rapide, Commenting). La leçon donne les deux noms, avec leur page.
- Supprimer la branche d'une PR venue d'un fork : la doc dit « If you have write access in a repository » sans préciser quel dépôt. La leçon dit seulement qu'il faut l'accès en écriture, et qu'Aïcha a ce droit sur son fork (déduction sûre). Elle ne dit rien de ce que Koffi peut faire.

## Plan — 2026-12-26

### Décisions
- Ordre : le problème (la PR d'Aïcha attend, Koffi voit un oubli), pourquoi relire, analogie de la lettre officielle relue par la secrétaire, les onglets, commenter, suggérer, envoyer (trois décisions), schéma, exemple 1 (la relecture de Koffi), répondre, exemple 2 (Aïcha met la PR à jour), fusionner (trois méthodes), exemple 3 (trois historiques), supprimer la branche, bienveillance, 2 erreurs, note d'entraînement seule, 2 mini-exercices.
- Fil rouge : la PR `page-points-de-vente` ouverte par Aïcha depuis son fork (périmètre 9.5), relue et fusionnée par Koffi (9.6). Deux remarques différentes à dessein : une suggestion (Koffi connaît la ligne exacte, f22) et une question (il a un doute), pour montrer quand suggérer.
- Les trois décisions sont résumées dans un tableau ; « Request changes » est présenté comme un signal (f20), donc attendre est une règle d'équipe.
- Le piège central de « répondre » : **Commit suggestion** crée un commit sur GitHub (f24) ; d'où `git pull` avant de travailler en local (exemple 2) et l'erreur 1 (push refusé).
- Termes nouveaux en gras : **code review** (A, déjà au glossaire) et **squash** (A, proposé). Les libellés d'interface sont en gras, comme le demande la règle commune 21 : ce ne sont pas des termes du glossaire.

### Écarté
- `git merge --squash` en local : non enseigné, inutile pour Awa ; la fusion par squash se fait sur GitHub. Je ne l'ai utilisé que pour reproduire le relevé.
- Montrer le message de merge commit par défaut de GitHub : aucune page lue ne le donne. Koffi tape son propre message (f45 : « type a commit message, or accept the default message »).
- Inviter Aïcha comme collaboratrice : déjà dans 9.3 ; inutile ici (fork).

### Doutes
- Nom de la branche (`page-points-de-vente`) et du dossier d'Aïcha (`~/site-karite`) : choisis sans voir la leçon 9.5, écrite en même temps. L'intégrateur devra peut-être les aligner.

## Rédaction — 2026-12-26

### Décisions
- Relevés réels le 26 décembre 2026, vers 13 h (heure de Lomé), avec **Git 2.54.0** (`git --version`) sous macOS, dans un pseudo-terminal (`script -q /dev/null bash tout.sh < /dev/null`), `LANG=C LC_ALL=C TZ=Africa/Lome`, couleurs coupées et sans pager (fichier de configuration propre au relevé, `GIT_CONFIG_GLOBAL`). Identités réglées en local (`git config` sans `--global`) : Koffi Mensah <koffi@example.com>, Aïcha Diallo <aicha@example.com>.
- « GitHub » joué par des dépôts nus locaux (règle 20) : `github/koffi-kara-exemple/site-karite.git` et le fork `github/aicha-kara-exemple/site-karite.git` (`git clone --bare`). Les clones utilisent les vraies URL `git@github.com:…` avec un faux `ssh` (`GIT_SSH_COMMAND` vers le script `fakessh`, idée de la leçon 9.3) qui lance `git-upload-pack`/`git-receive-pack` sur le dépôt nu local : aucune connexion. Git affiche donc lui-même `To github.com:aicha-kara-exemple/site-karite.git` et `From github.com:…` (constaté : Git retire le `git@`). Aucun chemin à remplacer dans les lignes montrées.
- Ce qui se passe sur GitHub est simulé et jamais montré comme une sortie de GitHub : **Commit suggestion** = un commit poussé depuis un autre clone du fork ; les trois fusions = reproduites avec Git sur trois copies du dépôt de Koffi (`git merge --no-ff`, `git merge --squash` puis commit, `git rebase` puis fast-forward), puis `git pull -q` et `git log --oneline --graph -6` dans une copie du clone de Koffi. La leçon le dit (« Pour ce relevé, chaque méthode a été reproduite avec Git »). Koffi a fait un commit sur `main` pendant la relecture, pour que le merge commit et les nouveaux hash du rebase soient réels.
- Transcriptions dans `audits/releves/releve-complet.txt` (chemins du dossier temporaire remplacés par `/home/awa`), scripts dans `audits/releves/scripts/` (`<dossier-temporaire>`). Lignes de progression (`\r`) réduites à leur dernier état.
- Exemple 2 et erreur 1 : extraits annoncés comme tels (`…` à la place des lignes de transfert). La ligne `remote: Total 3…` du `git pull` vient du dépôt local ; je ne la montre pas et la leçon dit que GitHub peut ajouter des lignes `remote:` (règle 20).
- Erreur 1, après la note de cohérence de l'intégrateur (alignement sur 9.3) : relevé complété le même jour (`err1-suite.sh`, `err1-fin.sh`, sur une copie du « GitHub » où la branche du fork est remise sur `1f489c6`). `git pull` seul : `fatal: Need to specify how to reconcile divergent branches.` ; `git pull --no-rebase` : `CONFLICT (content): Merge conflict in points-de-vente.md` (les deux lignes modifiées se touchent) ; contenu final écrit, `git diff --check`, `git add`, `git commit` (message de fusion par défaut gardé), `git push` réussi. La leçon reprend le choix de 9.3 (`git pull --no-rebase`) avec renvoi, et renvoie à la leçon « Résoudre un conflit ». Je ne montre pas tout ce relevé (longueur) : seulement la ligne `fatal:` dans la prose.
- Exemple 1 : le commentaire de Koffi est écrit en prose, et la ligne du bloc `suggestion` dans un bloc `text`. J'avais d'abord imbriqué un bloc ```` ```suggestion ```` dans un bloc à quatre accents graves : `contenu.py` le lisait comme un bloc sans langage. J'ai corrigé la leçon, pas l'outil.
- `git diff main...page-points-de-vente` : Pro Git écrit `git diff master…<branche>` (avec un caractère « … » typographique) ; j'ai relevé la commande avec trois points dans le clone d'Aïcha. Seules les lignes `+` sont montrées, annoncées comme extrait.
- Transparence (règle 11 de `commun.md`) : j'ai ouvert `outils/contenu.py` pour comprendre le bloquant `code-sans-langage` (il apparie les lignes ```` ``` ```` deux par deux, d'où l'échec avec un bloc imbriqué) et j'ai importé `nb_mots`, `sans_code` et `phrases` pour repérer les phrases longues. Conclusion : la première version faisait 2 095 mots (bloquant) ; j'ai resserré des phrases et retiré des redites, sans style télégraphique. Mesure finale (formule de `verifier_notion` de `contenu.py`, reproduite) : 1 990 mots, tout près de la limite ; `contenu.py` : 0 bloquant, 0 alerte. Toute correction future qui ajoute du texte devra en retirer ailleurs.
- Alertes `fait-sans-renvoi` de `sources.py` (8) : dates de mes relevés (« sortie relevée le 26 décembre 2026 »), date de l'interface (règle 21) et prix inventés du fil rouge (2 000 et 2 500 FCFA, mini-exercice 1). Aucune source externe possible.
- `tableau_faits.py` : 21 « termes hors glossaire ». Ce sont les libellés d'interface en gras (règle 21 : **Files changed**, **Submit review**, **Squash and merge**…) et **squash**. Seul **squash** est un terme : il est dans « Glossaire proposé ».

### Écarté
- Montrer tout le relevé de l'erreur 1 (pull, conflit, résolution) : trop long pour la limite de 2 000 mots ; la leçon renvoie à 9.3 et à la leçon sur les conflits.
- Une ligne de commentaire plus longue dans l'exemple 1 : raccourcie pour les phrases de 20 mots.

### Doutes
- Le bloc `suggestion` : la page web dit d'éditer « the text within the suggestion block » (f9) et la section Codespaces dit que les lignes choisies y sont copiées. Je n'ai pas vu l'interface : la leçon dit seulement que Koffi « change la ligne » dans le bloc.
- Messages et lignes `hint:` relevés avec Git 2.54 ; avec Git 2.53 (Ubuntu 26.04), ils peuvent légèrement changer (le cadre du chapitre le dira, règle 6).
- Les noms de boutons suivent la doc de décembre 2026 ; GitHub peut les changer.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Elle sert à attraper les bugs et les problèmes tôt… » | f1 |
| « Toute personne qui a l'accès en lecture au dépôt peut relire et commenter » | f5 |
| « Les échanges restent dans l'historique de la pull request… » | f53 |
| Tableau des onglets (Conversation, Commits, Files changed) | f3, f4, f2 |
| « Coche **Viewed** sur un fichier relu : il se replie » | f14 (« Pour relire, ouvre Files changed » : f6) |
| « Passe la souris sur une ligne… icône bleue… Maj + clic sur la dernière » | f7, f8 |
| « Le bouton **Comment** envoie… **Start a review**… **Add review comment**… Regrouper évite d'envoyer une notification par remarque » | f12, f10, f13 |
| « Jusqu'à l'envoi, ces commentaires sont en attente… » | f11 |
| « Propose alors une suggestion : l'auteure pourra l'appliquer en un clic… bloc `suggestion` » | f22, f9 (renvoi gh-quickstart-review : citation « click to insert a suggestion block, then edit the code inside it ») |
| « elle clique sur **Commit suggestion**. GitHub crée alors un commit sur la branche… co-auteur » | f23, f24, f25 |
| « Ce commit est fait sur GitHub, pas sur le PC de l'auteure » | déduction de f24 (commit sur la branche de la PR, sur GitHub) |
| « Quand tu as tout relu, clique sur **Submit review** » | f16 |
| « Une autre page… appelle encore ce bouton **Review changes** » | f15 |
| Tableau des trois décisions | f17, f18, f19 |
| « **Request changes** est seulement un signal… règle qui l'exige » | f20 |
| « Le dépôt de Koffi n'a pas de telle règle… règle d'équipe » | fil rouge (choix de la leçon) |
| « l'auteur d'une pull request ne peut pas l'approuver lui-même » | f21 |
| « Pro Git note que c'est le même qu'avec `git diff main...page-points-de-vente` » | f55 |
| « Elle pousse ses corrections sur la même branche… Koffi est de nouveau prévenu… » | f29, f30, f31 |
| « Une remarque traitée se ferme avec **Resolve conversation**. L'auteure… a ce droit » | f27, f28 |
| « Après de gros changements, elle peut aussi redemander une relecture » | f26 |
| « Le `git pull` fait un fast-forward » | relevé du 26 décembre 2026 (`Fast-forward`) |
| « Fusionner demande les droits d'écriture sur le dépôt » | f34 |
| « En bas de la pull request… **Merge pull request**… menu déroulant… **Confirm merge**… message » | f41, f42, f43, f45 |
| « **Merge commit.** Tous les commits… avec un merge commit. GitHub utilise `--no-ff` » | f33, f32 |
| « Un **squash**… en un seul… contrepartie… un seul changement logique… branches courtes » | f35, f37, f36, f40 |
| « **Rebase and merge.** Chaque commit est ajouté un par un… toujours de nouveaux hash » | f38, f39 |
| « Ces deux dernières méthodes avancent `main` en fast-forward » | f49 |
| Exemple 3, les trois historiques et leur commentaire | relevé du 26 décembre 2026 (fusions reproduites avec Git, dit dans la leçon) |
| « Supprimer la branche après la fusion est facultatif… en ordre » | f44 |
| « **Delete branch** apparaît en bas d'une pull request fusionnée ou fermée. Il faut l'accès en écriture. **Restore branch**… » | f47, f48 |
| « La branche vit dans le fork d'Aïcha, où elle a ce droit » | déduction (Aïcha possède son fork) |
| « `git push origin --delete`, vu dans la leçon sur les branches distantes » | périmètre de 9.4 (règles communes) |
| « Une relecture parle du code, jamais de la personne. Explique pourquoi… Dis aussi ce qui est bien fait » | f50, f51, f52 (renvoi google-review-comments) |
| Erreur 1, sortie du push refusé | relevé du 26 décembre 2026 |
| Erreur 1, « Un `git pull` seul s'arrête ici sur `fatal: Need to specify…` » ; conflit ; `git pull --no-rebase` | relevé du 26 décembre 2026 ; choix de la leçon 9.3 (note de l'intégrateur) |
| Erreur 2, « pousse tes corrections sur la branche… elle se met à jour » | f29 |
| Erreur 2, « Ferme la pull request en trop, sans la fusionner » | f46 |
| Note, « Tu ne pourras pas l'approuver, car tu en es l'auteure » | f21 |
| Mini-exercice 2, `git pull` pas obligatoire si rien n'a changé sur GitHub | déduction de l'exemple 2 et de l'erreur 1 |
| Toutes les sorties `text` | relevé du 26 décembre 2026 (Git 2.54.0), `audits/releves/releve-complet.txt` |

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| squash (le) | A | — | Réunir plusieurs commits en un seul ; sur GitHub, « Squash and merge » réunit les commits d'une pull request en un seul commit sur la branche de base | « skouach » | 0.2 |

## Corrections (relecture 1) — 2026-12-26

Version d'avant copiée dans `brouillons/v1.mdx` (et le schéma dans `brouillons/v1-schema.svg`). Rapport : `audits/relecture-1-expert.md`. Décisions de l'intégrateur appliquées (règle 21 corrigée, majeurs 5 et 6, mineur `pull.rebase`, page « Files changed », longueur).

### Relevés refaits
- Nouveau lancement complet le 26 décembre 2026 vers 13 h 45 (Git 2.54.0, pseudo-terminal, `LANG=C`, `TZ=Africa/Lome`, faux `ssh` local), script `audits/releves/scripts/tout2.sh`. Transcription : `audits/releves/releve-complet.txt` ; l'ancienne est gardée dans `releve-v1.txt`. Toutes les lignes des blocs `text` de la leçon ont été retrouvées dans la nouvelle transcription (petit script de comparaison).
- Dépôt de départ aligné sur 9.3 et 9.5 (`fork-pr/lecon.mdx` lue) : commits « Site de la coopérative de Kara », « Ajout du catalogue », « Horaires du marché » ; page `points-de-vente.md` créée avec les mêmes `echo` que 9.5, branche `page-points-de-vente`, dossier `~/site-karite`.
- Messages à l'impératif (majeur 6) : « Ajoute la page des points de vente » (comme 9.5), « Ajoute les horaires de la boutique de Lomé », « Corrige l'ouverture du marché : 6 h », « Ajoute le savon au catalogue » (commit de Koffi sur `main`, au lieu du prix du savon, car le catalogue de 9.3 n'a que le beurre), « Fusionne la page des points de vente ». Les messages de 9.3 (« Ajout du catalogue », « Horaires du marché ») restent tels quels dans les graphes : ce sont ceux de l'historique hérité.
- Erreur 1 rejouée dans le même lancement (refus `(fetch first)`, `fatal: Need to specify…`, conflit, résolution, push).
- Suppression locale après squash (majeur 5) : `git push origin --delete page-points-de-vente`, `git switch main`, `git status`, `git branch -d` refuse (`error: the branch 'page-points-de-vente' is not fully merged`). Vérifié aussi (non montré) après avoir mis le `main` d'Aïcha au niveau du `main` fusionné par squash : `-d` refuse encore. Puis `git branch -D` : `Deleted branch page-points-de-vente (was 732cdae).`

### Changements (rapport de l'expert)
- [majeur 1] Envoi de la relecture : « Une page de la doc nomme ce premier bouton « Review changes » » ; « choisis une décision, puis clique de nouveau sur « Submit review » pour l'envoyer » (f64, Commenting) ; « Sans ce dernier clic, tes commentaires restent en attente » ; exemple 1 : « Puis il clique de nouveau sur « Submit review » ».
- [majeur 2] « Commit suggestion » : message de commit puis « Commit changes » (f58), condition d'accès en écriture (f57) et déduction « Aïcha l'a sur son fork, où vit la branche » (sans renvoi) ; exemple 2 : « Aïcha a déjà appliqué la suggestion, avec le message « Ajoute les horaires de la boutique de Lomé » ».
- [majeur 3] Phrase « Ces deux dernières méthodes avancent `main` en fast-forward » supprimée (décision de l'intégrateur). f49 reste dans `sources.yaml`, non utilisé.
- [majeur 4] `git push origin --delete page-points-de-vente`.
- [majeur 5] Nouveau paragraphe sous « Supprimer la branche » avec la sortie relevée (`not fully merged`), la raison (« `main` n'en reçoit qu'une copie réunie »), l'ordre sûr (vérifier la fusion sur GitHub, `git status`, `git branch -D`) et ce qui est effacé (règle 12 : seule l'étiquette locale). Le pourquoi des branches courtes est ajouté au squash (f62). Je n'écris pas le libellé « Merged » : aucune page lue ne le donne.
- [majeur 6] Voir « Relevés refaits ». Mini-exercice 2 : « Ajoute le prix du savon aux recettes ».
- [majeur 7] Mini-exercice 1, cas c) : « Tu n'as pas fini de vérifier les horaires, mais tu veux déjà demander si un tableau serait plus lisible. » ; solution : « une question, sans approuver ni bloquer, car ta vérification n'est pas finie ».
- [mineur] « Comment » à double sens : « La décision « Comment » porte le même nom que le bouton du commentaire isolé : ne les confonds pas. » ; consigne du mini-exercice 1 : « choisis la décision ».
- [mineur] Plusieurs lignes : « puis sur son icône bleue » (f59).
- [mineur] Onglet « Checks » ajouté au tableau, avec renvoi au chapitre 10 (f60).
- [mineur] « up to date » : « ne regarde que ce que son PC sait déjà du fork (leçon sur les branches distantes) ».
- [mineur] Boutons de fusion : les trois choix (« Create a merge commit », « Squash and merge », « Rebase and merge ») et les trois confirmations ; « Si GitHub le demande » gardé (f45).
- [mineur] Rebase de commits partagés : « Recopier ces commits déjà poussés est sans danger ici : la branche d'Aïcha, terminée, sera supprimée. »
- [mineur] Message du squash : « GitHub propose un message modifiable, Koffi y met le titre de la pull request » (f61, f66).
- [mineur] « Une relecture parle du code, pas de la personne » (f65 : la règle n'est pas absolue chez Google).
- [mineur] Erreur 1 : la sortie s'arrête après la ligne `error:` (plus de phrase coupée) ; « Sans le réglage `pull.rebase` de cette leçon, un `git pull` seul s'arrête ici… » (décision de l'intégrateur : après `git config --global pull.rebase false`, un simple `git pull` fusionne) ; ordre : conflit, `git add`, `git commit` et enfin `git push`.
- [mineur] « Cette phrase vise la ligne… » (mini-exercice 1).
- [mineur] Vocabulaire : définition de **code review** reprise du glossaire ; définition de **squash** élargie (Vocabulaire et « Glossaire proposé »), sans « squash and merge » comme synonyme.
- [mineur] f56 ajouté (bloc de suggestion, démarrage rapide) pour la phrase « Tu y modifies la ligne… ».
- [mineur] Schéma, étape 4 : « 4. Aïcha : nouveaux commits » / « « Commit suggestion » ou git push », dans le SVG, `<desc>` et le texte alternatif. Rendu vérifié à 360 px (`rsvg-convert`).
- [mineur] Renvoi Google : page affichée par GitHub (`github.com/google/eng-practices/blob/master/review/reviewer/comments.md`), lue avec `lire_page.py` le 26 décembre 2026 ; citations f50 à f52 reprises sur ce texte.

### Règle 21 corrigée
- Libellés de l'interface en anglais, entre « », sans gras, dans la leçon (prose, tableaux, mini-exercices, « À retenir ») et dans le SVG. Le gras ne reste que sur **code review** et **squash** (glossaire) et sur les mots « Symptôme / Cause / Correction » de l'encadré. Les têtes de puces « Merge commit », « Squash », « Rebase » ne sont plus en gras. `tableau_faits.py` : 1 terme hors glossaire (**squash**, proposé).

### Nouvelle page « Files changed »
- Changelog lu avec `lire_page.py` le 26 décembre 2026 : « Improved pull request "Files changed" page on by default » (22 janvier 2026). Il dit que la nouvelle page devient l'affichage par défaut et que l'ancienne reste disponible (f63), et que les commentaires en attente s'affichent dans le panneau d'envoi. Il ne donne aucun nom de bouton. La leçon ajoute donc une phrase : nouvelle page par défaut depuis janvier 2026, un bouton peut porter un autre nom. Les libellés restent ceux des pages de doc lues.
- Doute gardé : les noms exacts des boutons dans la nouvelle page (par exemple pour un commentaire isolé) ne sont prouvés par aucune page lue.

### Longueur
- Ajouts financés par les coupes de l'expert (phrase du fast-forward, « La branche… compte trois commits », « Une code review suit le même chemin », « Un merge commit marcherait… ») et par d'autres phrases resserrées.
- Retirés pour tenir sous 2 000 mots : la Note « Pour t'entraîner seule » et l'erreur 2 (« Deux pull requests pour la même page »). Le message de l'erreur 2 (« pousse sur la même branche, pas de nouvelle PR ») reste dans « Répondre à une relecture », l'exemple 2, le mini-exercice 2 et « À retenir ». f46 (fermer une PR) n'est plus utilisé.
- Mesure (formule de `verifier_notion`) : 1 985 mots. Contrôles : `contenu.py --lecon 0.2 revue-pr --executer` 0 bloquant, 0 alerte ; `sources.py` 0 bloquant, 8 alertes (dates de relevé, date de l'interface, prix inventés) ; `tableau_faits.py` 32 renvois, 1 terme hors glossaire (**squash**), 0 sortie sans date.

### Refusé
- Aucune correction refusée.

## Corrections (relecture élève) — 2026-12-26

Version d'avant copiée dans `brouillons/v2.mdx`. Rapport : `../relecture-eleve-chapitre-9.md` (points 8, 9, 10, 11 et 18).

### Relevé complémentaire
- Script `audits/releves/scripts/suppr.sh`, lancé le 26 décembre 2026 (Git 2.54.0, pseudo-terminal, faux `ssh` local), transcription ajoutée à la fin de `audits/releves/releve-complet.txt`. L'état de départ est reconstruit à partir de la fin de `tout2.sh` (non montré) : branche locale `page-points-de-vente` remise sur `732cdae` avec son suivi, `main` d'Aïcha remis sur `origin/main`, branche du fork recréée. « Delete branch » de GitHub est simulé en supprimant la branche dans le dépôt nu du fork.
- Cas C (point 9) : `git branch -D` depuis la branche courante → `error: cannot delete branch 'page-points-de-vente' used by worktree at '…'`.
- Cas A (point 10) : branche supprimée sur GitHub, sans `fetch`, `git switch main` puis `git branch -d` → `warning: deleting branch 'page-points-de-vente' that has been merged to 'refs/remotes/origin/page-points-de-vente', but not yet merged to HEAD` puis `Deleted branch page-points-de-vente (was 732cdae).`
- Cas B (voie retenue) : `git switch main`, `git fetch --prune` (` - [deleted]         (none)     -> origin/page-points-de-vente`), `git branch -d` → `not fully merged`, `git status`, `git branch -D` → `Deleted branch`.

### Changements
- [gênant 8] Fusion en liste numérotée, d'après f41 à f43 et f67 (nouveau fait, « clicking the merge dropdown menu, selecting Squash and merge, and then clicking Squash and merge ») : bouton « Merge pull request », menu déroulant de ce bouton, « Squash and merge » ou « Rebase and merge », message, puis « Confirm … ». « Seules les méthodes autorisées par le dépôt apparaissent » (f41). Je n'ai pas décrit l'aspect du menu (flèche, place) : aucune page lue ne le dit.
- [gênant 9] `git switch main` avant toute suppression locale, avec la raison (Git refuse d'effacer la branche courante, relevé cas C).
- [gênant 10] Paragraphe réécrit pour rester vrai dans les deux cas : `git switch main`, `git fetch --prune` (leçon 9.4), `git branch -d` qui refuse (sortie relevée, cas B) ; une phrase dit que sans `git fetch --prune`, `-d` peut effacer la branche avec un `warning`, car `origin/page-points-de-vente` contient encore les commits (cas A).
- [mineur 11] Exemple 3 : « Les commits du bas (« Ajout du catalogue »…) sont l'ancien historique du dépôt. » Mini-exercice 2 : « Nouvelle situation : » et branche renommée `page-tarifs` (fichier `tarifs.md`, message « Ajoute le prix du savon aux tarifs »), car `page-recettes` est fusionnée en 9.4.
- [mineur 18] Icône de suggestion : « dans la barre d'outils du champ de commentaire » (f56, « In the comment toolbar ») ; « Submit review » : « Une page de la doc place ce premier bouton au-dessus du code modifié, sous le nom « Review changes » » (f15, « Above the changed code, click Review changes »). Je ne décris pas l'aspect de l'icône : la doc lue ne le donne pas (le nom de l'icône est absent du texte des pages).

### Coupes pour rester sous 2 000 mots
- Retirés : la phrase « Les échanges restent visibles dans la pull request, pour toute l'équipe » (source `gh-giving-reviews` et f53 retirées de `sources.yaml`, plus citées) ; `git push origin --delete page-points-de-vente` (la voie « Delete branch » suffit, `git fetch --prune` prend le relais) ; « Tu connais le diff depuis la leçon sur `git diff` » ; « Ce commit est fait sur GitHub, pas sur le PC de l'auteure » (redit dans « Répondre ») ; le second exemple de commentaire poli (renvoi à celui de l'exemple 1) ; « Le `git pull` n'est pas obligatoire ici… » ; « Tu peux même en faire une suggestion » ; phrases resserrées (intro, squash, rebase, règle d'équipe).
- Mesure (formule de `verifier_notion`) : 1 980 mots, après avoir raccourci quatre phrases de plus de 20 mots (résumé de Koffi, « up to date », menu de fusion, message du squash). Contrôles : `contenu.py --lecon 0.2 revue-pr --executer` 0 bloquant, 0 alerte ; `sources.py` 0 bloquant, 8 alertes (dates de relevé, date de l'interface, prix inventés) ; `tableau_faits.py` 32 renvois, 0 terme hors glossaire, 0 sortie sans date.

### Refusé
- Aucun.
