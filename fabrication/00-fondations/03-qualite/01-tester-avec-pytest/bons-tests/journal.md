# Journal de fabrication — `0.3/bons-tests`

## Recherche — 27 décembre 2026

### Décisions
- Analyse des valeurs limites : deux documents de l'ISTQB, l'organisme qui définit le vocabulaire des testeurs. Le syllabus en français (2018) donne les mots français ; l'article de Hamburg et Roman décrit la version 4.0 du syllabus.
- « Un comportement par test », noms et logique dans les tests : chapitre 12 de *Software Engineering at Google*, en ligne.
- Casser le code exprès : page « Mutation testing » du Technology Radar de Thoughtworks.

### Écarté
- Les blogs « Testing on the Toilet » de Google : la page lue ne contient que les commentaires, pas l'article.
- Page d'Oracle sur le mutation testing : l'adresse redirige vers l'accueil de dev.java.
- Guides de préparation d'examen et guru99 : sources secondaires.
- « Anatomy of a test » (pytest) : lue, mais arrange / act / assert appartient à la leçon 2.

### Doutes
- Le syllabus français est la version 2018, pas la 4.0. Les faits cités (familles, erreurs plus probables au bord) sont repris dans l'article qui cite la 4.0.
- La page de Thoughtworks parle d'assistants IA. La leçon ne la cite que pour l'idée de casser le code, et ne recommande aucun assistant.

## Plan — 27 décembre 2026

### Décisions
- Fil : deux tests verts, un client refusé, puis un cas limite rouge. L'opérateur `<=` est l'erreur montrée.
- Les cas d'erreur sont listés dans le tableau, sans test : `pytest.raises` appartient à la leçon 5. Le dégât `MIN_AMOUNT = 400`, invisible pour les six tests, montre pourquoi elle est nécessaire.
- Deux valeurs par bord, et un court exemple pour la variante à trois valeurs.

### Écarté
- Le terme « mutation testing » : un terme de plus, hors périmètre.
- Un test avec plusieurs `assert` montré en entier : la leçon 8 traite l'échec isolé.

### Doutes
- aucun

## Rédaction — 27 décembre 2026

### Décisions
- Relevés avec Python 3.14.8 et pytest 9.0.3, `COLUMNS=80`, `NO_COLOR=1`. Un script a extrait les blocs de la leçon et rejoué les gestes dans l'ordre, dans un dossier neuf. Les sorties sont dans `audits/releves/`.
- Les extraits commencent à `collected …` : aucun chemin ni nom de système n'a été remplacé. Les relevés ont été faits sous macOS ; aucune ligne montrée ne dépend du système.
- `fees.py` de l'exemple 1 est la version B des règles communes, avec `<=` au lieu de `<` (erreur volontaire, annoncée). Corrigé, il redevient la version B exacte.
- Le bord 4 545 / 4 546 est celui du **résultat** (50 puis 51), pas l'endroit où le minimum commence à agir. Sans le minimum, 4 545 donne encore 50 : c'est 500 et 1 000 qui détectent un minimum oublié. Le tableau des dégâts le montre.
- « edge case » est défini en gras, puis la leçon dit « cas limite », comme son titre et les règles communes.
- L'analyse des valeurs limites est nommée une fois, sans gras : ce n'est pas un terme à retenir.
- Outil ouvert : `outils/contenu.py` et `outils/production/sources.py`, pour connaître le format attendu des blocs et des citations. Rien n'a été adapté au détecteur.

### Écarté
- Un plus grand nombre de dégâts : quatre suffisent, un par type d'erreur.
- La formule de la version A comme exemple de formule recopiée : elle est réservée aux leçons 1 et 2.

