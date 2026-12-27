# Journal de fabrication — `0.3/methode-debogage`

## Recherche — 27 décembre 2026

### Décisions
- Deux pages, déjà lues avec `lire_page.py` par l'intégrateur et relues ici dans `fabrication/pages/` : MIT 6.031 « Reading 13: Debugging » (0360b191296a3d75) et Eric Lippert « How to debug small programs » (e3689f61dca9f3d7).
- Les règles communes disent « pas de licence libre relevée » pour le MIT. Le bas de la page dit pourtant : « This work is licensed under CC BY-SA 4.0. » C'est cette licence qui est notée dans `sources.yaml`. La leçon résume et ne traduit pas.
- Lippert : aucune licence relevée dans la page, notée « inconnue ».

### Écarté
- Aucune recherche web nouvelle : ces deux pages couvrent les six questions.
- Les livres de Zeller et d'Agans, cités par le MIT : non lus, donc non cités.

### Doutes
- aucun.

## Extraction — 27 décembre 2026

### Décisions
- 20 faits, citations recopiées du texte gardé dans `fabrication/pages/`.

### Écarté
- Le découpage par « slicing », les assertions comme sondes, l'échange de composants : trop pour une leçon.

### Doutes
- aucun.

## Plan — 27 décembre 2026

### Décisions
- La liste par défaut partagée est connue du module 0.1 (chapitre 10, `defaut-modifiable`). La leçon le dit avant l'enquête : l'idée d'Awa devient une hypothèse à prouver.
- La première hypothèse (le calcul) est raisonnable, car ce code est récent. Son rejet écarte la moitié du trajet : c'est ce que la leçon veut montrer.
- L'hypothèse 3 est vérifiée par une observation (`first is second`), pas par une réparation : le MIT déconseille d'essayer une correction en guise d'expérience.

### Écarté
- Passer `[]` à l'appel comme expérience : ce serait déjà une réparation.
- Dérouler `git bisect`, pdb ou `logging` : un renvoi en une phrase.

### Doutes
- aucun.

## Rédaction — 27 décembre 2026

### Décisions
- Relevés : macOS, Python 3.14.8, pytest 9.0.3, `COLUMNS=80`, `NO_COLOR=1`, `PYTHONDONTWRITEBYTECODE=1`. Un script tire les fichiers du texte de la leçon et rejoue les gestes dans l'ordre, dans un dossier neuf. Sorties dans `audits/releves/rejeu-de-la-lecon.txt` (dossier remplacé par `/home/awa/frais-methode-debogage`, `platform darwin` conservé). La leçon ne montre ni chemin ni plateforme.
- `find_big` porte la même faute, pour que l'étape 8 trouve quelque chose. Sa correction retire le paramètre, car aucun appel ne le donne.
- Les prénoms des clients sont inventés ; Salif est évité, comme le demandent les règles du chapitre 1.
- Premier jet mesuré par `contenu.py` à 2 043 mots, puis raccourci.
- Schéma : une seule couleur, donc pas de légende. Regardé en image avec `rsvg-convert`, pas dans la plateforme.
- Outils ouverts : le début de `sources.py` et la partie longueur de `contenu.py`, pour savoir ce qui est mesuré. Rien n'a été adapté au détecteur, sauf les commentaires MDX raccourcis, car ils comptent comme des mots.

### Écarté
- Montrer le rapport entier de pytest pour le test rouge : la lecture d'un échec est en leçon 1.3.

