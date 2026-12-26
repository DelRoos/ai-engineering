# Relecture expert (étape 8) — `0.2/revue-pr` — 26 décembre 2026

Relecteur : sous-agent `relecteur-expert`, sans le contexte de la rédaction.
Pages ouvertes (texte exact gardé dans `fabrication/pages/`, toutes lues le 26 décembre 2026) :
ce8039e4155a3f90 (Reviewing proposed changes), a3becc94edbb2de8 (Quickstart for reviewing),
1d57dd3512e1acc7 (Commenting on a pull request), 2c272c54902c8081 (Incorporating feedback),
05d05eb48e7d7033 (Pull request merges), 3703eb704eda9cf3 (Merging a pull request),
0f84bb0a6a8170dc (Deleting and restoring branches), 4ab23e9f8af42c5e (About pull requests),
271cf86e422fd858 (Pull request reviews), c5ad7085382edc38 (Giving reviews),
781b065ab4a14cde (Pro Git, Contribution à un projet), 365994b34fac1257 et 44ab0984cca2f948
(Google eng-practices, page et LICENSE), et le LICENSE de `github/docs` (lu le 25 décembre 2026).
Recherches web du 26 décembre 2026 : changelog GitHub « Improved pull request files changed page on by
default » (22 janvier 2026, vu en résultat de recherche, non lu avec `lire_page.py`) ; suppression de
la branche d'un fork ; application d'une suggestion depuis un fork ; langue de l'interface de GitHub.

## Contrôles relancés par le relecteur

- `contenu.py --lecon 00-fondations/02-outils revue-pr` : 0 bloquant, 0 alerte. Sans `--lecon` : 16
  bloquants sur le front matter et les sections du cadre, normal pour une leçon isolée. Longueur
  recalculée avec la formule de `verifier_notion` : sous 2 000 mots, mais tout près (le journal dit
  1 990). **Toute correction ci-dessous qui ajoute du texte doit en retirer ailleurs** : des coupes
  sont proposées à la fin.
- `sources.py` : 0 bloquant, 8 alertes `fait-sans-renvoi` (dates de relevé, date de l'interface, prix
  inventés du mini-exercice 1) : rien à corriger.
- Relevés : sorties de la leçon comparées ligne à ligne à `audits/releves/releve-complet.txt` et aux
  scripts : identiques, coupes annoncées (`…`, « extrait »). Aucun chemin réel (`/Users`,
  `/private`, `/tmp`) dans le dossier. Faux `ssh` et dépôts nus : aucune action sur GitHub (règles 19
  et 20 respectées). Les trois fusions sont reproduites avec Git (`merge --no-ff`, `merge --squash`
  puis commit, `rebase` puis `--ff-only`), et la leçon le dit (ligne 154) : elle ne fait pas croire que
  c'est ce que GitHub exécute.
- Rejoués par le relecteur avec Git 2.54.0 (scratchpad, dépôts nus) : `git push origin --delete` sans
  nom de branche ; suppression locale d'une branche après une fusion par squash (voir les majeurs).
- Reprise de texte : aucune suite de 7 mots identique à Pro Git ; les docs de GitHub et de Google
  (en anglais) sont paraphrasées, avec de très courts libellés d'interface seulement.
