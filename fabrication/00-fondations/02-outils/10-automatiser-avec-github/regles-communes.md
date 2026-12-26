# Règles communes du chapitre 10 « Automatiser avec GitHub » (0.2)

Décidées par l'intégrateur le 26 décembre 2026. **Lis d'abord `../09-github/regles-communes.md`** :
ses règles 1 à 26 s'appliquent toutes ici (relevés, identités, vocabulaire, docs de GitHub en
anglais, aucune action réelle sur GitHub, libellés entre « » sans gras, comptes fictifs, sécurité).
Ce fichier ajoute les règles 27 à 38. Chaque fait cite la page lue (dossier `fabrication/pages/`,
identifiant du fichier) ; relis la page et recopie toi-même la citation dans `sources.yaml`.

## Propres au chapitre 10

27. **Versions des actions** : `actions/checkout@v7` et `actions/setup-python@v7`, versions
    majeures données par les README des deux dépôts et par leurs pages « releases » (v7.0.1 et
    v7.1.0), lues le 26 décembre 2026. Le guide Python de docs.github.com (`11a337ce75a17556`)
    montre encore `checkout@v6` et `setup-python@v5` : ne recopie pas ces numéros. Date les versions
    une fois dans la leçon, et dis qu'un numéro plus grand chez Awa est normal.
28. **`runs-on: ubuntu-latest`**, qui désigne Ubuntu 26.04 selon le README de
    `actions/runner-images` (26 décembre 2026). Python : `python-version: "3.14"`, la version
    d'Ubuntu 26.04 dans la formation, **toujours entre guillemets**. Sans guillemets, YAML lit
    `3.10` comme le nombre 3.1 (vérifié avec PyYAML 6.0.2 : `{'v': 3.1}`).
29. **Coût** : les runners standard de GitHub sont gratuits pour les dépôts publics
    (`e26116cfb0d6a830`). Les dépôts d'exemple sont publics. Ne donne aucun prix en dollars.
    N'écris pas « illimité » : la page dit « free ».
30. **Actions sur un fork** : les workflows ne tournent pas par défaut dans un fork ; il faut les
    activer dans l'onglet « Actions » du fork (page « Events that trigger workflows »,
    `f8c3934a571ef73d`). Ne cite pas le texte du bouton si aucune page lue ne le donne. Pour une PR
    venue d'un fork, un mainteneur doit parfois approuver l'exécution (`e629f0c8eced120c`), et les
    secrets ne sont pas transmis, sauf `GITHUB_TOKEN`.
31. **Aucun workflow ne tourne chez nous.** Règle 19 : rien n'est poussé sur GitHub. Donc :
    - n'invente **jamais** un journal d'exécution, une durée, un numéro d'exécution, une capture ou
      le texte d'une annotation de GitHub Actions. Décris l'écran d'après la doc ;
    - les commandes des étapes `run:` (`python -m pytest`, `ruff check`…) se lancent **en local**
      dans ton dossier temporaire : c'est leur sortie que tu relèves et montres, en le disant ;
    - chaque fichier YAML montré est vérifié avec
      `~/.venvs/ai-engineer/bin/python -c "import yaml; …safe_load…"` : il se charge, et sa
      structure est celle que la leçon décrit. Garde la preuve dans `audits/releves/`.
    - une erreur de YAML montrée vient d'un vrai chargement par PyYAML, présentée comme telle, et
      non comme un message de GitHub.
32. **Piège de vérification** : PyYAML lit la clé `on:` comme le booléen `True` (YAML 1.1 ;
    vérifié). Ce n'est pas une erreur de ton fichier : GitHub attend bien `on:`.
33. **YAML** : il n'a été vu qu'en passant (0.1, chapitre 19, `.pre-commit-config.yaml`). La leçon
    10.1 l'enseigne : clés et valeurs, listes avec `-`, retrait par espaces, jamais de tabulation.
    Les leçons suivantes y renvoient sans le refaire. Montre le YAML dans des blocs `yaml` avec
    `title=".github/workflows/<nom>.yml"`.
34. **Secrets** : un secret ne s'écrit jamais dans un workflow ; il se crée dans les réglages et se
    lit par `${{ secrets.NOM }}` (`2c1384fad97c5813`, `cdc7ec9359821e2b`). GitHub masque les
    secrets dans les journaux, mais la page dit que ce n'est pas garanti : garde la nuance. La
    valeur d'exemple n'imite **jamais** le format d'une vraie clé (écris `valeur-secrete-exemple`).
    Attention MDX : `${{ … }}` seulement dans du code, jamais dans la prose nue.
35. **Moindre privilège** : `permissions:` avec `contents: read` dans les workflows à partir de 10.4,
    expliqué en une phrase (`4268a55d40b82be6`). La leçon 10.1 peut s'en passer.
36. **Assistants IA et étape 0** : la doc de GitHub mentionne Copilot, des agents et des « agentic
    workflows ». N'en parle pas et ne les recommande pas. Dependabot n'est pas un assistant de code.
37. **`git push` d'un fichier de workflow** se fait en SSH, comme au chapitre 9. Ne parle pas des
    permissions des tokens HTTPS.
