# Journal de fabrication — `0.3/parametrize`

## Recherche — 27 décembre 2026

### Décisions
- Documentation de pytest 9.0.x : guide `how-to/parametrize`, exemples `example/parametrize` (identifiants), API Reference (arguments du décorateur, collecte) et `how-to/fixtures` (recherche par nom).
- Manuel de Bash pour les crochets sans guillemets, page déjà lue le 18 décembre 2026 pour la leçon `jokers` (0.2).

### Écarté
- Article de Ned Batchelder (« Starting with pytest's parametrize », août 2025) : lu, clair, mais il n'apporte aucun fait absent de la doc.
- `how-to/subtests` (nouveau dans pytest 9.0) : lu. C'est une autre façon de voir tous les échecs d'une boucle. Hors périmètre, non cité dans la leçon.
- Tutoriels trouvés par la recherche en français : sources secondaires, non lues.

### Doutes
- aucun

## Plan — 27 décembre 2026

### Décisions
- Panne unique pour la boucle et pour `parametrize` : `return fee` (minimum oublié), déjà dans le tableau des dégâts de `bons-tests`. Elle casse 500 et 1 000, pas les quatre autres : l'ensemble des échecs désigne la cause, ce que la boucle ne montre pas.
- Les six montants sont ceux de `bons-tests` ; 499 et 500 001 viennent de `pytest-raises`.
- Le mini-exercice 2 reprend la règle de retrait du mini-exercice 1 de `bons-tests`, réécrite en entier pour rester autonome.

### Écarté
- `ids=` : une liste de noms séparée des données ; `pytest.param` suffit.
- `indirect`, `pytest_generate_tests`, `marks=` : hors niveau ou hors périmètre.

### Doutes
- aucun

## Rédaction — 27 décembre 2026

### Décisions
- Relevés avec Python 3.14.8 et pytest 9.0.3, `COLUMNS=80`, `NO_COLOR=1`, `PYTHONDONTWRITEBYTECODE=1`. Un script extrait les blocs de la leçon et rejoue les gestes dans l'ordre, dans un dossier neuf. Il vérifie aussi que chaque ligne des blocs `text` existe dans un relevé, durées mises à part.
- Dans `audits/releves/`, les lignes `platform` et `rootdir` sont remplacées par « (retiré) ». La leçon ne les montre pas. Relevés faits sous macOS.
- Guillemets : essayé sans, sous bash (la commande marche) et sous zsh (`no matches found`). La leçon dit donc « souvent », et ne présente pas les guillemets comme obligatoires sous Ubuntu.
- L'accent dans un identifiant est relevé (`7-accents.txt`).
- « Quand ne pas paramétrer » est un conseil de la formation, sans renvoi.

### Écarté
- Une preuve de la liste modifiable partagée dans le tableau : la leçon sur les fixtures montre déjà ce piège.

### Doutes
- aucun

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Un `assert` qui échoue lève une erreur… » ; « Les montants suivants ne sont jamais essayés » | relevé `2-boucle-rouge.txt` et cours 0.1 |
| « Il reçoit deux arguments » : noms, puis valeurs | f1, f3 |
| « Pendant la collecte, il lit la liste… » | f5 |
| « Il fabrique un test par ligne » | f4, relevé `3-parametrize-rouge.txt` |
| « Il donne à chacun un nom, fabriqué avec ses valeurs » | f6, f8 |
| « Un échec arrête ce test-là, pas les autres » | relevé `3-parametrize-rouge.txt` |
| « pytest ne photocopie pas les valeurs… » | f11 |
| « Pytest colle les valeurs avec un tiret » | f9 |
| « Si aucun fichier ne correspond, Bash laisse le texte tel quel » | f14, relevé `16-bash-sans-guillemets.txt` |
| « un autre shell, comme zsh, peut refuser » | relevé `15-zsh-sans-guillemets.txt` |
| « Le nom reste ainsi à côté des données » | f10 |
| « La liste contient alors de simples valeurs, sans tuple » | f2 |
| « L'option `-k` cherche aussi dans ces noms » ; deux tests | f7, relevé `6-k-minimum-fee.txt` |
| « Par défaut, pytest remplace les caractères accentués par un code » | f12, relevé `7-accents.txt` |
| « Si son nom est dans le décorateur, la valeur vient du tableau » | relevé `8-fixture.txt` (déduction) |
| « Sinon, il cherche une fixture de ce nom » | f15 |
| « Chaque cas est un test à part, donc il reçoit une liste neuve » | relevé `8-fixture.txt` (déduction) |
| « pytest essaie alors toutes les combinaisons » | f13 |
| Messages des deux encadrés d'erreur | relevés `9-…`, `10-…`, `11-…` |
| Résultats des mini-exercices | relevés `12-…`, `12b-…`, `13-…`, `14-…` |
| Frais, limites, règle de retrait | règles fictives, calcul exécuté |

## Glossaire proposé

| Terme | Cat. | Se dit aussi | Définition courte | Prononciation | Module |
| --- | --- | --- | --- | --- | --- |
| `parametrize` | A | paramétrer un test | Décorateur de pytest (`@pytest.mark.parametrize`) qui lance une même fonction de test une fois par ligne d'un tableau de valeurs, avec un résultat par ligne | « pa-ra-mé-traïz » | 0.3 |
| identifiant de test (le) | B | *test ID* | Texte entre crochets, à la fin du node id, qui distingue chaque cas d'un test paramétré (`test_fee[500-50]`) | — | 0.3 |

## Corrections (relecture 1) — 27 décembre 2026

### Appliqué
- **Majeurs** : mécanisme du piège de la liste partagée expliqué (f17, relevé `18-partage.txt`) ; préparation du dossier complétée ; origine de la règle de retrait dite, avec « montants entiers » ; nom oublié dans le décorateur (`fixture 'expected' not found`, relevé `17-oubli.txt`).
- **Mineurs** : Salif ; « cas limite » pour 4 546 ; encadrés d'erreur à lire sans taper, avec la commande ; sept lignes à corriger ; identifiant fait des valeurs pour des nombres et des textes ; « par défaut » pour Bash ; zsh sourcé (Apple, f16) et message daté ; « Ici, il reçoit deux arguments » ; tuple à un élément (relevé `19-tuple.txt`) ; phrase avant le schéma ; `[:]` rappelé.
- Schéma : textes foncés, cases claires opaques, fond clair.
- « pytest » en minuscules partout.
- Dans les relevés 17 à 19, le dossier temporaire est remplacé par `/home/awa/frais-parametrize`.

### Refusé
- Rien.

### Affirmations ajoutées

| Phrase (début) | Fait ou règle |
| --- | --- |
| « si deux lignes citent la même liste… » | f17, relevé `18-partage.txt` |
| « zsh, le shell par défaut des Mac depuis macOS 10.15 » | f16 (nouveaux comptes) |
| « Avec `(499,)`, `amount` recevrait le tuple entier… » | relevé `19-tuple.txt` |
| « pytest répond `fixture 'expected' not found` » | relevé `17-oubli.txt` |