- Schéma rendu à 360 px avec `rsvg-convert` : lisible, rien ne déborde, numéros et noms d'accord
  avec le texte alternatif (une réserve mineure sur l'étape 4).

## Bloquant

Aucun.

## Important (majeur)

- [majeur] lecon.mdx:41 et 72 — **L'envoi de la relecture est incomplet, et les deux noms du bouton
  sont mal expliqués.**
  Texte actuel (41) : « Quand tu as tout relu, clique sur **Submit review**[^gh-quickstart-review].
  Une autre page de la documentation appelle encore ce bouton **Review changes**[^gh-reviewing].
  Écris un court résumé, puis choisis une décision[^gh-reviewing] : » ; (72) « Enfin, il clique sur
  **Submit review**. Son résumé : … Il choisit **Request changes**, car une information manque. »
  Il manque le dernier geste : après le choix de la décision, il faut cliquer **de nouveau** sur
  **Submit review**. Sans ce clic, la relecture reste en attente et Aïcha ne voit rien (les
  commentaires « pending » ne sont visibles que de leur auteur, ligne 31). Et **Review changes**
  n'est pas un autre nom du bouton d'envoi : c'est le bouton qui **ouvre** le panneau dans la page de
  procédure, l'envoi y restant **Submit review**.
  Preuves : ce8039e4155a3f90.txt, « Submitting your review » : « Above the changed code, click Review
  changes. / Type a comment summarizing… / Select the type of review… / Click Submit review. » ;
  a3becc94edbb2de8.txt : « Click Submit review. / Add a summary comment. / Select a decision, then click
  Submit review: » ; 1d57dd3512e1acc7.txt : « click Submit review, leave a summary of your review, and
  click Submit review. » Recherche web du 26 décembre 2026 : le changelog GitHub du 22 janvier 2026
  annonce la nouvelle page **Files changed** par défaut, l'ancienne restant disponible. Les deux noms
  correspondent donc sans doute aux deux présentations, mais seul le texte des docs est prouvé.
  Correction proposée (41, même longueur à peu près) : « Quand tu as tout relu, clique sur **Submit
  review** en haut de **Files changed**[^gh-quickstart-review] (dans une page de la doc, ce premier
  bouton s'appelle **Review changes**[^gh-reviewing]). Écris un court résumé, choisis une décision,
  puis clique de nouveau sur **Submit review** pour l'envoyer[^gh-reviewing] : ». Ligne 72 : ajouter
  « puis clique de nouveau sur **Submit review** » après « Il choisit **Request changes** ». Ligne 31,
  le schéma (étape 3) et le texte alternatif restent justes.

- [majeur] lecon.mdx:37, 80 et 86 — **Commit suggestion : la fin du geste et la condition manquent.**
  Texte actuel (37) : « Si elle est d'accord, elle clique sur **Commit suggestion**. GitHub crée alors
  un commit sur la branche de la pull request, et le relecteur en devient co-auteur[^gh-feedback]. »
  La doc donne deux étapes de plus : écrire un message de commit, puis cliquer sur **Commit
  changes**. Le message « Horaires de la boutique de Lomé » de l'exemple 2 (ligne 134) sort donc de
  nulle part pour Awa. La doc pose aussi une condition : avoir l'accès en écriture au dépôt.
  Preuve : 2c272c54902c8081.txt : « You can apply these suggested changes directly in a pull request
  if you have write access to the repository. » ; « To apply the change in its own commit, click Commit
  suggestion. / … / In the commit message field, type a short, meaningful commit message… / Click
  Commit changes. »
  Correction proposée (37) : « Si elle est d'accord, elle clique sur **Commit suggestion**, écrit un
  message de commit, puis clique sur **Commit changes**. Il faut pour cela l'accès en écriture à la
  branche : Aïcha l'a, c'est son fork. GitHub crée alors un commit… » (« Aïcha l'a, c'est son fork » est
  une déduction, sans renvoi ; voir « Faits non vérifiés »). Exemple 2, ligne 86 : « Aïcha a déjà
  cliqué sur **Commit suggestion** (message : « … ») ».

- [majeur] lecon.mdx:150 — **« fast-forward » employé contre sa définition et contre l'exemple 3.**
  Texte actuel : « Ces deux dernières méthodes avancent `main` en fast-forward[^gh-merging]. »
  La phrase reprend bien la doc (f49). Mais pour Awa, le fast-forward est la fusion « sans créer de
  commit, car cette branche n'a pas bougé » (`docs/glossaire.md`, et leçon `fusionner` du
  chapitre 7). Or, dans l'exemple 3, `main` **a** bougé (« Prix du savon ») et le squash **crée** un
  commit (`11b4324`), comme le rebase en crée trois. Sans explication, la phrase contredit ce qu'elle a
  appris (défaut 16, mot à double sens). Le mécanisme réel : GitHub fabrique d'abord de nouveaux commits
  au bout de `main`, puis y avance `main`.
  Correction proposée : supprimer la phrase (−9 mots ; la phrase n'est pas nécessaire aux objectifs).
  Sinon : « Pour ces deux méthodes, GitHub écrit d'abord de nouveaux commits au bout de `main`, puis
  avance `main` jusqu'à eux, en fast-forward[^gh-merging]. Aucun merge commit n'est ajouté. »

- [majeur] lecon.mdx:197 — **Commande incomplète.**
  Texte actuel : « Elle peut aussi taper `git push origin --delete`, vu dans la leçon sur les branches
  distantes. »
  Preuve : rejoué avec Git 2.54.0 : `fatal: --delete doesn't make sense without any refs` (code 128).
  La leçon 9.4 écrit bien `git push origin --delete page-recettes` (branches-distantes/lecon.mdx:207).
  Correction : « `git push origin --delete page-points-de-vente` ».

- [majeur] lecon.mdx:147 et 195-197 — **Après un squash, la branche locale d'Aïcha n'est pas
  « fusionnée » pour Git : cas d'échec absent.** La leçon fait choisir le squash à Koffi (ligne 191),
  puis supprimer la branche… sur GitHub seulement. Aïcha garde `page-points-de-vente` sur son PC.
  Au chapitre 7, elle a appris que `git branch -d` refuse une branche « dont le travail n'est intégré
  nulle part », et de se méfier de `-D`. Après un squash (ou un rebase), `main` contient des
  **copies** de ses commits, pas ses commits : `git branch -d` refuse.
  Preuve : rejoué avec Git 2.54.0 (dépôt nu, branche de deux commits fusionnée par
  `merge --squash`, branche distante supprimée, `git pull` et `git fetch --prune` côté auteur) :
  `error: the branch 'feat' is not fully merged` puis `hint: If you are sure you want to delete it, run
  'git branch -D feat'`. La doc explique aussi pourquoi le squash « marche le mieux pour les branches
  courtes » (la leçon donne la règle sans le pourquoi, défaut 9) : 05d05eb48e7d7033.txt, « If you
  keep working on the same head branch after a squash merge, later pull requests can include commits
  that were already squashed into the base branch. This can make merge conflicts more likely… ».
  Correction proposée (ligne 197, deux ou trois phrases) : « Sur son PC, `git branch -d
  page-points-de-vente` refuse alors : `not fully merged`. C'est normal après un squash ou un rebase :
  `main` a des copies de ses commits, pas ses commits. Aïcha vérifie sur GitHub que la pull request
  est fusionnée (**Merged**), puis tape `git branch -D page-points-de-vente`. Elle ne continue pas sur
  cette branche[^gh-merges]. » Si le budget de mots ne le permet pas : le dire au journal et le
  confier à la leçon 9.7 `upstream` (où Aïcha met son `main` à jour), avec une phrase de renvoi ici.

- [majeur] lecon.mdx:134-135, 163-189 et relevés — **Messages de commit pas à l'impératif, et
  différents de la leçon 9.5.** La leçon 9.5 (`fork-pr/lecon.mdx:98`, 110, 150) crée la pull request
  avec le commit et le titre « Ajoute la page des points de vente ». Ici, le même commit s'appelle
  « Ajout de la page des points de vente », et les autres messages sont des groupes nominaux
  (« Horaires de la boutique de Lomé », « Ouverture du marché à 6 h », « Prix du savon : 850 FCFA »,
  « Fusion de la page des points de vente »). Le chapitre 7 (`messages-commit`, déjà enseigné selon
  `traces/contexte.md`) apprend un titre **à l'impératif**, et ses exemples suivent cette règle
  (07-les-branches.mdx:1412-1423, schéma ligne 2107). Awa lit deux leçons qui se suivent avec deux
  messages pour le même commit.
  Correction : reprendre les messages, puis **refaire les relevés** (les hash changent ; ne pas
  retoucher les sorties, défaut 11) : « Ajoute la page des points de vente », « Ajoute les horaires
  de la boutique de Lomé », « Corrige l'ouverture du marché : 6 h », « Corrige le prix du savon :
  850 FCFA », et pour le merge commit, par exemple « Fusionne la page des points de vente ». Ligne
  120 (`git commit -m "Ouverture du marché à 6 h"`) et la sortie de l'erreur 1 (ligne 205 et
  suivantes) aussi.

- [majeur] lecon.mdx:244 et 252 — **Mini-exercice 1, cas c) : deux réponses défendables** (défaut 18).
  Texte actuel : « c) Tout est juste, mais tu te demandes si un tableau serait plus lisible. » ;
  solution : « **Comment** : une idée, sans bloquer. »
  « Tout est juste » rend **Approve** défendable : la page est prête, et l'idée du tableau peut aller
  dans le résumé d'une relecture **Approve** (la doc dit qu'Approve « signals that the changes are
  ready to merge », 271cf86e422fd858.txt ; le résumé accompagne toute décision).
  Correction proposée : « c) Tu n'as pas encore vérifié les horaires avec la présidente, mais tu veux
  déjà demander si un tableau serait plus lisible. » Solution : « **Comment** : une question, sans
  approuver ni bloquer, car tu n'as pas fini de vérifier. »