### Doutes
- Les renvois aux leçons 3.2, 3.3 et 3.4 suivent les périmètres des règles communes : je ne les ai pas lues. La leçon 3.1 a été lue à la correction : « couper le trajet en deux » y est bien enseigné.
- Rien n'a été relevé sous Ubuntu ni avec Python 3.12. Aucune différence n'est attendue dans les sorties montrées.
- L'encadré « Rien ne change » s'appuie sur f17 et sur une déduction. Seule la différence entre `python` et pytest est relevée (16b, 16c).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Le cœur, de 3 à 6, est la méthode scientifique… » | f1, f7, f10 |
| « Reproduire… Réduire… » | f2 |
| « Parfois, le traceback suffit pour trouver la faute » | f5 ; leçon 3.1 |
| « une explication possible, en accord avec tous les faits » | f21 |
| « si tu cherches sans méthode depuis 10 minutes… » | f4 |
| « Tu vas souvent relancer ce cas : il doit être petit » | f3 |
| « Le bilan du soir devient juste » (seul) | relevé 2 |
| Sorties de `complaint.py` et `small.py` | relevés 1 et 3 |
| « Le code ancien et bien testé est probablement plus sûr… » | f6 |
| « L'hypothèse 1 est rejetée » | relevé 4 ; f10 |
| « Une bonne expérience observe d'abord… » | f8 |
| « Une réparation essayée trop tôt peut seulement masquer… » | f9 |
| Hypothèses 2 et 3 | relevés 5 et 6 |
| « Python crée la liste par défaut une seule fois… » | module 0.1, chapitre 10 |
| « Ta mémoire perd vite le fil… » | f11 |
| « Note aussi les autres bugs que tu croises… » | f12 |
| `1 failed`, `1 passed`, `2 passed` | relevés 7, 10 et 15 |
| « Reviens aussi à la plainte de départ » | f14 ; relevé 11 |
| « Une faute écrite une fois l'est peut-être ailleurs » | f13 ; relevé 13 |
| « Il est rouge : Aïcha est encore là » | relevé 14 |
| « Eric Lippert… prévient que sa propre méthode… » | f20 |
| « Certains bugs se reproduisent mal… » | f15 |
| « Explique chaque ligne à voix haute… » | f18, f19 |
| « avec la fatigue, on cherche mal » | f16 |
| « Le test du bilan passe », `[('Brice', 7000)]` | relevés 8 et 9 |
| « le code qui tourne n'est pas celui que tu lis » | f17 ; déduction pour les deux causes données |
| « pytest cache les `print` d'un test vert » | relevés 16b et 16c |
| « Un dictionnaire `={}` échapperait à cette recherche » | déduction du motif `=\[` |
| Mini-exercice 2 | relevés 17 à 22 |

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| reproduire un bug | B | *to reproduce*, « repro » | Trouver des gestes précis qui font apparaître le bug à chaque fois | — | 0.3 |
| hypothèse (la) | B | *hypothesis* | En débogage : explication possible d'un bug, en accord avec les faits, qui annonce ce qu'une expérience va montrer | — | 0.3 |
| rubber duck debugging (le) | A | méthode du canard en plastique | Expliquer son code ligne par ligne, à voix haute, à un objet ou à une personne, pour trouver l'endroit qui ne va pas | « reu-beur dok » | 0.3 |

La prononciation est une approximation de l'auteur.

## Corrections après relecture expert — 27 décembre 2026

Rapport : `audits/relecture-1-expert.md`. Version relue : `brouillons/v1.mdx`. Aucun point refusé.

- **I1** : l'encadré « Rien ne change » dit de relancer avec `python`, car pytest cache les `print` d'un test vert (relevés 16b et 16c).
- **I2** : « Parfois, le traceback suffit… ». Leçon 3.1 relue : elle dit que le traceback montre où ça casse, pas toujours où est le bug. Les deux phrases s'accordent.
- **I3** : ce qui manque est un résultat annoncé, et non la possibilité d'être contredit (texte et solution de l'exercice 1).
- **I4** : `build_report` compte les transferts dans sa boucle. L'hypothèse 1 redevient défendable avant l'expérience.
- **I5** : l'exercice 2 dit où placer le petit cas, annonce un extrait et fait remettre la liste complète. Le relevé 19 suit maintenant ces gestes.
- **I6** : colonne « Expérience » dans le carnet.
- **Coupes** : les six proposées sont faites.
- **M1** : le petit cas (Aïcha, puis Brice) est tiré de la plainte. Nouveaux relevés : 2024 avant correction, 1177 après.
- **M2 à M8** : appliqués. M6 ajoute le fait f21. En M3, la phrase commence par « C'est la même liste ».
- **M9** : texte de la flèche en `#64748b`, image regardée à 360 px sur fond blanc et sur `#111827`.
- **M10** : *rubber duck debugging* ajouté au « Glossaire proposé » ; `docs/glossaire.md` non touché.
- Toute la leçon a été rejouée après correction (`audits/releves/rejeu-de-la-lecon.txt`).
