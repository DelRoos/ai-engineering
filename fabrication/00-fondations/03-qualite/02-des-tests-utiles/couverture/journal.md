# Journal de fabrication — `0.3/couverture`

## Recherche — 27 décembre 2026

### Décisions
- Pages retenues : configuration de pytest-cov ; fonctionnement, rapport et branches de coverage.py ; article de Martin Fowler sur la couverture.
- Pages de coverage.py citées dans leur version 7.18.1 (`/en/7.18.1/`), celle des relevés, au lieu de `/en/latest/` : même texte aujourd'hui, mais elles ne bougeront pas. Pour pytest-cov, l'adresse `/en/v7.1.0/` répond 404 : la page `latest` est citée, elle s'annonce « 7.1.0 ».

### Écarté
- OpenClassrooms, « Mesurez votre couverture de test » (français) : page chargée, mais non lue en détail et non citée.
- Page d'accueil et « Reporting » de pytest-cov, accueil de coverage.py : lues, non citées, rien de plus pour la leçon.
- `gitignore` 2.53.0 de Git : la page lue ne contient qu'une redirection. `.gitignore` est déjà enseigné au 0.2.
- Tutoriels et blogs trouvés par la recherche : non lus.

### Doutes
- Les pages de coverage.py n'affichent pas leur licence. Celle du logiciel est Apache-2.0 (métadonnées du paquet). La leçon les paraphrase.

## Plan — 27 décembre 2026

### Décisions
- Ordre : trouver un oubli (89 %, ligne 12), puis casser la confiance dans 100 %, puis les branches, puis le seuil.
- Le code faux s'appelle `old_fees.py`, pour ne pas écraser le `fees.py` de la leçon.
- Mini-exercice 2 : 100 % avec les branches laisse passer le cas limite 50 000. Il relie la leçon à `bons-tests`.

### Écarté
- `# pragma: no cover`, `--cov-append`, `skip-covered`, configuration, CI : hors périmètre ou trop pour une première leçon.

### Doutes
- Aucun.

## Rédaction — 27 décembre 2026

### Décisions
- Relevés avec Python 3.14.8, pytest 9.0.3, pytest-cov 7.1.0 et coverage 7.18.1 sur macOS, `COLUMNS=80`, `NO_COLOR=1`. Dans `audits/releves/`, la plateforme et les dossiers sont remplacés par `linux` et `/home/awa/…`. La leçon ne montre que des extraits sans plateforme ni chemin.
- Relevé 17 : installation faite dans un venv neuf qui avait déjà pytest 9.0.3 ; pytest n'est ni retéléchargé ni remplacé. pip a utilisé son cache. Les fichiers montrés sont ceux de macOS ; la taille annoncée vient des fichiers Linux (coverage 267 Ko pour Python 3.12 et 3.14, pytest-cov 23 Ko). Les petites pages d'index lues par pip ne sont pas comptées.
- Relevé 25 : les fichiers de la leçon ont été extraits du MDX et rejoués dans l'ordre, dans un dossier neuf. Résultats identiques, durées exceptées.
- Relevé 13 (plugin absent) : obtenu avec `-p no:pytest_cov` ; même message dans un autre venv sans pytest-cov.
- Relevé 14 (`--cov=.`) : gardé, non montré.
- Les deux avertissements de l'encadré « No data to report » sont raccourcis (chemin du fichier et adresse retirés) ; la leçon le dit.
- Outils ouverts : dans `contenu.py`, les fonctions qui comptent les mots, seulement pour mesurer la longueur. Le nombre du rapport vient de `nb_mots`, appliquée au texte sans code ni notes.

### Écarté
- Installer pytest-cov par `outils/requirements.txt` : ce fichier n'est pas dans le périmètre.