## Mineur

- [mineur] lecon.mdx:31 et 45 — **Comment** désigne deux choses : le bouton qui envoie un commentaire
  isolé (ligne 31) et la décision de relecture (ligne 45, mini-exercice 1). Défaut 16. Correction :
  ligne 45, « **Comment** (la décision, pas le bouton de la ligne) | … », ou une demi-phrase sous le
  tableau.
- [mineur] lecon.mdx:29 — Plusieurs lignes : la doc ajoute qu'on clique ensuite sur l'icône bleue de la
  dernière ligne (ce8039e4155a3f90.txt : « You can then click the blue comment icon on the last line
  you want to comment on »). Correction : « …puis Maj + clic sur la dernière, et clique sur son icône
  bleue ».
- [mineur] lecon.mdx:17-23 — Le tableau des onglets omet **Checks**, qu'Awa verra (4ab23e9f8af42c5e.txt :
  « Checks shows the results of automated tests, builds, and other validations »). Le périmètre renvoie
  les vérifications au chapitre 10. Correction (facultative) : une ligne « **Checks** | Les
  vérifications automatiques (chapitre 10) ».
- [mineur] lecon.mdx:99-102 — `git switch` et `git status` affichent `Your branch is up to date with
  'origin/page-points-de-vente'`, puis `git pull` apporte un commit. Awa peut y voir une contradiction.
  Correction : une phrase sous la sortie : « « up to date » compare avec ce que ton PC sait de GitHub,
  avant le `git pull` (leçon sur les branches distantes). »
