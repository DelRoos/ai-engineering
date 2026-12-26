# Journal de fabrication — `0.2/workflow-tests`

## Recherche — 2026-12-26

### Décisions
- Recherches (WebSearch) : « GitHub Actions Python workflow setup-python pytest ruff check requirements.txt push pull_request docs.github.com », « intégration continue Python GitHub Actions lancer pytest à chaque push documentation workflow tests échec journaux ».
- Pages `docs.github.com/en/…` seulement (règle 18). Lues par moi le 26 décembre 2026 : « Using workflow run logs », « Re-running workflows and jobs », « Evaluate expressions… », « How to invoke pytest ». Déjà en cache et ouvertes : guide Python, événements, syntaxe, « Understanding GitHub Actions », facturation, README de `checkout` et de `setup-python` (26 décembre), codes de sortie de pytest et linter de Ruff (3 décembre, date de consultation gardée).
- Versions des actions : `@v7` pour les deux, d'après leurs README (règle 27) ; le guide Python montre encore v6 et v5, non recopiés.

### Écarté
- Pages en français et « enterprise-server » de la doc de GitHub, articles DEV Community, tutoriels tiers.
- « Setting exit codes for actions » : parle du code de sortie d'une action ; la page de syntaxe parle bien des étapes `run:`.
- « Webhook events and payloads » et « GitHub event types », lues pour définir `synchronize` : pas de définition dans le texte lu.

### Doutes
- `synchronize` : doute levé après la relecture 1 (f27, page « Events that trigger workflows »).

## Plan — 2026-12-26

### Décisions
- Relu : module 0.1, chapitre 19 (`.venv`, `requirements.txt`, `==`, `ruff check`, découverte des tests par pytest) et module 0.0, chapitre 5 (`check.py`, codes de sortie). La leçon les réutilise ; elle rappelle seulement `test_*.py` et `assert`.
- Ordre : local d'abord, workflow, arrêt à la première erreur, lecture sur GitHub, échec corrigé, `check.py`.
- `push:` sans filtre, car le titre promet « à chaque push ». La double exécution sur une branche avec pull request est dite.
- Aucun terme nouveau en gras.

### Écarté
- Matrice, cache, artefacts, `continue-on-error` : hors périmètre.

### Doutes
- aucun.

## Rédaction — 2026-12-26

