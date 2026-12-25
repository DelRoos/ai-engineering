# Tableau des faits — jq

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Sur Ubuntu 24.04 ( ), le paquet pèse 64,2 ko à télécharger (113,0 ko installé, 20 décembre 2026). | `ubuntu-pkg-jq` | f16 | lightweight and flexible command-line JSON processor | 75% |
| 2 | ### Comment lit, filtre et écrit Par défaut, lit un flux de valeurs JSON depuis l'entrée standard (**stdin**). | `ubuntu-man-jq` | f14 | jq can accept text input as well, but by default, jq reads a stream of JSON entities (including numbers and other literals) from stdin. | 42% |
| | |  | f15 | One or more files may be specified, in which case jq will read input from those instead. | 17% |
| 3 | Tu peux aussi lui passer un ou plusieurs noms de fichiers en argument. | `ubuntu-man-jq` | f14 | jq can accept text input as well, but by default, jq reads a stream of JSON entities (including numbers and other literals) from stdin. | 75% |
| | |  | f15 | One or more files may be specified, in which case jq will read input from those instead. | 38% |
| 4 | Il applique ensuite un **filtre** à chaque valeur reçue et écrit le résultat sur la sortie standard (**stdout**). | `jq-manual` | f2 | jq filters run on a stream of JSON data. The input to jq is parsed as a sequence of whitespace-separated JSON values which are passed through the provided filter one at a time. The output(s) of the filter are written to… | 27% |
| | |  | f11 | With this option, if the filter's result is a string then it will be written directly to standard output rather than being formatted as a JSON string with quotes. This can be useful for making jq filters talk to non-JSO… | 27% |
| 5 | Dans un **shell** comme , entoure toujours ton filtre de guillemets simples ( ). | `jq-manual` | f4 | As a general rule it's best to always quote (with single-quote characters on Unix shells) the jq program, as too many characters with special meaning to jq are also shell meta-characters. | 71% |
| | |  | f6 | A filter of the form .foo.bar is equivalent to .foo \| .bar. | 43% |
| 6 | Le filtre le plus simple est le point , appelé filtre identité. | `jq-manual` | f3 | The simplest and most common filter (or jq program) is ., which is the identity operator, copying the inputs of the jq processor to the output stream. Because the default behavior of the jq processor is to read JSON tex… | 40% |
| | |  | f1 | A jq program is a "filter": it takes an input, and produces an output. | 20% |
| 7 | Par défaut, indente la sortie et ajoute des retours à la ligne : c'est le **pretty-print** (affichage mis en forme). | `jq-manual` | f2 | jq filters run on a stream of JSON data. The input to jq is parsed as a sequence of whitespace-separated JSON values which are passed through the provided filter one at a time. The output(s) of the filter are written to… | 25% |
| | |  | f3 | The simplest and most common filter (or jq program) is ., which is the identity operator, copying the inputs of the jq processor to the output stream. Because the default behavior of the jq processor is to read JSON tex… | 25% |
| 8 | Sur l'objet , le filtre lit la clé . | `jq-manual` | f1 | A jq program is a "filter": it takes an input, and produces an output. | 25% |
| | |  | f2 | jq filters run on a stream of JSON data. The input to jq is parsed as a sequence of whitespace-separated JSON values which are passed through the provided filter one at a time. The output(s) of the filter are written to… | 25% |
| 9 | Si la clé n'existe pas, ne plante pas : il renvoie ** ** (valeur absente en JSON). | `jq-manual` | f5 | When given a JSON object (aka dictionary or hash) as input, .foo produces the value at the key "foo" if the key is present, or null otherwise. | 57% |
| | |  | f13 | The length of an array is the number of elements. | 43% |
| 10 | Tu peux enchaîner deux clés avec , ce qui lit puis . | `jq-manual` | f2 | jq filters run on a stream of JSON data. The input to jq is parsed as a sequence of whitespace-separated JSON values which are passed through the provided filter one at a time. The output(s) of the filter are written to… | 17% |
| | |  | f6 | A filter of the form .foo.bar is equivalent to .foo \| .bar. | 17% |
| 11 | On écrit alors . | `jq-manual` | f2 | jq filters run on a stream of JSON data. The input to jq is parsed as a sequence of whitespace-separated JSON values which are passed through the provided filter one at a time. The output(s) of the filter are written to… | 50% |
| | |  | f11 | With this option, if the filter's result is a string then it will be written directly to standard output rather than being formatted as a JSON string with quotes. This can be useful for making jq filters talk to non-JSO… | 50% |
| 12 | Si tu demandes un indice qui dépasse la taille du tableau, renvoie . | `jq-manual` | f8 | If you use the .[index] syntax, but omit the index entirely, it will return all of the elements of an array. Running .[] with the input [1,2,3] will produce the numbers as three separate results, rather than as a single… | 33% |
| | |  | f13 | The length of an array is the number of elements. | 33% |
| 13 | Sur un objet, renvoie toutes ses valeurs les unes après les autres. | `jq-manual` | f8 | If you use the .[index] syntax, but omit the index entirely, it will return all of the elements of an array. Running .[] with the input [1,2,3] will produce the numbers as three separate results, rather than as a single… | 57% |
| | |  | f5 | When given a JSON object (aka dictionary or hash) as input, .foo produces the value at the key "foo" if the key is present, or null otherwise. | 29% |
| 14 | ### Enchaîner, filtrer, compter et afficher sans guillemets À l'intérieur des guillemets simples, le pipe interne relie deux filtres . | `jq-manual` | f4 | As a general rule it's best to always quote (with single-quote characters on Unix shells) the jq program, as too many characters with special meaning to jq are also shell meta-characters. | 17% |
| | |  | f9 | The \| operator combines two filters by feeding the output(s) of the one on the left into the input of the one on the right. It's similar to the Unix shell's pipe, if you're used to that. | 17% |
| 15 | Il fonctionne comme le pipe du terminal : la sortie du filtre de gauche devient l'entrée du filtre de droite. | `jq-manual` | f9 | The \| operator combines two filters by feeding the output(s) of the one on the left into the input of the one on the right. It's similar to the Unix shell's pipe, if you're used to that. | 40% |
| | |  | f3 | The simplest and most common filter (or jq program) is ., which is the identity operator, copying the inputs of the jq processor to the output stream. Because the default behavior of the jq processor is to read JSON tex… | 30% |
| 16 | Si le filtre de gauche produit plusieurs valeurs (avec ), le filtre de droite tourne sur chacune d'elles. | `jq-manual` | f9 | The \| operator combines two filters by feeding the output(s) of the one on the left into the input of the one on the right. It's similar to the Unix shell's pipe, if you're used to that. | 56% |
| | |  | f1 | A jq program is a "filter": it takes an input, and produces an output. | 22% |
| 17 | Par exemple, lit le champ de chaque élément du tableau. | `jq-manual` | f10 | If the one on the left produces multiple results, the one on the right will be run for each of those results. So, the expression .[] \| .foo retrieves the "foo" field of each element of the input array. | 67% |
| | |  | f2 | jq filters run on a stream of JSON data. The input to jq is parsed as a sequence of whitespace-separated JSON values which are passed through the provided filter one at a time. The output(s) of the filter are written to… | 17% |
| 18 | Pour ne garder que certains éléments, place la fonction dans ton filtre. | `jq-manual` | f1 | A jq program is a "filter": it takes an input, and produces an output. | 17% |
| | |  | f3 | The simplest and most common filter (or jq program) is ., which is the identity operator, copying the inputs of the jq processor to the output stream. Because the default behavior of the jq processor is to read JSON tex… | 17% |
| 19 | Elle laisse passer l'élément inchangé si la condition vaut , et ne produit rien sinon. | `jq-manual` | f12 | The function select(f) produces its input unchanged if f returns true for that input, and produces no output otherwise. | 67% |
| | |  | f1 | A jq program is a "filter": it takes an input, and produces an output. | 11% |
| 20 | Sur , elle renvoie , mais elle provoque une erreur sur un booléen ( ou ). | `jq-manual` | f13 | The length of an array is the number of elements. | 60% |
| | |  | f5 | When given a JSON object (aka dictionary or hash) as input, .foo produces the value at the key "foo" if the key is present, or null otherwise. | 20% |
| 21 | Pour envoyer ce texte vers ou , ajoute l'option ( ). | `jq-manual` | f3 | The simplest and most common filter (or jq program) is ., which is the identity operator, copying the inputs of the jq processor to the output stream. Because the default behavior of the jq processor is to read JSON tex… | 20% |
| | |  | f11 | With this option, if the filter's result is a string then it will be written directly to standard output rather than being formatted as a JSON string with quotes. This can be useful for making jq filters talk to non-JSO… | 20% |
| 22 | Elle écrit les chaînes directement sur sans guillemets. | `jq-manual` | f11 | With this option, if the filter's result is a string then it will be written directly to standard output rather than being formatted as a JSON string with quotes. This can be useful for making jq filters talk to non-JSO… | 100% |
| | |  | f2 | jq filters run on a stream of JSON data. The input to jq is parsed as a sequence of whitespace-separated JSON values which are passed through the provided filter one at a time. The output(s) of the filter are written to… | 25% |
| 23 | Sortie relevée le 23 décembre 2026 (vérifiée d'après le manuel officiel 1.8) : Maintenant, Koffi veut uniquement la liste des noms de produits, sans guillemets, pour la copier dans un rapport. | `jq-manual` | f1 | A jq program is a "filter": it takes an input, and produces an output. | 6% |
| | |  | f2 | jq filters run on a stream of JSON data. The input to jq is parsed as a sequence of whitespace-separated JSON values which are passed through the provided filter one at a time. The output(s) of the filter are written to… | 6% |
| 24 | Sortie relevée le 23 décembre 2026 (vérifiée d'après le manuel officiel 1.8) : L'option a retiré les guillemets autour des deux chaînes. | `jq-manual` | f11 | With this option, if the filter's result is a string then it will be written directly to standard output rather than being formatted as a JSON string with quotes. This can be useful for making jq filters talk to non-JSO… | 29% |
| | |  | f1 | A jq program is a "filter": it takes an input, and produces an output. | 7% |
| 25 | Sortie relevée le 23 décembre 2026 (vérifiée d'après le manuel officiel 1.8) : Seul pèse 60 kg et passe le filtre . | `jq-manual` | f1 | A jq program is a "filter": it takes an input, and produces an output. | 17% |
| | |  | f3 | The simplest and most common filter (or jq program) is ., which is the identity operator, copying the inputs of the jq processor to the output stream. Because the default behavior of the jq processor is to read JSON tex… | 17% |
| 26 | Sortie relevée le 23 décembre 2026 (vérifiée d'après le manuel officiel 1.8) : Comme est un tableau de 2 objets, renvoie . | `jq-manual` | f8 | If you use the .[index] syntax, but omit the index entirely, it will return all of the elements of an array. Running .[] with the input [1,2,3] will produce the numbers as three separate results, rather than as a single… | 25% |
| | |  | f13 | The length of an array is the number of elements. | 17% |
| 27 | Sortie relevée le 23 décembre 2026 (vérifiée d'après le manuel officiel 1.8) : Koffi demande maintenant un champ absent, comme . | `jq-manual` | f1 | A jq program is a "filter": it takes an input, and produces an output. | 7% |
| | |  | f2 | jq filters run on a stream of JSON data. The input to jq is parsed as a sequence of whitespace-separated JSON values which are passed through the provided filter one at a time. The output(s) of the filter are written to… | 7% |
| 28 | Sortie relevée le 23 décembre 2026 (vérifiée d'après le manuel officiel 1.8) : **Symptôme :** Tu tapes . | `jq-manual` | f1 | A jq program is a "filter": it takes an input, and produces an output. | 10% |
| | |  | f2 | jq filters run on a stream of JSON data. The input to jq is parsed as a sequence of whitespace-separated JSON values which are passed through the provided filter one at a time. The output(s) of the filter are written to… | 10% |
| 29 | **Correction :** Entoure toujours tout le filtre avec des guillemets simples : **Symptôme :** Tu tapes et affiche l'erreur . | `jq-manual` | f4 | As a general rule it's best to always quote (with single-quote characters on Unix shells) the jq program, as too many characters with special meaning to jq are also shell meta-characters. | 27% |
| | |  | f6 | A filter of the form .foo.bar is equivalent to .foo \| .bar. | 18% |
| 30 | #### À retenir - s'installe avec et lit du JSON depuis ou un fichier. | `ubuntu-man-jq` | f14 | jq can accept text input as well, but by default, jq reads a stream of JSON entities (including numbers and other literals) from stdin. | 50% |
| | |  | f15 | One or more files may be specified, in which case jq will read input from those instead. | 33% |
| 31 | - Entoure toujours le filtre de guillemets simples ( ), et utilise pour valider et formater le JSON. | `jq-manual` | f3 | The simplest and most common filter (or jq program) is ., which is the identity operator, copying the inputs of the jq processor to the output stream. Because the default behavior of the jq processor is to read JSON tex… | 44% |
| | |  | f4 | As a general rule it's best to always quote (with single-quote characters on Unix shells) the jq program, as too many characters with special meaning to jq are also shell meta-characters. | 33% |
| 32 | - lit une clé ( si absente), lit le premier élément et déplie tout. | `jq-manual` | f2 | jq filters run on a stream of JSON data. The input to jq is parsed as a sequence of whitespace-separated JSON values which are passed through the provided filter one at a time. The output(s) of the filter are written to… | 14% |
| | |  | f5 | When given a JSON object (aka dictionary or hash) as input, .foo produces the value at the key "foo" if the key is present, or null otherwise. | 14% |
| 33 | filtre, compte les éléments et retire les guillemets. | `jq-manual` | f4 | As a general rule it's best to always quote (with single-quote characters on Unix shells) the jq program, as too many characters with special meaning to jq are also shell meta-characters. | 40% |
| | |  | f6 | A filter of the form .foo.bar is equivalent to .foo \| .bar. | 40% |

## Termes en gras absents du glossaire

- JSON
- pretty-print
- `null`

## Sorties de commande sans date de relevé

- aucune