- [mineur] lecon.mdx:144 — « Le bouton **Merge pull request** fait un merge commit. » Le bouton
  principal peut montrer une autre méthode (3703eb704eda9cf3.txt : « If the option is not shown, click
  the merge dropdown menu and select Create a merge commit »). Koffi choisit ensuite le squash, qui se
  confirme avec **Confirm squash and merge**, pas **Confirm merge**. Correction : « Il confirme ensuite
  avec **Confirm merge**, **Confirm squash and merge** ou **Confirm rebase and merge**[^gh-merging]. »
- [mineur] lecon.mdx:148 — Au chapitre 7, Awa a appris qu'« on ne rebase jamais des commits déjà
  partagés ». **Rebase and merge** recopie justement les commits poussés d'Aïcha. Correction
  (facultative, une phrase) : « Ici, c'est sans danger : les copies vont sur `main`, et la branche
  d'Aïcha, terminée, sera supprimée. »
- [mineur] lecon.mdx:160 et 175 — Le message du commit de squash n'est pas expliqué. GitHub propose un
  message par défaut, modifiable (05d05eb48e7d7033.txt : « When you squash and merge, GitHub generates a
  default commit message that you can edit. »). Correction : « Avec **Squash and merge** (Koffi garde
  le titre de la pull request comme message) : ».
- [mineur] lecon.mdx:201 — « Une relecture parle du code, jamais de la personne. » Google est plus
  nuancé (365994b34fac1257.txt : « You don't always have to follow this practice, but you should
  definitely use it when saying something that might otherwise be upsetting »). Défaut 10.
  Correction : « Une relecture parle du code, pas de la personne » (formule de la règle commune 26).
- [mineur] lecon.mdx:208-212 — La sortie s'arrête au milieu d'une phrase (« …another repository
  pushing to »), et elle coupe la partie utile : « use 'git pull' before pushing again ». Correction :
  montrer les deux lignes `hint:` suivantes du relevé (« hint: the same ref. If you want to integrate
  the remote changes, use » et « hint: 'git pull' before pushing again. »), ou couper après la
  ligne `error:`.
- [mineur] lecon.mdx:217 — « Un `git pull` seul s'arrête ici sur `fatal: …` ». C'est vrai sans
  réglage. Or la leçon 9.3 propose `git config --global pull.rebase false` (github/lecon.mdx:244) : avec
  ce réglage, `git pull` fusionne. Défaut 2. Correction : « Sans le réglage `pull.rebase` de cette
  leçon, un `git pull` seul s'arrête ici… ».
