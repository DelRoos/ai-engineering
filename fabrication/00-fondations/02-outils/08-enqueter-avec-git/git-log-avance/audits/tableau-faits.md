# Tableau des faits — git-log-avance

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | L'option de fixe l'auteur du commit, au format . | `doc-git-commit` | f37 | Override the commit author. Specify an explicit author using the standard A U Thor <author@example.com> format. | 60% |
| 2 | Pro Git en français l'appelle « validateur », et réserve « auteur » à la personne qui a fait le travail. | `pro-git-historique` | f10 | Vous pouvez spécifier à la fois des instances --author et --grep, ce qui limitera la sortie aux commits correspondant à au moins un des critères | 30% |
| | |  | f32 | L'auteur est la personne qui a réalisé initialement le travail, alors que le validateur est la personne qui a effectivement validé ce travail en gestion de version. | 30% |
| 3 | ### Comment git log trie les commits Sans option, part du dernier commit et remonte vers le plus ancien. | `pro-git-historique` | f1 | Par défaut, git log invoqué sans argument énumère en ordre chronologique inversé les commits réalisés. | 33% |
| | |  | f10 | Vous pouvez spécifier à la fois des instances --author et --grep, ce qui limitera la sortie aux commits correspondant à au moins un des critères | 25% |
| 4 | Chaque option ajoutée réduit donc en général la liste : avec et , un commit doit passer les deux tests. | `doc-git-log` | f2 | Using more options generally further limits the output (e.g. --since=<date1> limits to commits newer than <date1>, and using it with --grep=<pattern> further limits to commits whose log message has a line that matches <… | 25% |
| | |  | f39 | The tformat: format works exactly like format:, except that it provides "terminator" semantics instead of "separator" semantics. In other words, each commit has the message terminator character (usually a newline) appen… | 17% |
| 5 | Les secondes portent sur ce que le commit a changé : un texte, un fichier. | `pro-git-recherche` | f11 | La commande git log comprend un certain nombre d’outils puissants pour trouver des commits spécifiques par le contenu de leurs messages ou le contenu des diffs qu’ils introduisent. | 0% |
| | |  | f15 | Si vous devez être plus spécifique, vous pouvez fournir une expression régulière à rechercher avec l’option -G. | 0% |
| 6 | Les secondes portent sur ce que le commit a changé : un texte, un fichier. | `pro-git-historique` | f9 | L’option --author permet de filtrer sur un auteur spécifique, et l’option --grep permet de chercher des mots clés dans les messages de validation. | 17% |
| | |  | f10 | Vous pouvez spécifier à la fois des instances --author et --grep, ce qui limitera la sortie aux commits correspondant à au moins un des critères | 17% |
| 7 | L'option leur rend leur sens de regex. | `doc-git-log` | f14 | Look for differences whose patch text contains added/removed lines that match <regex>. | 20% |
| | |  | f40 | Consider the limiting patterns to be basic regular expressions; this is the default. | 20% |
| 8 | garde les commits plus récents qu'une date, et les plus anciens. | `doc-git-log` | f6 | Show commits more recent than <date>. | 50% |
| | |  | f7 | Show commits older than <date>. | 50% |
| 9 | Tu peux donner une date précise, comme , ou relative, comme . | `pro-git-historique` | f8 | vous pouvez indiquer une date spécifique (2008-01-05) ou une date relative au présent telle que "2 years 1 day 3 minutes ago". | 50% |
| | |  | f29 | %ar Date relative de l’auteur | 33% |
| 10 | Ajoute pour que Git ignore la différence entre majuscules et minuscules. | `doc-git-log` | f5 | Match the regular expression limiting patterns without regard to letter case. | 43% |
| | |  | f2 | Using more options generally further limits the output (e.g. --since=<date1> limits to commits newer than <date1>, and using it with --grep=<pattern> further limits to commits whose log message has a line that matches <… | 0% |
| 11 | Avec , un commit doit être de Koffi et parler de prix. | `doc-git-log` | f19 | Paths may need to be prefixed with -- to separate them from options or the revision range, when confusion arises. | 17% |
| | |  | f39 | The tformat: format works exactly like format:, except that it provides "terminator" semantics instead of "separator" semantics. In other words, each commit has the message terminator character (usually a newline) appen… | 17% |
| 12 | En revanche, deux , ou deux , forment un seul filtre à deux motifs : un motif suffit. | `doc-git-log` | f3 | Limit the commits output to ones with author/committer header lines that match the <pattern> regular expression. With more than one --author=<pattern>, commits whose author matches any of the <pattern> are chosen | 38% |
| | |  | f4 | Limit the commits output to ones with a log message that matches the <pattern> regular expression. With more than one --grep=<pattern>, commits whose message matches any of the <pattern> are chosen (but see --all-match). | 38% |
| 13 | ### Chercher un texte changé : -S et -G garde les commits qui changent le nombre de fois où ce texte apparaît dans un fichier. | `doc-git-log` | f12 | Look for differences that change the number of occurrences of the specified <string> (i.e. addition/deletion) in a file. | 60% |
| | |  | f3 | Limit the commits output to ones with author/committer header lines that match the <pattern> regular expression. With more than one --author=<pattern>, commits whose author matches any of the <pattern> are chosen | 20% |
| 14 | Ce sont donc les commits qui ajoutent ce texte, ou qui le retirent. | `pro-git-historique` | f13 | l’option -S qui prend une chaîne de caractères et ne retourne que les commits qui introduisent des modifications qui ajoutent ou retirent du texte comportant cette chaîne. | 80% |
| | |  | f1 | Par défaut, git log invoqué sans argument énumère en ordre chronologique inversé les commits réalisés. | 20% |
| 15 | Les développeurs surnomment cette option la **pickaxe**, « la pioche » : elle creuse dans les changements. | `pro-git-searching` | f16 | we can use the -S option (colloquially referred to as the Git “pickaxe” option) to tell Git to show us only those commits that changed the number of occurrences of that string. | 29% |
| 16 | pose une autre question : une ligne ajoutée ou retirée par le commit contient-elle ce motif ? | `doc-git-log` | f3 | Limit the commits output to ones with author/committer header lines that match the <pattern> regular expression. With more than one --author=<pattern>, commits whose author matches any of the <pattern> are chosen | 22% |
| | |  | f39 | The tformat: format works exactly like format:, except that it provides "terminator" semantics instead of "separator" semantics. In other words, each commit has the message terminator character (usually a newline) appen… | 22% |
| 17 | Comme , accepte une regex, pour une recherche plus précise. | `pro-git-recherche` | f15 | Si vous devez être plus spécifique, vous pouvez fournir une expression régulière à rechercher avec l’option -G. | 60% |
| | |  | f11 | La commande git log comprend un certain nombre d’outils puissants pour trouver des commits spécifiques par le contenu de leurs messages ou le contenu des diffs qu’ils introduisent. | 0% |
| 18 | ### Filtrer par fichier : -- et --follow Ajoute un chemin à la fin : ne garde que les commits qui ont modifié ce fichier. | `pro-git-historique` | f17 | Si un répertoire ou un nom de fichier est spécifié, le journal est limité aux commits qui ont introduit des modifications aux fichiers concernés. | 44% |
| | |  | f1 | Par défaut, git log invoqué sans argument énumère en ordre chronologique inversé les commits réalisés. | 11% |
| 19 | Ils deviennent nécessaires quand Git risque de confondre. | `doc-git-log` | f2 | Using more options generally further limits the output (e.g. --since=<date1> limits to commits newer than <date1>, and using it with --grep=<pattern> further limits to commits whose log message has a line that matches <… | 0% |
| | |  | f3 | Limit the commits output to ones with author/committer header lines that match the <pattern> regular expression. With more than one --author=<pattern>, commits whose author matches any of the <pattern> are chosen | 0% |
| 20 | continue la liste au-delà des renommages, pour un seul fichier à la fois. | `doc-git-log` | f20 | Continue listing the history of a file beyond renames (works only for a single file). | 71% |
| | |  | f3 | Limit the commits output to ones with author/committer header lines that match the <pattern> regular expression. With more than one --author=<pattern>, commits whose author matches any of the <pattern> are chosen | 14% |
| 21 | ### Voir ce que chaque commit a changé : --stat et -p ajoute sous chaque commit la liste des fichiers modifiés, avec le nombre de lignes ajoutées et retirées. | `pro-git-historique` | f22 | l’option --stat affiche sous chaque entrée de validation une liste des fichiers modifiés, combien de fichiers ont été changés et combien de lignes ont été ajoutées ou retirées dans ces fichiers. | 79% |
| | |  | f21 | Une des options les plus utiles est -p, qui montre les différences introduites entre chaque validation. | 14% |
| 22 | Sortie de , relevée le 26 décembre 2026 : Par défaut, Git envoie sa sortie dans un outil qui l'affiche page par page, en général . | `pro-git-historique` | f23 | Git injecte par défaut sa sortie dans un outil de pagination qui permet de la visualiser page à page. | 55% |
| | |  | f1 | Par défaut, git log invoqué sans argument énumère en ordre chronologique inversé les commits réalisés. | 18% |
| 23 | Sortie de , relevée le 26 décembre 2026 : Par défaut, Git envoie sa sortie dans un outil qui l'affiche page par page, en général . | `doc-git-config` | f38 | then $PAGER, and then the default chosen at compile time (usually less). | 18% |
| 24 | Avec , tu décris toi-même chaque ligne. | `pro-git-historique` | f21 | Une des options les plus utiles est -p, qui montre les différences introduites entre chaque validation. | 20% |
| | |  | f22 | l’option --stat affiche sous chaque entrée de validation une liste des fichiers modifiés, combien de fichiers ont été changés et combien de lignes ont été ajoutées ou retirées dans ces fichiers. | 20% |
| 25 | Voici les plus utiles : \| Code \| Ce que Git écrit à sa place \| \| --- \| --- \| \| \| Le hash abrégé du commit \| \| \| La date de l'auteur, au format AAAA-MM-JJ \| \| \| La date relative, en anglais ( ) \| \| \| Le … | `doc-git-log` | f31 | author date, short format (YYYY-MM-DD) | 17% |
| | |  | f39 | The tformat: format works exactly like format:, except that it provides "terminator" semantics instead of "separator" semantics. In other words, each commit has the message terminator character (usually a newline) appen… | 13% |
| 26 | Voici les plus utiles : \| Code \| Ce que Git écrit à sa place \| \| --- \| --- \| \| \| Le hash abrégé du commit \| \| \| La date de l'auteur, au format AAAA-MM-JJ \| \| \| La date relative, en anglais ( ) \| \| \| Le … | `pro-git-historique` | f25 | lorsqu’on spécifie intégralement et explicitement le format, on s’assure qu’il ne changera pas au gré des mises à jour de Git | 26% |
| | |  | f30 | %cr Date relative du validateur %s Sujet | 17% |
| 27 | Il marche de la même façon, mais la dernière ligne ne finit pas par un retour à la ligne. | `doc-git-log` | f39 | The tformat: format works exactly like format:, except that it provides "terminator" semantics instead of "separator" semantics. In other words, each commit has the message terminator character (usually a newline) appen… | 50% |
| | |  | f3 | Limit the commits output to ones with author/committer header lines that match the <pattern> regular expression. With more than one --author=<pattern>, commits whose author matches any of the <pattern> are chosen | 12% |
| 28 | Ce suivi d'un chemin désigne le fichier tel qu'il est rangé dans ce commit. | `doc-gitrevisions` | f35 | A suffix : followed by a path names the blob or tree at the given path in the tree-ish object named by the part before the colon. | 67% |
| 29 | Pour un fichier, affiche alors son contenu brut. | `doc-git-show` | f33 | For plain blobs, it shows the plain contents. | 80% |
| | |  | f34 | Shows the contents of the file Documentation/README as they were current in the 10th last commit of the branch next. | 60% |
| 30 | **Cause :** compte les apparitions de « Savon » avant et après chaque commit. | `doc-git-log` | f39 | The tformat: format works exactly like format:, except that it provides "terminator" semantics instead of "separator" semantics. In other words, each commit has the message terminator character (usually a newline) appen… | 25% |
| | |  | f2 | Using more options generally further limits the output (e.g. --since=<date1> limits to commits newer than <date1>, and using it with --grep=<pattern> further limits to commits whose log message has a line that matches <… | 0% |
| 31 | **Correction :** Prends , qui regarde les lignes ajoutées ou retirées : Sortie relevée le 26 décembre 2026 : Ajoute à la même commande pour voir l'ancienne et la nouvelle ligne. | `doc-git-log` | f14 | Look for differences whose patch text contains added/removed lines that match <regex>. | 18% |
| | |  | f2 | Using more options generally further limits the output (e.g. --since=<date1> limits to commits newer than <date1>, and using it with --grep=<pattern> further limits to commits whose log message has a line that matches <… | 6% |

## Termes en gras absents du glossaire

- aucun

## Sorties de commande sans date de relevé

- aucune
