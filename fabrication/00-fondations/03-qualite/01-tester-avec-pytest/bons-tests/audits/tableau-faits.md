# Tableau des faits — bons-tests

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Des mots comme « au moins » ou « de… à… » peuvent être mal compris. | `istqb-bva` | f9 | using phrases such as: "at least", "at most", "less than", "more than", "from x to y", "between x and y", etc., which might be misinterpreted. | 86% |
| | |  | f7 | 3-value BVA is more rigorous than 2-value BVA as it may detect defects overlooked by 2-value BVA. | 14% |
| 2 | Les testeurs découpent ainsi les données en familles, et cherchent à vérifier au moins une valeur par famille. | `istqb-fondation-fr` | f2 | les cas de test doivent couvrir toutes les partitions identifiées (y compris les partitions invalides) en utilisant au moins une valeur de chaque partition. | 30% |
| | |  | f1 | Les partitions d'équivalence divisent les données en partitions (également connues sous le nom de classes d'équivalence) de telle sorte que tous les éléments d'une partition donnée sont supposés être traités de la même … | 20% |
| 3 | Le comportement au bord d'une famille risque plus d'être faux qu'au milieu. | `istqb-fondation-fr` | f3 | Le comportement aux limites des partitions d'équivalence est plus susceptible d'être incorrect que le comportement à l'intérieur des partitions. | 67% |
| | |  | f1 | Les partitions d'équivalence divisent les données en partitions (également connues sous le nom de classes d'équivalence) de telle sorte que tous les éléments d'une partition donnée sont supposés être traités de la même … | 11% |
| 4 | Pour chaque bord, tu testes la dernière valeur d'une famille et la première de la suivante. | `istqb-bva` | f6 | for each boundary value there are two coverage items: this boundary value and its closest neighbor belonging to the adjacent partition. | 33% |
| | |  | f7 | 3-value BVA is more rigorous than 2-value BVA as it may detect defects overlooked by 2-value BVA. | 11% |
| 5 | Les valeurs 10 et 11 donnent la bonne réponse, et seul 9 montre l'erreur. | `istqb-bva` | f6 | for each boundary value there are two coverage items: this boundary value and its closest neighbor belonging to the adjacent partition. | 14% |
| | |  | f7 | 3-value BVA is more rigorous than 2-value BVA as it may detect defects overlooked by 2-value BVA. | 14% |
| 6 | Sinon, un échec peut en cacher un autre. | `istqb-fondation-fr` | f4 | Lorsque des partitions d'équivalence invalides sont utilisées dans des cas de test, elles doivent être testées individuellement | 40% |
| | |  | f18 | afin de s'assurer que les défaillances ne sont pas masquées. | 20% |
| 7 | C'est une règle utile : un test, un comportement. | `google-unit-tests` | f10 | Each test should cover only a single behavior | 40% |
| | |  | f11 | it will often be the first or only token visible in failure reports | 20% |
| 8 | Un bon nom résume l'action et le résultat attendu. | `google-unit-tests` | f12 | A good name describes both the actions that are being taken on a system and the expected outcome. | 83% |
| | |  | f11 | it will often be the first or only token visible in failure reports | 17% |
| 9 | Si ton nom contient « and », tu testes sans doute deux comportements. | `google-unit-tests` | f13 | if you need to use the word "and" in a test name, there’s a good chance that you’re actually testing multiple behaviors | 50% |
| | |  | f11 | it will often be the first or only token visible in failure reports | 17% |
| 10 | S'ils restent tous verts, il manque un cas ou une vérification. | `thoughtworks-mutation` | f17 | If tests pass despite the code change, the mutation survives, revealing gaps in test coverage or assertion quality. | 29% |
| | |  | f16 | introducing small, artificial bugs into application code and verifying that at least one test fails. | 0% |
| 11 | Un test sans calcul se vérifie d'un coup d'œil. | `google-unit-tests` | f14 | it is obvious that a test is doing the correct thing just from glancing at it. | 83% |
| | |  | f10 | Each test should cover only a single behavior | 17% |

## Termes en gras absents du glossaire

- Symptôme.
- Cause.
- Correction.

## Sorties de commande sans date de relevé

- aucune