- [mineur] lecon.mdx:217 — L'ordre des gestes est brouillé : « `git pull --no-rebase`, puis `git
  push` », puis le conflit, `git add` et `git commit`. Correction : finir par « …puis lance `git add`,
  `git commit`, et enfin `git push` », et retirer « puis `git push` » de la première phrase.
- [mineur] lecon.mdx:253 — « Elle vise la ligne, corrige et dit pourquoi » : « Elle » ne renvoie à rien
  (la réécriture ? Aïcha ?). Correction : « Cette phrase vise la ligne… ».
- [mineur] lecon.mdx:305 — Définition de **code review** différente du glossaire (« ou par soi-même »
  disparu, GitHub ajouté). Défaut 17. Correction : reprendre la définition de `docs/glossaire.md:149`,
  ou proposer la nouvelle au glossaire.
- [mineur] lecon.mdx:306 et journal (« Glossaire proposé ») — Définition de **squash** trop étroite :
  elle ne parle que de la fusion d'une pull request. Le mot vaut aussi pour `git merge --squash` et le
  rebase interactif, qu'Awa croisera. Et *squash and merge* n'est pas un synonyme, c'est le nom du
  bouton. Correction : « squash (le) | A | — | Réunir plusieurs commits en un seul ; sur GitHub, **Squash
  and merge** réunit les commits d'une pull request en un seul commit sur la branche de base |
  « skouach » ». Catégorie A : juste.
- [mineur] sources.yaml — La phrase de la ligne 35 (« Tu y modifies la ligne pour montrer celle que tu
  veux[^gh-quickstart-review] ») n'a pas de fait correspondant : le tableau des faits la met face à
  f16 et f22, à 0 %. La citation existe dans la page (a3becc94edbb2de8.txt : « In the comment toolbar,
  click to insert a suggestion block, then edit the code inside it to show your proposed change. »).
  Correction : ajouter ce fait (f56) à `sources.yaml` et à la table des affirmations.
- [mineur] assets/revue-pr-schema.svg (étape 4) — « Aïcha : nouveau commit poussé sur la même
  branche ». Le premier correctif d'Aïcha ne passe pas par un push : c'est **Commit suggestion**, sur
  GitHub. Correction : « 4. Aïcha : nouveaux commits » / « Commit suggestion, ou git push », et la
  même chose dans le texte alternatif (ligne 51) et dans `<desc>`.
- [mineur] lecon.mdx:321 — Le renvoi Google pointe vers le Markdown brut
  (`raw.githubusercontent.com`), peu lisible pour Awa. Correction (facultative) : la même page
  affichée par GitHub, `https://github.com/google/eng-practices/blob/master/review/reviewer/comments.md`,
  après lecture avec `lire_page.py`.

## Points signalés par le rédacteur : verdicts

- **Deux noms pour le bouton d'envoi** : ce ne sont pas deux noms pour un même bouton. Dans la page de
  procédure, **Review changes** ouvre le panneau et **Submit review** envoie. Dans le démarrage rapide
  et dans « Commenting », **Submit review** fait les deux. Il manque surtout le dernier clic d'envoi :
  voir le premier majeur.
- **Suppression de la branche d'un fork** : la déduction est sûre. Aïcha possède son fork, et la doc
  demande « write access in a repository » (0f84bb0a6a8170dc.txt). Une recherche web du 26 décembre 2026
  va dans le même sens : on ne supprime que les branches des dépôts où l'on peut pousser, et la
  suppression automatique d'une branche de fork demande l'accès en écriture au fork. Garder la phrase
  telle quelle, sans renvoi, comme une déduction. La leçon ne dit rien de Koffi : c'est bien.
- **Bloc `suggestion`** : la description de la ligne 35 est fidèle au démarrage rapide (citation
  ci-dessus) ; il faut seulement ajouter le fait à `sources.yaml` (mineur). Ne pas en dire plus sans
  avoir vu l'écran.
- **Glossaire, `squash` (A)** : utile et bien classé ; élargir la définition (mineur, ligne 306).
- **Longueur** : `contenu.py` au vert. Coupes possibles pour financer les ajouts :
  - ligne 150 (−9 mots, majeur 3) ;
  - ligne 138, « La branche de la pull request compte trois commits. » (−8, la sortie le montre) ;
  - ligne 11, « Une code review suit le même chemin. » (−7) ;
  - ligne 286, « Un merge commit marcherait, mais garderait les petites corrections. » (−10) ;
  - ligne 41, la phrase sur **Review changes**, remplacée par la parenthèse proposée.
  Si cela ne suffit pas, confier le cas de la branche locale après un squash à 9.7 (majeur 5).

## Points vérifiés et justes

- Onglets **Conversation**, **Commits**, **Files changed** ; **Viewed** replie le fichier ; icône
  bleue au survol ; **Comment** contre **Start a review** et **Add review comment** ; notifications
  regroupées ; commentaires en attente visibles seulement de leur auteur : conformes aux pages lues.
