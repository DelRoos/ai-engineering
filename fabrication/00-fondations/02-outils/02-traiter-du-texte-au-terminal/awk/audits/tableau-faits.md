# Tableau des faits — awk

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | ### Le modèle La commande lit un fichier passé en argument, ou bien son entrée standard (**stdin**). | `man-mawk` | f1 | An AWK program is a sequence of pattern {action} pairs and function definitions. Short programs are entered on the command line usually enclosed in ' ' to avoid shell interpretation. Longer programs can be read in from … | 40% |
| | |  | f13 | writes expr1 OFS expr2 OFS ... exprn ORS to standard output. | 20% |
| 2 | Elle avance ligne par ligne, du début jusqu'à la fin. | `man-mawk` | f13 | writes expr1 OFS expr2 OFS ... exprn ORS to standard output. | 40% |
| | |  | f2 | Initially, RS = “\n” and records are synonymous with lines. Each record is compared against each pattern and if it matches, the program text for {action} is executed. | 20% |
| 3 | Par défaut, une ligne correspond à un **enregistrement** (*record*). | `man-mawk` | f2 | Initially, RS = “\n” and records are synonymous with lines. Each record is compared against each pattern and if it matches, the program text for {action} is executed. | 100% |
| | |  | f13 | writes expr1 OFS expr2 OFS ... exprn ORS to standard output. | 20% |
| 4 | Un programme s'écrit comme une suite de règles de la forme . | `man-mawk` | f1 | An AWK program is a sequence of pattern {action} pairs and function definitions. Short programs are entered on the command line usually enclosed in ' ' to avoid shell interpretation. Longer programs can be read in from … | 33% |
| | |  | f2 | Initially, RS = “\n” and records are synonymous with lines. Each record is compared against each pattern and if it matches, the program text for {action} is executed. | 0% |
| 5 | On entoure ce programme d'apostrophes dans le terminal. | `man-mawk` | f1 | An AWK program is a sequence of pattern {action} pairs and function definitions. Short programs are entered on the command line usually enclosed in ' ' to avoid shell interpretation. Longer programs can be read in from … | 25% |
| | |  | f2 | Initially, RS = “\n” and records are synonymous with lines. Each record is compared against each pattern and if it matches, the program text for {action} is executed. | 0% |
| 6 | Ces apostrophes empêchent le shell d'interpréter les symboles avant de lancer . | `man-mawk` | f1 | An AWK program is a sequence of pattern {action} pairs and function definitions. Short programs are entered on the command line usually enclosed in ' ' to avoid shell interpretation. Longer programs can be read in from … | 29% |
| | |  | f2 | Initially, RS = “\n” and records are synonymous with lines. Each record is compared against each pattern and if it matches, the program text for {action} is executed. | 0% |
| 7 | Pour chaque ligne lue, vérifie si le est vrai. | `man-mawk` | f2 | Initially, RS = “\n” and records are synonymous with lines. Each record is compared against each pattern and if it matches, the program text for {action} is executed. | 40% |
| | |  | f13 | writes expr1 OFS expr2 OFS ... exprn ORS to standard output. | 20% |
| 8 | Si oui, il exécute le bloc entre accolades. | `man-mawk` | f1 | An AWK program is a sequence of pattern {action} pairs and function definitions. Short programs are entered on the command line usually enclosed in ' ' to avoid shell interpretation. Longer programs can be read in from … | 20% |
| | |  | f15 | logical or \|\| logical and && | 20% |
| 9 | Si tu ne mets aucun , considère la règle vraie pour toutes les lignes. | `gawk-patterns` | f3 | The empty pattern matches every input record. | 14% |
| 10 | ### Lire les colonnes : , , , et Dès qu' lit une ligne, il place la ligne entière dans la variable . | `gawk-fields` | f4 | By default, fields are separated by whitespace, like words in a line. Whitespace in awk means any string of one or more spaces, TABs, or newlines; | 11% |
| | |  | f5 | Thus, $1 refers to the first field, $2 to the second, and so on. | 11% |
| 11 | En même temps, il découpe cette ligne en morceaux appelés **champs** (*fields*). | `gawk-fields` | f4 | By default, fields are separated by whitespace, like words in a line. Whitespace in awk means any string of one or more spaces, TABs, or newlines; | 50% |
| | |  | f5 | Thus, $1 refers to the first field, $2 to the second, and so on. | 25% |
| 12 | Chaque champ est accessible par son numéro : pour le premier, pour le deuxième, pour le troisième. | `gawk-fields` | f5 | Thus, $1 refers to the first field, $2 to the second, and so on. | 43% |
| | |  | f4 | By default, fields are separated by whitespace, like words in a line. Whitespace in awk means any string of one or more spaces, TABs, or newlines; | 14% |
| 13 | met aussi à jour deux compteurs très pratiques à chaque ligne : - (*Number of Records*) contient le numéro de la ligne en cours depuis le début de la lecture. | `gawk-autoset` | f8 | The number of input records awk has processed since the beginning of the program’s execution | 41% |
| 14 | - (*Number of Fields*) contient le nombre de champs trouvés sur la ligne en cours. | `gawk-fields` | f5 | Thus, $1 refers to the first field, $2 to the second, and so on. | 50% |
| | |  | f7 | NF is a predefined variable whose value is the number of fields in the current record. awk automatically updates the value of NF each time it reads a record. No matter how many fields there are, the last field in a reco… | 50% |
| 15 | Ainsi, désigne toujours le dernier champ de la ligne. | `gawk-fields` | f5 | Thus, $1 refers to the first field, $2 to the second, and so on. | 67% |
| | |  | f7 | NF is a predefined variable whose value is the number of fields in the current record. awk automatically updates the value of NF each time it reads a record. No matter how many fields there are, the last field in a reco… | 33% |
| 16 | Par défaut, découpe sur toute suite d'espaces ou de tabulations. | `gawk-fields` | f4 | By default, fields are separated by whitespace, like words in a line. Whitespace in awk means any string of one or more spaces, TABs, or newlines; | 50% |
| | |  | f5 | Thus, $1 refers to the first field, $2 to the second, and so on. | 17% |
| 17 | Pour changer ce **séparateur de champs** (*field separator*), utilise l'option suivie du caractère voulu. | `gawk-fs` | f9 | FS can be set on the command line. Use the -F option to do so. For example: awk -F, 'program' input-files sets FS to the ‘,’ character. Notice that the option uses an uppercase ‘F’ instead of a lowercase ‘f’. | 30% |
| 18 | Par exemple, découpe sur le point-virgule et découpe sur la virgule. | `gawk-fs` | f9 | FS can be set on the command line. Use the -F option to do so. For example: awk -F, 'program' input-files sets FS to the ‘,’ character. Notice that the option uses an uppercase ‘F’ instead of a lowercase ‘f’. | 25% |
| 19 | Attention à la majuscule : règle le séparateur, alors que indique un fichier de script. | `gawk-fs` | f9 | FS can be set on the command line. Use the -F option to do so. For example: awk -F, 'program' input-files sets FS to the ‘,’ character. Notice that the option uses an uppercase ‘F’ instead of a lowercase ‘f’. | 62% |
| 20 | Attention à la majuscule : règle le séparateur, alors que indique un fichier de script. | `man-mawk` | f2 | Initially, RS = “\n” and records are synonymous with lines. Each record is compared against each pattern and if it matches, the program text for {action} is executed. | 12% |
| | |  | f13 | writes expr1 OFS expr2 OFS ... exprn ORS to standard output. | 12% |
| 21 | Tu peux combiner deux conditions avec (et logique). | `man-mawk` | f15 | logical or \|\| logical and && | 60% |
| | |  | f1 | An AWK program is a sequence of pattern {action} pairs and function definitions. Short programs are entered on the command line usually enclosed in ' ' to avoid shell interpretation. Longer programs can be read in from … | 0% |
| 22 | Tu n'as pas besoin de déclarer une variable avant de t'en servir. | `man-mawk` | f1 | An AWK program is a sequence of pattern {action} pairs and function definitions. Short programs are entered on the command line usually enclosed in ' ' to avoid shell interpretation. Longer programs can be read in from … | 0% |
| | |  | f2 | Initially, RS = “\n” and records are synonymous with lines. Each record is compared against each pattern and if it matches, the program text for {action} is executed. | 0% |
| 23 | Lorsqu'elle sert dans un calcul pour la première fois, l'initialise automatiquement à . | `man-mawk` | f10 | Variables are not declared; they exist when first referenced and are initialized to null. | 14% |
| | |  | f1 | An AWK program is a sequence of pattern {action} pairs and function definitions. Short programs are entered on the command line usually enclosed in ' ' to avoid shell interpretation. Longer programs can be read in from … | 0% |
| 24 | Lorsqu'elle sert dans un calcul pour la première fois, l'initialise automatiquement à . | `gawk-begin-end` | f11 | A BEGIN rule is executed once only, before the first input record is read. Likewise, an END rule is executed once only, after all the input is read. | 29% |
| | |  | f12 | There is no need to use the BEGIN rule to initialize the counter n to zero, as awk does this automatically | 14% |
| 25 | Pour n'afficher le résultat final qu'une seule fois, utilise le motif spécial . | `gawk-begin-end` | f11 | A BEGIN rule is executed once only, before the first input record is read. Likewise, an END rule is executed once only, after all the input is read. | 22% |
| | |  | f12 | There is no need to use the BEGIN rule to initialize the counter n to zero, as awk does this automatically | 0% |
| 26 | Un bloc s'exécute une seule fois avant la lecture de la première ligne. | `gawk-begin-end` | f11 | A BEGIN rule is executed once only, before the first input record is read. Likewise, an END rule is executed once only, after all the input is read. | 88% |
| | |  | f12 | There is no need to use the BEGIN rule to initialize the counter n to zero, as awk does this automatically | 0% |
| 27 | À l'inverse, un bloc s'exécute une seule fois après la lecture de toutes les lignes. | `gawk-begin-end` | f11 | A BEGIN rule is executed once only, before the first input record is read. Likewise, an END rule is executed once only, after all the input is read. | 78% |
| | |  | f12 | There is no need to use the BEGIN rule to initialize the counter n to zero, as awk does this automatically | 0% |
| 28 | Enfin, la commande affiche les expressions demandées sur la sortie standard (**stdout**). | `man-mawk` | f13 | writes expr1 OFS expr2 OFS ... exprn ORS to standard output. | 50% |
| | |  | f1 | An AWK program is a sequence of pattern {action} pairs and function definitions. Short programs are entered on the command line usually enclosed in ' ' to avoid shell interpretation. Longer programs can be read in from … | 12% |
| 29 | Quand tu sépares deux valeurs par une virgule ( ), insère un espace entre elles. | `man-mawk` | f15 | logical or \|\| logical and && | 25% |
| | |  | f1 | An AWK program is a sequence of pattern {action} pairs and function definitions. Short programs are entered on the command line usually enclosed in ' ' to avoid shell interpretation. Longer programs can be read in from … | 12% |
| 30 | Sans argument, affiche la ligne entière . | `man-mawk` | f13 | writes expr1 OFS expr2 OFS ... exprn ORS to standard output. | 75% |
| | |  | f1 | An AWK program is a sequence of pattern {action} pairs and function definitions. Short programs are entered on the command line usually enclosed in ' ' to avoid shell interpretation. Longer programs can be read in from … | 25% |
| 31 | Chaque ligne entière s'affiche suivie d'un espace, sans la troisième colonne : Sortie relevée le 23 décembre 2026 : **Cause :** Sans l'option , cherche des espaces pour découper la ligne. | `gawk-fields` | f4 | By default, fields are separated by whitespace, like words in a line. Whitespace in awk means any string of one or more spaces, TABs, or newlines; | 17% |
| | |  | f5 | Thus, $1 refers to the first field, $2 to the second, and so on. | 6% |
| 32 | Comme utilise , toute la ligne reste dans , et reste vide. | `gawk-fields` | f5 | Thus, $1 refers to the first field, $2 to the second, and so on. | 33% |
| | |  | f6 | The use of $0, which looks like a reference to the “zeroth” field, is a special case: it represents the whole input record. | 33% |
| 33 | Il convertit le nombre en texte et compare caractère par caractère. | `man-mawk` | f10 | Variables are not declared; they exist when first referenced and are initialized to null. | 20% |
| | |  | f14 | To evaluate, expr1 rel-op expr2, if both operands are numeric or number and string then the comparison is numeric; if both operands are string the comparison is string; if one operand is string, the non-string operand i… | 20% |
| 34 | #### À retenir - Un programme s'écrit entre apostrophes selon le modèle . | `man-mawk` | f1 | An AWK program is a sequence of pattern {action} pairs and function definitions. Short programs are entered on the command line usually enclosed in ' ' to avoid shell interpretation. Longer programs can be read in from … | 43% |
| | |  | f15 | logical or \|\| logical and && | 14% |
| 35 | - Sur chaque ligne ( ), donne le numéro de ligne et le nombre de champs ( , , ). | `gawk-fields` | f4 | By default, fields are separated by whitespace, like words in a line. Whitespace in awk means any string of one or more spaces, TABs, or newlines; | 50% |
| | |  | f5 | Thus, $1 refers to the first field, $2 to the second, and so on. | 50% |
| 36 | - Sur chaque ligne ( ), donne le numéro de ligne et le nombre de champs ( , , ). | `gawk-autoset` | f8 | The number of input records awk has processed since the beginning of the program’s execution | 33% |
| 37 | - L'option fixe le séparateur de champs (par exemple pour un CSV à points-virgules). | `gawk-fs` | f9 | FS can be set on the command line. Use the -F option to do so. For example: awk -F, 'program' input-files sets FS to the ‘,’ character. Notice that the option uses an uppercase ‘F’ instead of a lowercase ‘f’. | 50% |
| 38 | Puis affiche le total à la fin. | `man-mawk` | f13 | writes expr1 OFS expr2 OFS ... exprn ORS to standard output. | 50% |
| | |  | f1 | An AWK program is a sequence of pattern {action} pairs and function definitions. Short programs are entered on the command line usually enclosed in ' ' to avoid shell interpretation. Longer programs can be read in from … | 0% |
| 39 | Puis affiche le total à la fin. | `gawk-begin-end` | f11 | A BEGIN rule is executed once only, before the first input record is read. Likewise, an END rule is executed once only, after all the input is read. | 0% |
| | |  | f12 | There is no need to use the BEGIN rule to initialize the counter n to zero, as awk does this automatically | 0% |

## Termes en gras absents du glossaire

- enregistrement
- champs
- séparateur de champs

## Sorties de commande sans date de relevé

- aucune
