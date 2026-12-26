# Tableau des faits — blame

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | L'option de remplace l'auteur du commit par le nom et l'adresse donnés. | `doc-git-commit` | f24 | Override the commit author. Specify an explicit author using the standard A U Thor <author@example.com> format. | 71% |
| 2 | Pour chaque ligne, elle indique le commit qui l'a modifiée en dernier. | `doc-git-blame-2-53` | f1 | Annotates each line in the given file with information from the revision which last modified the line. | 43% |
| | |  | f2 | git-blame - Show what revision and author last modified each line of a file | 43% |
| 3 | Le livre Pro Git dit que c'est souvent le meilleur moyen de savoir quand et pourquoi un problème est apparu. | `pro-git-deboguer` | f3 | Si vous traquez un bogue dans votre code et que vous voulez savoir quand il est apparu et pourquoi, annoter les fichiers est souvent le meilleur moyen. Cela vous montre la dernière validation qui a modifié chaque ligne … | 54% |
| | |  | f17 | utilise l’option -L pour restreindre la sortie de l’annotation des lignes 69 à 82 de ce fichier | 15% |
| 4 | Ainsi, il trouve d'où vient chaque ligne. | `doc-git-blame-2-53` | f6 | abbreviated object name for the commit the line came from; author ident (by default the author name and date, unless -s or -e is specified); and line number before the line contents. | 67% |
| | |  | f2 | git-blame - Show what revision and author last modified each line of a file | 50% |
| 5 | En anglais, *to blame* veut dire reprocher, désigner un coupable. | `wiktionnaire-blame` | f27 | Reprocher, blâmer, désigner quelqu’un comme étant le coupable, le responsable. | 100% |
| | |  | f28 | blame \bleɪm\ Blâme, réprobation, accusation, plainte. | 29% |
| 6 | Le livre Pro Git présente plutôt la commande comme un moyen de trouver la personne à qui demander plus d'informations. | `pro-git-commandes-debogage` | f4 | C’est utile pour trouver la personne pour lui demander plus d’informations sur une section spécifique de votre code. | 42% |
| 7 | Enfin, le contenu de la ligne. | `doc-git-blame-2-53` | f6 | abbreviated object name for the commit the line came from; author ident (by default the author name and date, unless -s or -e is specified); and line number before the line contents. | 67% |
| | |  | f1 | Annotates each line in the given file with information from the revision which last modified the line. | 33% |
| 8 | Mais lui donne un caractère de plus, 8 en tout : il garde une colonne pour le signe ^. | `doc-git-blame-2-53` | f6 | abbreviated object name for the commit the line came from; author ident (by default the author name and date, unless -s or -e is specified); and line number before the line contents. | 12% |
| | |  | f30 | Instead of using the default 7+1 hexadecimal digits as the abbreviated object name, use <m>+1 digits, where <m> is at least <n> but ensures the commit object names are unique. Note that 1 column is used for a caret to m… | 12% |
| 9 | (Depuis Git 2.56, ce 8e caractère n'apparaît qu'avec un ^.) C'est l'auteur du commit qui est affiché : par défaut, montre son nom et sa date. | `doc-git-blame-2-56` | f7 | Instead of using the default 7 hexadecimal digits as the abbreviated object name, use at least <n> digits, but ensure the commit object names are unique. If commits marked with caret (boundary), question mark (ignored) … | 31% |
| | |  | f31 | 2.56.0 2026-09-28 2.53.1 → 2.55.1 no changes | 8% |
| 10 | (Depuis Git 2.56, ce 8e caractère n'apparaît qu'avec un ^.) C'est l'auteur du commit qui est affiché : par défaut, montre son nom et sa date. | `doc-git-blame-2-53` | f6 | abbreviated object name for the commit the line came from; author ident (by default the author name and date, unless -s or -e is specified); and line number before the line contents. | 38% |
| | |  | f30 | Instead of using the default 7+1 hexadecimal digits as the abbreviated object name, use <m>+1 digits, where <m> is at least <n> but ensures the commit object names are unique. Note that 1 column is used for a caret to m… | 23% |
| 11 | Par défaut, Git garde le fuseau horaire d'origine, celui de l'auteur. | `doc-git-log` | f9 | By default, dates are shown in the original time zone (either committer’s or author’s). | 88% |
| | |  | f26 | --date=iso (or --date=iso8601) shows timestamps in a ISO 8601-like format. The differences to the strict ISO 8601 format are: a space instead of the T date/time delimiter a space between time and time zone | 38% |
| 12 | Ce signe marque une ligne arrivée dans le tout premier commit du dépôt, et jamais modifiée depuis. | `pro-git-debugging-en` | f10 | Also note the ^1da177e4c3f4 commit lines, where the ^ prefix designates lines that were introduced in the repository’s initial commit and have remained unchanged ever since. | 27% |
| 13 | Avec le ^, n'affiche rien : ailleurs dans Git, ce signe a un autre sens. | `pro-git-deboguer` | f29 | Tout ça est un peu confus, parce que vous connaissez maintenant au moins trois façons différentes que Git interprète ^ pour modifier l’empreinte SHA, mais au moins, vous savez ce qu’il signifie ici. | 43% |
| | |  | f17 | utilise l’option -L pour restreindre la sortie de l’annotation des lignes 69 à 82 de ce fichier | 14% |
| 14 | L'option limite l'annotation aux lignes demandées. | `doc-git-blame-2-53` | f12 | When specified one or more times, -L restricts annotation to the requested lines. | 100% |
| | |  | f19 | Ignore whitespace when comparing the parent’s version and the child’s to find where the lines came from. | 40% |
| 15 | La forme ne sert que pour la fin : elle compte les lignes à partir du début, celui-ci compris. | `doc-git-blame-2-53` | f16 | This is only valid for <end> and will specify a number of lines before or after the line given by <start>. | 56% |
| | |  | f13 | <start> and <end> are optional. -L <start> or -L <start>, spans from <start> to end of file. -L ,<end> spans from start of file to <end>. | 22% |
| 16 | Tu l'ouvres avec suivi du hash : pour un commit, il affiche le message et le diff. | `doc-git-show` | f18 | For commits it shows the log message and textual diff. | 57% |
| 17 | Quand quelqu'un modifie l'espacement d'un fichier, ces changements cachent l'histoire réelle dans la sortie. | `atlassian-git-blame-fr` | f20 | L'option -w ignore les changements apportés aux espaces. Si un ancien auteur a modifié l'espacement d'un fichier en passant des tabulations aux espaces ou en ajoutant de nouvelles lignes, la sortie de la commande git bl… | 55% |
| | |  | f23 | La commande git blame fonctionne uniquement sur les fichiers individuels. Un chemin de fichier est requis pour toute sortie utile. L'exécution par défaut de la commande git blame affiche simplement le menu d'aide des co… | 18% |
| 18 | Elle demande à Git d'ignorer les espaces et les tabulations (*whitespace*) quand il compare une version avec celle du parent. | `doc-git-blame-2-53` | f19 | Ignore whitespace when comparing the parent’s version and the child’s to find where the lines came from. | 73% |
| | |  | f11 | Do not treat root commits as boundaries. This can also be controlled via the blame.showRoot config option. | 18% |
| 19 | Il faut un autre outil, comme . | `doc-git-blame-2-53` | f22 | The report does not tell you anything about lines which have been deleted or replaced; you need to use a tool such as git diff or the "pickaxe" interface briefly mentioned in the following paragraph. | 100% |
| | |  | f11 | Do not treat root commits as boundaries. This can also be controlled via the blame.showRoot config option. | 25% |
| 20 | Sans fichier, la commande affiche seulement son aide. | `atlassian-git-blame-fr` | f23 | La commande git blame fonctionne uniquement sur les fichiers individuels. Un chemin de fichier est requis pour toute sortie utile. L'exécution par défaut de la commande git blame affiche simplement le menu d'aide des co… | 80% |
| | |  | f20 | L'option -w ignore les changements apportés aux espaces. Si un ancien auteur a modifié l'espacement d'un fichier en passant des tabulations aux espaces ou en ajoutant de nouvelles lignes, la sortie de la commande git bl… | 40% |

## Termes en gras absents du glossaire

- aucun

## Sorties de commande sans date de relevé

- aucune