38. **Bloc Python exécuté** : `contenu.py --executer` lance tes blocs `python`. Pour un test pytest,
    mets `{/* ne pas exécuter : <raison> */}` et relève la sortie toi-même.

## Fil rouge du chapitre

Le dépôt public `koffi-kara-exemple/site-karite` contient les pages Markdown du site, un `index.md`
et un petit script Python qui calcule le total d'une commande (`commande.py`, avec
`tests/test_commande.py`). Koffi fusionne un jour une PR d'Aïcha sans relancer les tests, et le total
affiché aux clientes est faux. Le chapitre automatise ce contrôle. Beurre de karité : 2 500 FCFA le
pot ; savon : 900 FCFA. Date d'interface : décembre 2026.
Dossier d'essai d'Awa : `~/kara-<id-de-la-notion>` (règle 3). Elle peut faire la version locale sans
compte GitHub, puis, si elle le veut, la version réelle sur son propre dépôt (`ton-pseudo`).

## Périmètres des leçons (à ne pas empiéter)

| Leçon | Contient | Ne contient pas (renvoie en une phrase) |
| --- | --- | --- |
| 10.1 `github-actions` | Pourquoi automatiser un contrôle (CI) ; les mots **workflow**, event, **job**, step, **action**, **runner** ; le minimum de YAML ; un premier workflow (`on: push`, `checkout`, une commande shell simple comme vérifier qu'un fichier existe) ; où le ranger ; lire un résultat dans l'onglet « Actions » (vert, rouge, ouvrir l'étape en échec) ; un code de sortie différent de 0 fait échouer l'étape (chapitre 8, code de sortie) ; créer le **badge** et le mettre dans le README ; `?branch=` ; activer Actions sur un fork ; gratuit pour un dépôt public | installer Python, pytest, dépendances (10.4) ; secrets (10.3) |
| 10.2 `github-pages` | Site statique ; Markdown ou HTML transformés en site ; « Deploy from a branch », branche et dossier (`/` ou `/docs`) ; `index.md`, `index.html` ou `README.md` comme page d'entrée ; adresse `https://<compte>.github.io/<depot>/` et cas spécial `<compte>.github.io` ; dépôt public avec le compte gratuit ; délai jusqu'à 10 minutes ; tout est public, IP des visiteurs enregistrée ; limites (pas de boutique en ligne) ; liens relatifs ; 404 | workflow de publication personnalisé (une phrase) ; domaine personnalisé |
| 10.3 `proteger-depot` | Le risque d'un push direct ou d'une fusion sans contrôle ; règle de protection de `main` (« Add classic branch protection rule », PR obligatoire, « Require status checks to pass before merging » avec le job de 10.1, « Do not allow bypassing the above settings ») ; rulesets en une phrase ; travail seule : attention, on ne peut pas approuver sa propre PR, donc pas d'approbation exigée (à sourcer, sinon `TODO(vérifier)`) ; secrets d'Actions : créer, lire par `${{ secrets.NOM }}` ; push protection des utilisateurs, activée par défaut pour les dépôts publics ; un secret fui se révoque | tests Python (10.4) ; `.gitignore` et révocation déjà vus (chapitres 6 et 9) : rappel |
| 10.4 `workflow-tests` | Le workflow complet : `checkout`, `setup-python`, `pip install -r requirements.txt`, `python -m pytest`, `ruff check` ; `on: push` et `pull_request` ; reproduire en local d'abord ; lire un échec et le corriger ; `permissions: contents: read` ; ordre des étapes et arrêt à la première erreur ; relancer un seul exercice avec `python outils/check.py <chemin>` dans le dépôt de la formation (préparation de l'exercice clé, sur une branche `mes-exercices` du fork) ; versions épinglées ; une dépendance oubliée dans `requirements.txt` | matrice de versions et cache (une phrase au plus) ; bases des workflows (10.1) ; mise à jour des versions (10.5) |
| 10.5 `dependabot` | Pourquoi une dépendance vieillit (failles, corrections) et pourquoi épingler ne suffit pas ; les trois fonctions (alerts, security updates, version updates) ; `.github/dependabot.yml` avec `version: 2`, `pip` et `github-actions`, `directory: "/"`, `interval: "weekly"` ; lire une PR de Dependabot : tests verts, notes de version, puis fusionner ; numéro de version majeur, mineur, correctif ; délai par défaut de 3 jours ; pause si on ignore ses PR ; fork : activation à part (page « Configuring Dependabot version updates », `f015689b0a13f325`) | écrire le workflow de tests (10.4) |

Glossaire : `badge` existe (sens VS Code) et aura un second sens ; `CI/CD` et `workflow` existent.
Termes à proposer si tu les mets en gras : job (10.1), runner (10.1), action (10.1), YAML (10.1),
GitHub Actions (10.1), GitHub Pages et site statique (10.2), branche protégée (10.3), status check (10.3),
push protection (10.3), Dependabot (10.5), faille de sécurité (10.5). Une autre leçon ne les redéfinit pas.