### Décisions
- Relevés le 26 décembre 2026, dossier temporaire hors du dépôt, macOS, Python 3.14.8, pytest 9.0.3, ruff 0.17.6, Git 2.54.0, dans un pseudo-terminal (`script`). `HOME` du relevé remplacé par `/home/awa`. Identité locale : Koffi Mensah <koffi@example.com>. Fichiers : `audits/releves/releve-tests.txt` (script `releve.sh`), `releve-lecon.txt` (fichiers extraits de la leçon elle-même, `git status`, correction d'Aïcha), `releve-yaml.txt`, `releve-check.txt`.
- La ligne `platform darwin` de pytest n'est pas montrée (extraits annoncés) : chez Awa, ce serait `linux`.
- Message `No module named pytest` : relevé dans un second environnement neuf, `.venv-neuf`, avec un `requirements.txt` sans pytest. La leçon écrit `.venv` à la place dans le chemin.
- Exemple 3 : `releve-ruff.txt`. Le premier essai (un `import` inutilisé) donnait aussi `I001` ; remplacé par une variable inutilisée, plus simple à lire.
- Premier jet de 1 396 mots : ajout de l'exemple 3, du tableau de diagnostic et du cas du fork, qui manquaient pour savoir réagir à chaque échec.
- `tableau_faits.py` signale une « sortie sans date » : c'est le bloc `requirements.txt` / `.gitignore` en `text`, un fichier à créer, pas une sortie.
- 13 Mo : somme des paquets Linux x86-64 pour Python 3.14 téléchargés avec `pip download` (12,45 Mo : ruff 10,6 ; Pygments 1,3 ; pytest 0,4 ; le reste moins de 0,2).
- Aucun workflow n'a tourné sur GitHub (règles 19 et 31). La sortie de l'exemple 2 est annoncée comme locale. Tous les blocs YAML sont chargés par PyYAML 6.0.2 ; `on:` y apparaît comme `True` (règle 32).
- Transparence : `outils/check.py` et `.github/workflows/verifier.yml` lus comme demandé. Conclusion : `check.py` renvoie 1 si un seul exercice échoue ; `verifier.yml` ne se lance que sur `main` et les pull requests, donc pas sur un push vers `mes-exercices`. `outils/contenu.py` ouvert pour savoir comment il compte les mots, sans changement de la leçon.
- Schéma : 8 éléments, généré en SVG simple, regardé à 360 px de large.

### Écarté
- Épingler les actions par leur SHA : sujet de mise à jour, proche de 10.5.
- Écrire le workflow complet de l'exercice clé : la leçon ne donne que les blocs qui changent (mini-exercice 2).

### Doutes
- `ruff check` sans réglage, en version 0.17.6, a aussi signalé `I001` (relevé 5), alors que la leçon `pep8-ruff` du module 0.1 dit que les règles par défaut sont surtout `E` et `F`. Sans effet ici ; à vérifier par l'intégrateur.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « tu peux y lancer les mêmes commandes qu'en local » | f1 |
| « `push:` seul, sans filtre, réagit… » | déduction de f2 (le filtre limite aux branches citées), sans renvoi |
| « `pull_request:` réagit par défaut quand… » | f3 |
| « Sur une pull request ouverte et sans conflit, il teste le résultat de la fusion » | f4, f5 |
| « un push sur une branche qui a déjà sa pull request lance deux exécutions » | déduction de f3 et des deux events, sans renvoi |
| « l'exécution peut attendre l'accord d'un mainteneur » | f26 |
| Tableau « Étape en échec » | déduction du rôle de chaque étape, sans renvoi |
| « `contents: read` lui permet de lire le dépôt. Tous les droits que tu ne cites pas… » | f7, f8, f9 |
| « Une action piégée ne pourrait donc pas écrire… avec ce jeton » | déduction de f8 |
| « Chaque exécution démarre sur une machine virtuelle neuve » | f10 |
| « `actions/checkout` copie ton dépôt sur le runner » | f11 |
| « `actions/setup-python` installe… le Python du runner, qui peut changer sans prévenir » | f13, f14 |
| « Les numéros `@v7`… » | f12, f15 |
| « Pas de `.venv` ici… » ; « ces téléchargements se font chez GitHub » | déduction de f10 |
| « Il en déduit si l'étape a réussi ou échoué » | f16 |
| « `pytest` renvoie `1` » ; « `ruff check` renvoie `1` » | f18 ; f19 |
| « une étape ne démarre que si les précédentes ont réussi » | f17 |
| « Pour un dépôt public, les runners standard sont gratuits » | f20 |
| « clique sur « Actions »… Une étape en échec est déjà dépliée » | f21, f22, f23 |
| « il reprend alors le même commit » | f24 |
| « Un résultat rouge n'empêche pas, à lui seul, de fusionner » | leçon `proteger-depot` (même chapitre) |
| « `check.py` renvoie `1` en cas d'échec, et `0`… » | lecture d'`outils/check.py` et relevé |
| « dans un fork, les workflows ne tournent pas tant que… » | f6 |
| « sinon, le runner prendrait la plus récente » | module 0.1, leçon `requirements` (déjà enseigné) |
| « `python -m pytest` ajoute le dossier courant… » | f25 |
| « 3.10 devient `3.1` » | relevé PyYAML, présenté comme tel |
| « on écrit `branches: [mes-exercices]` sous `push:` » | f2 |
| Environ 13 Mo ; toutes les sorties | relevés du 26 décembre 2026 |
| Forfait, connexion | règle de la formation |

## Glossaire proposé

Aucun terme : la leçon ne met aucun terme nouveau en gras. `workflow`, `pytest`, `ruff` et « code de sortie » existent déjà.

## Corrections (relecture 1) — 2026-12-26

Version d'avant : `brouillons/v1.mdx`. Rapport : `audits/relecture-1-expert.md`. Relevés : `audits/releves/releve-corrections.txt`.

### Majeurs (tous appliqués)
- **M1** : mini-exercice 2 remplacé par le cas `page-prix`, `requirements-dev.txt`, `tests/test_commande.py` (commande relevée : 2 tests réussis, code 0). Plus aucun bloc YAML pour `mes-exercices` ni `check.py`.
- **M2** : pull request en conflit, une phrase et une ligne du tableau (f28).
- **M3** : solution du mini-exercice 1 refaite. Vérifié moi-même : le guide Python de GitHub dit que `setup-python` échoue si la version n'est pas disponible (f29) ; dans `versions-manifest.json`, lu en entier avec `lire_page.py` (269 versions), la seule 3.1.x est 3.1.4, avec deux fichiers `win32` (f30). L'échec sur Ubuntu est présenté comme une déduction, non essayée.
- **M4** : « step » dans toute la prose, le tableau, le texte alternatif et le schéma. « Étape » ne reste que dans la définition de `workflow` du Vocabulaire, reprise du glossaire.

### Mineurs
- **m1** : f27 ajouté, doute levé. **m2** : code `2` de `check.py` (relevé). **m4** : « pour un ancien projet ». **m6** : `git restore commande.py`, après le commit, en disant qu'il efface les changements. **m7** : « du même dépôt ». **m9** : « Connecte-toi à GitHub » (f32).
- **m3** : appliqué dans la prose, le tableau, le schéma et le Vocabulaire.
- **m5** : `tests.yml` s'ajoute à `verifier-site.yml` ; ajout de `tests` aux contrôles exigés avec « Edit », puis « Save changes » (f31), comme en 10.3.
- **m8** : le récit suit 10.1 et 10.3. Un workflow et une règle existent déjà, mais le contrôle ne regarde que `index.md` : la pull request est verte et l'erreur passe.

### Contrôles après corrections
- 1 851 mots (formule de `contenu.py`). `contenu.py` : 0 bloquant, 0 alerte. `sources.py` : 0 bloquant, 10 alertes. `tableau_faits.py` : 24 renvois, 0 terme hors glossaire, 1 « sortie sans date » (fichier à créer).

### Refusé
- **m3, en partie** : le nom du step « Vérifier le style » ne change pas. L'intégrateur demande de ne pas toucher à `tests.yml`, dont la leçon 10.5 dépend.

### Table des affirmations (ajouts)

| Phrase (début) | Fait ou règle |
| --- | --- |
| « rouverte ou mise à jour (`synchronize`) » | f3, f27 |
| « S'il y a un conflit, le workflow ne se lance pas » | f28 |
| « L'action échoue quand la version demandée n'est pas disponible » | f29 |
| « le seul Python 3.1 est pour Windows » | f30 et lecture du fichier entier |
| « elle échouerait ici, sur Ubuntu » | déduction, annoncée |
| « À droite de la règle, clique sur « Edit »… Save changes » | f31, f33 |
| « Connecte-toi à GitHub » | f32 |
| « `2` s'il ne trouve aucun exercice » | relevé et lecture d'`outils/check.py` |

## Corrections (cohérence avec 10.3) — 2026-12-26

Version d'avant : `brouillons/v2.mdx`. Demandées par l'intégrateur.

- **Pull request venue d'un fork** : `verifier-site.yml` reçoit aussi `pull_request:` dans `site-karite`, avec le bloc `on:` montré (chargé par PyYAML, `audits/releves/releve-yaml.txt`). Fait f34 : l'événement arrive dans le dépôt de base. Le blocage de la fusion sans ce bloc est une déduction (leçon 10.3), non essayée sur GitHub.
- **Une règle par dépôt** : Awa crée une règle dans `kara-workflow-tests` qui exige `tests` ; Koffi ajoute `tests` à celle de `site-karite` (f31, f33).
- `tests.yml`, les noms et les versions n'ont pas changé. 1952 mots.
- Refusé : rien.

## Corrections (relecture élève) — 2026-12-26

Version d'avant : `brouillons/v3.mdx`. Rapport : `../relecture-eleve-chapitre-10.md`.

- **Gênant 3** : `with:` (f35) et les guillemets de la version (`3.10` lu `3.1`) sont expliqués juste après `tests.yml`, donc avant le mini-exercice 1. La solution s'y appuie, sans répéter la preuve.
- **Mineur 2** : une phrase sur les clés vides `push:` et `pull_request:`.
- **Mineur 5** : seul Koffi modifie `verifier-site.yml` ; Awa n'a rien à changer, car elle pousse ses branches dans son propre dépôt.
- **Mineur 7** : « du chapitre 9 ».
- **Mineurs 8 et 9** : ils visent la leçon 10.5, et le cadre du chapitre avec la leçon 10.1. Rien à changer ici.
- Redites coupées : lecture seule, `ruff` caché par `pytest`, « un seul échec suffit », job rouge avec `1` ou `2`, rappel « un problème à la fois » dans la solution 1.
- Aucune commande, aucune sortie, aucun fichier du dépôt d'essai n'a changé. 1961 mots. Refusé : rien.