### Doutes
- aucun sur les phrases de la leçon.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Des mots comme « au moins » ou « de… à… »… » | f9 |
| « Les testeurs découpent ainsi les données en familles… » | f1, f2 |
| « on écrit `<=` au lieu de `<`, ou un nombre décalé de 1 » | f8 (idée), exemple relevé |
| « Le comportement au bord d'une famille risque plus d'être faux… » | f3 |
| « Pour chaque bord, tu testes la dernière valeur… » | f6 |
| « Une variante teste trois valeurs… C'est plus rigoureux… » | f7 |
| « Imagine une règle « 10 au plus »… seul 9 montre l'erreur » | f19 |
| « Le refus fait partie de la règle, donc il se teste aussi. » | f5 (déduction) |
| « Teste chaque raison de refus à part… » | f4 |
| « Sinon, un échec peut en cacher un autre » | f18 |
| Frais de 1 000, 20 000, 500, 4 545, 4 546 et 500 000 | règle fictive, calcul exécuté (`audits/releves/3-corrige-six-tests.txt`) |
| « 499 501 montants » | calcul : 500 000 - 500 + 1 |
| « un test, un comportement » | f10 |
| « le premier qui échoue l'arrête » | relevé `7-plusieurs-assert.txt` |
| « Il apparaît dans le rapport d'échec… » | f11 |
| « Un bon nom résume l'action et le résultat attendu » | f12 |
| « Si ton nom contient « and »… » | f13 |
| « Un test doit devenir rouge. S'ils restent tous verts… » | f16, f17 |
| Tableau des quatre dégâts | relevés `4-degat-1` à `4-degat-4` |
| « Avec le taux de 12, ce test échoue : `assert 240 == 220` » | relevé `4-degat-5.txt` |
| « ce test reste vert » (formule recopiée, `assert` oublié) | relevés `5-taux-12-*` |
| « Un test sans calcul se vérifie d'un coup d'œil » | f14, f15 |
| Sorties du mini-exercice 2 | relevés `6-bonus-*` |

## Glossaire proposé

Aucun terme nouveau : « edge case » existe déjà. Définition à préciser (la leçon parle du bord d'une règle) :

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| edge case (le) | A | cas limite | Situation au bord de ce qu'une règle prévoit (première ou dernière valeur acceptée, liste vide), où un programme se trompe plus facilement | « èdj kèss » | 0.3 |

## Corrections (relecture 1) — 27 décembre 2026

Version relue : `brouillons/v1.mdx`. Les 4 majeurs et les 11 mineurs sont traités.

### Décisions
- Récit : la leçon revient au jour où le contrôle a été ajouté, avec sa première version fausse. Elle ne contredit plus la leçon 3.
- Dossier : `code .`, nom à changer dans `mkdir` et dans `cd`, fichiers enregistrés, terminal Ubuntu, `.venv` non activé.
- « Bord » désigne seulement la frontière entre deux familles ; la valeur voisine est le cas limite. Les bords 1, 2 et 3 du schéma sont nommés dans le texte et le texte alternatif.
- Variante à trois valeurs : attribuée à la méthode, avec l'exemple de l'article (f19). Raison du refus testé à part ajoutée (f18).
- Deux `assert` sur le même résultat : permis. Guichet : dernier client accepté à 17 h. Seul VS Code est proposé.
- Les deux encadrés d'erreur se lisent sans rien taper. Le second garde le taux à 12, comme le relevé.
- Colonne du tableau des dégâts renommée. Schéma : cases opaques claires, textes foncés.
- « edge case » est réemployé une fois après sa définition ; « cas limite » reste le mot courant (décision de l'intégrateur). Encadré Vocabulaire ajouté, comme dans les leçons 2 et 5.

### Laissé à d'autres
- `docs/glossaire.md` : corrigé par l'intégrateur. Règle de retrait : gardée ici, la leçon 8 le dira (décision de l'intégrateur).

### Écarté
- Aucune correction refusée.

### Doutes
- `Command 'python' not found` n'a pas été relevé par cette leçon : le message vient des règles du chapitre et de la leçon 2.