- Trois décisions (**Comment**, **Approve**, **Request changes**) ; **Request changes** seulement
  informatif sans ruleset ni règle de protection ; l'auteur ne peut pas approuver sa pull request
  (ce8039e4155a3f90.txt). La note de la ligne 235 (pas d'auto-approbation) est juste.
- **Commit suggestion** : un seul commit sur la branche comparée, relecteur co-auteur
  (2c272c54902c8081.txt). « Ce commit est fait sur GitHub, pas sur le PC » : déduction juste, et
  bien exploitée (exemple 2, erreur 1, mini-exercice 2).
- **Resolve conversation** : droit de l'auteur de la pull request ou de qui a l'accès en écriture ;
  redemander une relecture après de gros changements.
- Fusion : droits d'écriture ; méthodes limitées à celles que le dépôt autorise ; merge commit avec
  `--no-ff` ; squash en un seul commit, intermédiaires non gardés, un seul changement logique, branches
  courtes ; rebase sans merge commit, toujours de nouveaux SHA ; message tapé ou par défaut ; fermer une
  pull request sans la fusionner ; **Delete branch** sur une pull request fusionnée ou fermée, avec
  l'accès en écriture ; **Restore branch** (05d05eb48e7d7033.txt, 3703eb704eda9cf3.txt,
  0f84bb0a6a8170dc.txt).
- Exemple 3 : les trois graphes viennent du relevé, ils sont honnêtement présentés comme reproduits
  avec Git, et le commentaire ne dit que ce que les sorties montrent (`793aec5` devenu `eaaa0b4`).
- Erreur 1 : le refus `(fetch first)`, le `fatal: Need to specify how to reconcile divergent branches`
  et le conflit des deux lignes voisines sont relevés (err1-suite.sh, err1-fin.sh). Le choix
  `git pull --no-rebase` suit la décision de 9.3 (journal du chapitre).
- `git diff main...page-points-de-vente` : équivalence donnée par Pro Git (781b065ab4a14cde.txt,
  ligne 614, `git diff master…<branche>`), adaptée à `main`.
- Règles 18 à 22, 24 et 26 : docs anglaises seulement ; aucune action sur GitHub ; lignes `remote:` non
  inventées et annoncées (ligne 138) ; interface datée une fois (ligne 13) ; comptes fictifs ; pas de
  `--force` ; ton poli dans les commentaires de Koffi, qui commence par ce qui est bien.
- Licences : docs de GitHub en CC BY 4.0 (LICENSE de `github/docs`, « Attribution 4.0
  International ») ; Google eng-practices en CC BY 3.0 (LICENSE lu, « Attribution 3.0 Unported »,
  licence citée dans le renvoi) ; Pro Git (CC BY-NC-SA 3.0) seulement paraphrasé. Rien n'est recopié
  au-delà de libellés d'interface. Schéma original.
- Pas d'assistant de code IA (Copilot écarté), pas de dépense, pas de secret, pas de donnée
  personnelle. Les mini-exercices ont leur solution ; le mini-exercice 2 fait écrire des commandes.

## Faits non vérifiés

- Les noms exacts des boutons dans la nouvelle page **Files changed** (par défaut depuis janvier 2026,
  d'après le changelog vu en recherche web, non lu avec `lire_page.py`) : **Comment** ou **Add single
  comment**, emplacement de **Submit review**. Seuls les textes des docs lues le 26 décembre 2026 sont
  vérifiés.
- Qu'Aïcha, autrice d'une pull request ouverte **depuis son fork**, puisse cliquer sur **Commit
  suggestion** : la doc dit « write access to the repository » sans dire lequel. C'est très probable
  (la branche est dans son fork), mais je n'ai trouvé aucune page qui le dise pour ce cas.
- Qu'Aïcha voie **Delete branch** sur la pull request, qui vit dans le dépôt de Koffi : déduction
  appuyée par une recherche web, pas par une page lue avec `lire_page.py`.
- Que l'interface de GitHub n'existe qu'en anglais en décembre 2026 (ligne 13) : règle commune 21,
  sans page lue. Recherche web du 26 décembre 2026 non concluante.
- Sorties avec Git 2.53 sous Ubuntu 26.04 : aucun relevé sous Linux (relevés faits avec Git 2.54.0
  sous macOS, que le cadre du chapitre signalera).
