# Relecture expert du QCM : chapitre 10 « Automatiser avec GitHub »

Date : 26 décembre 2026. Fichier relu : `00-fondations/02-outils/qcm/10-automatiser-avec-github.yaml` (q144 à q163, 20 questions). Les numéros de ligne renvoient à ce fichier.

## Bilan

0 bloquant, 4 majeurs, 6 mineurs. Les 20 clés de réponse sont justes, et chaque question a une seule réponse défendable. Les majeurs touchent une explication fausse (q148), un distracteur annulé par l'énoncé (q156) et deux questions qui recopient la leçon (q159, q163).

## Majeurs

- [majeur] ligne 159 (q148, choix d) — L'explication « Avec `Index.md`, le README resterait l'accueil » est fausse d'après le code du plugin. — Preuve : GitHub Pages utilise `jekyll-readme-index` 0.3.0 (`pages.github.com/versions.json`, relevé le 26 décembre 2026). Dans `generator.rb` (tag v0.3.0), `INDEX_REGEX` et `dir_has_index?` ignorent la casse : `/Index.html` compte comme un index, donc le README n'est plus promu. L'adresse du site n'aurait alors plus de page d'accueil. Code lu, non essayé sur GitHub. La leçon dit seulement que `Index.html` ne marche pas. Le choix d reste une mauvaise réponse. — Correction : s'arrêter à ce que dit la leçon, par exemple « Faux. Le nom de la page d'entrée s'écrit en minuscules : `Index.md` ne donne pas de page d'accueil. »
- [majeur] lignes 364, 370 et 371 (q156, choix b) — Le distracteur est éliminé par l'énoncé : la question dit « sans conflit », le choix dit « a un conflit », et l'explication le reconnaît (« L'énoncé dit qu'il n'y en a pas »). De plus, « une collègue vient de modifier un calcul » ne dit pas si ce changement précède l'exécution. S'il vient après, il n'explique rien. — Preuve : `consignes/qcm.md`, « Choix éliminé par la forme ». — Correction : remplacer b par une erreur réelle, par exemple « La pull request teste l'avant-dernier commit de la branche ». Écrire « Avant l'ouverture de la pull request, une collègue a modifié un calcul sur `main` ».
- [majeur] lignes 432 à 459 (q159) — Rappel d'une phrase du cours. L'énoncé (« une action piégée », « le jeton ») et la bonne réponse reprennent la leçon 10.4 : « Une action piégée ne pourrait donc pas écrire dans ton dépôt avec ce jeton. » — Preuve : `consignes/qcm.md` : la question « teste la compréhension, pas la mémoire d'une phrase du cours ». — Correction : garder le bloc `permissions`, changer la situation. Exemple : Solange ajoute un step qui utilise `GITHUB_TOKEN` pour enregistrer un rapport dans le dépôt. Les tests passent, ce step est refusé. Pourquoi ? Les choix b, c et d se réemploient presque tels quels.
- [majeur] lignes 527 à 547 (q163) — Scénario copié de l'exemple 3 de `dependabot`, geste 4 : « il revient sur `main`, lance `git pull` et réinstalle les dépendances ». L'énoncé donne les deux premiers gestes et demande le troisième. La cause (« Changer de branche change le fichier, pas le contenu de `.venv` ») y est aussi. — Preuve : `consignes/qcm.md`, « Scénario copié […] même avec d'autres noms ». — Correction : autre situation. Deux pistes appuyées sur 10.5 :
  - la pull request change seulement `actions/checkout` dans `tests.yml` : que faut-il réinstaller sur le PC après `git pull` ? Rien, car l'action tourne sur le runner ;
  - une pull request verte, mais aucun test n'utilise le package mis à jour : que prouve le vert ? Cette piste comble aussi le manque signalé plus bas.

## Mineurs

- [mineur] ligne 56 (q145) — L'énoncé ne dit pas que `checkout` précède ce step. Sans lui, `verifier.sh` manquerait sur le runner et le step échouerait. — Correction : « Après `actions/checkout`, un step du workflow de Salif lance… ».
- [mineur] ligne 428 (q158, choix d) — « le nom du fichier doit commencer par `test_` » est trop fort : pytest accepte aussi `*_test.py` (doc pytest ; essayé avec pytest 9.0.3, `verif_course_test.py` est trouvé). Aucun autre choix ne devient juste. — Correction : « Il échouera : il faut renommer le fichier, par exemple `test_course.py` ».
- [mineur] ligne 133 (q147, choix c) — « Remplacer `cat` par `ls` » est peu plausible. — Correction : une vraie confusion, par exemple « Lancer `git pull` pour envoyer le fichier au runner ».
- [mineur] lignes 146 à 156 (q148) — L'énoncé et la bonne réponse suivent de près la phrase de 10.2 : « Garde donc le README pour les développeurs, et écris un `index.md` pour les clientes. » Les distracteurs (`docs/index.md`, `Index.md`) font encore réfléchir. — Correction : retirer de l'énoncé « écrit pour les développeurs ».
- [mineur] tout le fichier — La bonne réponse est la plus courte (parfois à égalité) dans 10 questions sur 20, et jamais la plus longue : q145, q148, q149, q150, q153, q156, q157, q159, q160, q161. Les écarts sont faibles, sauf q148 et q150. — Correction : allonger un peu la bonne réponse de deux ou trois questions, dont q150.
- [mineur] notion `dependabot` — Aucune question sur le numéro de version (majeur, mineur, correctif) ni sur « le vert ne vaut que pour ce qui est testé », pourtant dans « À retenir » de 10.5. — Correction : s'en servir pour remplacer q163, sans reprendre le mini-exercice `dependabot-1`.

## Les quatre doutes du rédacteur

- **q144 : à garder.** Le mini-exercice `github-actions-1` supprime `checkout` du seul job. Ici, un job l'a et l'autre non. La question teste une autre erreur : croire que `checkout` vaut pour tout le workflow. Le choix a la porte bien.
- **q163 : à remplacer** (majeur). C'est le geste 4 de l'exemple 3, avec d'autres noms.
- **q159 : à réécrire** (majeur). Le simple rappel n'est pas admis par la consigne ; le bloc `permissions` peut rester.
- **q158 : à garder.** Le code `5` est donné dans l'énoncé, et la règle « différent de `0` » est dans 10.1 et 10.4. La doc de pytest confirme : « No tests were collected ». Relevé rejoué : même sortie, code `5`. Seul le libellé du choix d est à adoucir.

## Vérifié

- `python outils/qcm.py 0.2 --valider` : 0 bloquant. Le schéma n'a pas été vérifié par ce Python (`jsonschema` absent).
- Sorties de q145, q147, q153 et q158 : conformes à `releves-qcm/releve.txt`, sans retouche. q145 et q158 rejouées ce jour.
- Pages de GitHub gardées dans `fabrication/pages/` : relance sur le même commit (q147, q157), délai de 3 jours hors sécurité (q160), cinq pull requests au plus (q161), dépendances directes par défaut (q162).
- Exercices 40 à 43 : aucun scénario repris par le QCM.

## Non vérifié

- Aucun comportement n'a été essayé sur GitHub (badge, protection, Pages, Dependabot).
- Les gênants de la relecture élève touchent 10.3, 10.4 et 10.5. Après leur correction, revoir q152 si le passage « Require branches to be up to date » change.
