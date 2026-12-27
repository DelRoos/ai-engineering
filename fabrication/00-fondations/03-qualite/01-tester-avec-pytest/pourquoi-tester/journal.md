# Journal de fabrication — `0.3/pourquoi-tester`

## Recherche — 27 décembre 2026

### Décisions
- Source principale : *Software Engineering at Google*, chapitre 11 (définition d'un test automatique, coût d'un bug tardif, bug qui en cause un autre). Licence CC BY-NC-ND 4.0, lue sur `abseil.io/resources/swe-book` : le texte est cité et paraphrasé, jamais recopié.
- Tutoriel Django 5.2 en français : l'argument « écrire une fois, relancer souvent », et la nuance « jusqu'à un certain point » une vérification à l'œil suffit.
- DORA pour la faible fiabilité des contrôles manuels répétés ; IBM pour les tests de régression.
- Dijkstra : citation lue dans la copie PDF de l'université de Brême (« Notes on Structured Programming », fin de la section 3).
- Exemple réel : l'enquête publique britannique sur le logiciel Horizon (résumé officiel du volume 1). Il parle de comptes tenus par logiciel et de vraies personnes, donc de l'enjeu éthique de la fiche.

### Écarté
- Bourse de Vancouver (erreur d'arrondi, 1983) : plus proche du bug, mais la page de l'université du Texas n'a pas pu être lue par l'outil (certificat refusé). Vue seulement dans un résumé de recherche, donc non citée.
- Transcription EWD249 de l'université du Texas : même erreur de certificat, remplacée par la copie de Brême.
- Rapport OTAN 1969 : certificat refusé. Eduscol : délai dépassé. Glossaire ISTQB : page vide pour l'outil.
- web.dev (français) : lue, traduction maladroite, n'apporte rien de plus. Page de Hillel Wayne : lue, nuance (toutes les entrées possibles) hors niveau.
- Pages DataCamp, Guru99 et blogs : sources plus faibles.

### Doutes
- La licence de la documentation Django n'a pas été trouvée sur la page lue : « inconnue » dans `sources.yaml`.

## Plan — 27 décembre 2026

### Décisions
- Deux termes nouveaux : test automatique, régression.
- La régression vient d'une correction plausible, `round` à la place de `math.ceil` : 21 000 est réparé, 15 300 devient faux. Le cas 15 300 a été ajouté à la liste pour cela : 15,3 × 11 = 168,3, sous la moitié, donc `round` descend. La vraie correction (calcul en entiers) n'est pas donnée : elle est en leçon 2.
- L'exemple 3 fait remettre `math.ceil` : Awa finit avec la version A, comme au début de la leçon 2.

### Écarté
- `assert` et pytest (leçon 2), choix des cas (leçon 4) : une phrase de renvoi.

### Doutes
- Le mini-exercice 2 tombe sur un cas limite (20 kg inclus). Le mot n'est pas employé et les trois poids sont donnés, donc la méthode reste à la leçon 4.

## Rédaction — 27 décembre 2026

### Décisions
- Relevés : Python 3.14.8, dossier neuf, gestes rejoués dans l'ordre de la leçon ; trace dans `audits/releves/releve-2026-12-27.txt`. Aucun chemin n'apparaît dans les sorties, rien n'a été remplacé. Les relevés viennent de macOS ; `source`, `mkdir` et `cd` de la leçon n'ont pas été rejoués sous Ubuntu.
- Le comptage (296 sur 1 000, écart de 1 FCFA, jamais en moins) a été remesuré contre un calcul exact avec `fractions.Fraction`. La leçon limite la conclusion à ces montants.
- Horizon : la leçon dit que le résumé lu ne répond pas à la question « des tests auraient-ils suffi ? ». Les suicides et les peines de prison ne sont pas évoqués : le sujet n'est pas nécessaire ici.
- Analogie : le poids de 1 kg sur la balance, avec deux limites.
- Schéma regardé en rendu PNG de 720 px sur fond blanc ; pas de contrôle dans la plateforme (`visuel.py` est réservé à l'intégrateur).

### Écarté
- Un calcul du total trop payé par jour : il aurait fallu inventer un nombre de transferts.

### Doutes
- « régression » a un autre sens en machine learning. Ajouté à la leçon après la relecture 1.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Python garde la plupart des nombres à virgule sous une forme approchée » | f13 |
| « `21_000 * 1.1 / 100` donne `231.00000000000003` » | mesuré le 27 décembre 2026 |
| « Sur les 1 000 multiples de 500… 296 » | mesuré (relevé) |
| « Ce petit code appelle une partie du programme… » | f1, f2 |
| « Le test unitaire, croisé au module 0.1… » | glossaire de la formation |
| « Notre test réunit trois éléments » | découpage de la leçon, déduit de f1 |
| « Tu l'écris une fois, puis tu peux recontrôler… » | f7 |
| « Une personne vérifie mal quand elle doit répéter… » | f9 |
| « La machine, elle, ne se fatigue pas… » | f4 |
| « corriger un bug peut souvent en créer un autre » | f6 |
| « Après une correction, on relance donc les tests… » | f10, f11 |
| « tester peut montrer que des bugs sont présents… » | f12 |
| « Plus un bug est découvert tard, plus il coûte cher » | f5 |
| « Après la mise en service, il faut aussi retrouver les clients… » | déduction, sans renvoi |
| « Après chaque modification » | conseil de la leçon, appuyé sur f3 |
| « Jusqu'à un certain point, regarder si le résultat semble bon suffit » | f8 |
| « des centaines d'employés et de gérants… » | f14 |
| « Le résumé officiel… ne le dit pas » | constat sur la page lue |
| « L'enquête ne s'arrête pas au logiciel. Elle examine aussi… » | f15 |
| « Ces 296 montants sont tous des multiples de 1 000 » | mesuré (relevé) |

## Corrections (relecture 1) — 27 décembre 2026

Version d'avant : `brouillons/v1.mdx`.

### Appliqué
- Horizon : la phrase se limite au résumé lu, daté de juillet 2025 (date tirée de l'URL du document) ; titre complet dans la note.
- `code .`, enregistrement avec `Ctrl+S`, changement de nom dans `mkdir` et `cd`.
- Régression : une phrase annonce l'autre sens en machine learning. Elle remplace « Le mot évoque un retour en arrière ».
- Les 296 montants sont tous des multiples de 1 000 : expliqué, et remesuré. Sur les 499 501 montants entiers de 500 à 500 000, on retrouve ces 296 et aucun autre.
- Mini-exercice 1 : état de départ et question ouverte. Mini-exercice 2 : sortie datée, résultat attendu après correction (trois `OK`, relevé).
- « elle peut sauter un montant » au lieu d'une affirmation.
- Quatre phrases redondantes retirées pour garder une marge sous 2 000 mots.
- Gestes rejoués avec les fichiers extraits de la leçon ; relevé complété.

### Autrement, ou ailleurs
- Schéma : pas de couleurs plus claires (contraste perdu sur fond clair). Cases claires opaques et texte foncé, selon la règle du chapitre. Rendus regardés à 360 px, fond clair et fond sombre.
- Raccord avec la leçon 2 : corrigé dans la leçon 2 (décision de l'intégrateur).
- Glossaire : l'intégrateur complète « test » et crée « régression ».

### Doutes
- `source`, `mkdir`, `cd` et `code .` n'ont pas été rejoués sous Ubuntu.

## Glossaire proposé

« test automatique » : pas de nouvelle entrée, l'entrée « test » est complétée.

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| régression (la) | B | *regression* | 1. En test : défaut apparu après une modification, quand quelque chose qui marchait avant ne marche plus. 2. En machine learning : prédire un nombre à partir de données | — | 0.3 |
| test (le) | B | *test*, test automatique (*automated test*) | Code qui vérifie automatiquement qu'un autre code fait ce qu'il doit faire | — | 0.3 |