### Doutes
- Rien n'a été essayé sous Ubuntu (WSL) : ni l'installation, ni `explorer.exe .` pour ouvrir le rapport HTML (geste enseigné au module 0.0, chapitre 5).
- La prononciation proposée pour « coverage » est une approximation de l'auteur.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « un plugin : une extension qui lui donne de nouvelles options » | f1 |
| « Le téléchargement pèse environ 290 Ko » | relevé des fichiers Linux, 27 décembre 2026 |
| « Successfully installed… » | relevé 17 |
| « L'outil travaille en trois temps » | f6, f7, f8 |
| « Les docstrings n'en font pas partie » | f9 |
| « `--cov=fees` demande de mesurer le module » | f2 ; relevé 01 |
| « `Stmts`, `Miss`, `Cover` » | f11 ; relevé 01 |
| « 89 %, ligne 12 », puis « 100 % » | relevés 02, 03 |
| « donne déjà 56 % » | relevé 20 |
| « Un seul test, 100 % », puis test rouge | relevés 04, 05 |
| « Martin Fowler… l'écrivait en 2012 » | f16, f17 |
| « peut mener à deux endroits » | f14 |
| « L'option `--cov-branch` » | f5 ; relevé 07 |
| « `Branch`, `BrPart`, `6->8` » | f12, f13 ; relevé 07 |
| « Le pourcentage additionne les lignes et les branches » | f15 ; relevé 07 (5 sur 6) |
| « Le tableau remonte à 100 % » | relevé 18 |
| « `--cov-fail-under` fait échouer la commande » | f4 ; relevé 26 (avec `-k agent_pays_half`) |
| « L'exercice clé demande 80 % » | règle de la formation (fiche) |
| « Quand le pourcentage devient l'objectif… », « se méfier d'un chiffre comme 100 % » | f18, f19 |
| « L'outil y écrit ses mesures » (`.coverage`) | f10 |
| « Un dossier `htmlcov` apparaît », « la ligne 6 est signalée » | relevé 26 |
| « Un script que le test lance à part… n'est pas mesuré ici » | relevé 26 (`test_sub.py`) |
| « Même idée pour 1 FCFA » | relevé 26 (`amount <= 1` reste vert) |
| « No data to report », `--cov=fees.py`, `--cov=fee` | relevés 11, 12 |
| « `--cov` prend le mot suivant » | f3, f2 ; relevé 10 |
| « unrecognized arguments » | relevé 13 |
| Mini-exercice 1 (taux 11, puis 12) | relevés 19, 25 |
| Mini-exercice 2 (60 %, 100 %, `>=`, 50 000) | relevés 21 à 24 |

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| coverage (la) | A | couverture de tests, *test coverage*, *code coverage* | Part du code exécutée pendant les tests, en pourcentage ; elle montre les lignes oubliées, sans prouver que le résultat des autres est juste | « keu-veu-ridj » | 0.3 |
| couverture des branches (la) | B | *branch coverage* | Mesure qui compte aussi les chemins possibles après chaque condition (`if` vrai, `if` faux), et pas seulement les lignes. Rien à voir avec une branche Git | — | 0.3 |
| pytest-cov | A | — | Plugin de pytest qui mesure la couverture avec l'outil `coverage`, grâce à l'option `--cov` | « paï-test kov » | 0.3 |

## Corrections (relecture 1) — 27 décembre 2026

Version d'avant : `brouillons/v1.mdx`. Rapport : `audits/relecture-1-expert.md`. Leçon rejouée dans l'ordre dans un dossier neuf : relevé 26.

- **Installation** : pytest-cov est à garder, pour les exercices et l'exercice clé.
- **Rapport HTML** : commande complète avec `-k agent_pays_half` ; la ligne 6 de `discount.py` y est bien signalée.
- **Mini-exercice 2** : question 3 fermée sur la règle des 250 FCFA ; 1 FCFA cité dans la solution ; calcul de 60 % et absence de flèche expliqués.
- **Ligne non couverte** : formule adoucie, avec le cas du script lancé à part.
- **`BrPart`** : lignes exécutées dont une suite au moins n'a pas été prise.
- **`--cov test_fees.py`** : le test rouge de `test_old_fees.py` est annoncé.
- **Seuil** : commande montrée, avec `-k agent_pays_half` en plus du texte proposé. Sans lui, le test du client ordinaire, ajouté juste avant, donne 100 % et le seuil de 90 est atteint. Awa peut donc maintenant la taper.
- **« coverage »** : la leçon dit que la mesure et l'outil portent le même nom.
- **Licence** de coverage.py : Apache-2.0, lue dans les métadonnées du paquet installé (la page PyPI n'est pas lisible par `lire_page.py`).
- **Glossaire** : ligne « couverture des branches » complétée ; l'ajout au glossaire commun revient à l'intégrateur.
- Refusé : rien.

## Corrections après la relecture élève (27 décembre 2026)

Passages corrigés par la session principale, d'après `../relecture-eleve-chapitre-2.md`. Version précédente : `brouillons/avant-awa.mdx`.
