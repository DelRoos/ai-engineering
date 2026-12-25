# Tableau des faits — csv

Pour chaque phrase sourcée : les deux faits de la source citée les plus proches. Vérifie que la phrase ne dit pas plus que la citation (verbe, condition, pays, version).

| # | Phrase de la leçon | Renvoi | Fait | Citation | Proximité |
| --- | --- | --- | --- | --- | --- |
| 1 | Les colonnes sont séparées par un caractère précis, appelé **séparateur** (*delimiter*), qui vaut par défaut. | `python-doc-csv` | f7 | A one-character string used to separate fields. It defaults to ','. | 44% |
| | |  | f8 | A one-character string used to quote fields containing special characters, such as the delimiter or the quotechar, or which contain new-line characters | 44% |
| 2 | Il sait aussi lire et écrire des tableaux sous forme de listes ou de dictionnaires. | `python-doc-csv` | f2 | The csv module’s reader and writer objects read and write sequences. Programmers can also read and write data in dictionary form using the DictReader and DictWriter classes. | 56% |
| | |  | f19 | Return the next row of the reader’s iterable object as a list (if the object was returned from reader()) or a dict (if it is a DictReader instance), parsed according to the current Dialect. Usually you should call this … | 33% |
| 3 | Python lit toujours chaque case comme une **chaîne de caractères** (*string*, type ). | `python-doc-csv` | f8 | A one-character string used to quote fields containing special characters, such as the delimiter or the quotechar, or which contain new-line characters | 40% |
| | |  | f3 | Each row read from the csv file is returned as a list of strings. No automatic data type conversion is performed unless the QUOTE_NONNUMERIC format option is specified | 30% |
| 4 | Passer reste toujours sûr, car le module gère lui-même les fins de ligne. | `python-doc-csv` | f6 | It should always be safe to specify newline='', since the csv module does its own (universal) newline handling. | 82% |
| | |  | f2 | The csv module’s reader and writer objects read and write sequences. Programmers can also read and write data in dictionary form using the DictReader and DictWriter classes. | 9% |
| 5 | L'argument fixe l'encodage du texte à la lecture comme à l'écriture. | `python-doc-csv` | f8 | A one-character string used to quote fields containing special characters, such as the delimiter or the quotechar, or which contain new-line characters | 14% |
| | |  | f18 | Controls how instances of quotechar appearing inside a field should themselves be quoted. When True, the character is doubled. | 14% |
| 6 | Avant Python 3.15, utilisait par défaut l'encodage local du système d'exploitation. | `python-doc-functions` | f17 | UTF-8 is now the default encoding, instead of the platform-dependent locale encoding (PEP 686). | 50% |
| 7 | Chaque case peut contenir du texte ou un nombre, que convertit en texte avant d'écrire. | `python-doc-csv` | f3 | Each row read from the csv file is returned as a list of strings. No automatic data type conversion is performed unless the QUOTE_NONNUMERIC format option is specified | 11% |
| | |  | f9 | A row must be an iterable of strings or numbers for writer objects and a dictionary mapping fieldnames to strings or numbers (by passing them through str() first) for DictWriter objects. | 11% |
| 8 | Chaque ligne reçue est une liste de chaînes de caractères ( ). | `python-doc-csv` | f3 | Each row read from the csv file is returned as a list of strings. No automatic data type conversion is performed unless the QUOTE_NONNUMERIC format option is specified | 83% |
| | |  | f9 | A row must be an iterable of strings or numbers for writer objects and a dictionary mapping fieldnames to strings or numbers (by passing them through str() first) for DictWriter objects. | 67% |
| 9 | Tu peux la lire à part avec avant d'entrer dans la boucle. | `python-doc-csv` | f2 | The csv module’s reader and writer objects read and write sequences. Programmers can also read and write data in dictionary form using the DictReader and DictWriter classes. | 17% |
| | |  | f19 | Return the next row of the reader’s iterable object as a list (if the object was returned from reader()) or a dict (if it is a DictReader instance), parsed according to the current Dialect. Usually you should call this … | 17% |
| 10 | Les classes et résolvent ce problème en associant chaque ligne à un dictionnaire. | `python-doc-csv` | f11 | If fieldnames is omitted, the values in the first row of file f will be used as the fieldnames and will be omitted from the results. | 43% |
| | |  | f3 | Each row read from the csv file is returned as a list of strings. No automatic data type conversion is performed unless the QUOTE_NONNUMERIC format option is specified | 29% |
| 11 | Dans ce cas, la première ligne est incluse dans les données lues. | `python-doc-csv` | f11 | If fieldnames is omitted, the values in the first row of file f will be used as the fieldnames and will be omitted from the results. | 50% |
| | |  | f1 | The so-called CSV (Comma Separated Values) format is the most common import and export format for spreadsheets and databases. | 17% |
| 12 | À l'inverse, si une ligne a trop de colonnes, le surplus va dans une liste sous la clé . | `python-doc-csv` | f20 | If a row has more fields than fieldnames, the remaining data is put in a list and stored with the fieldname specified by restkey (which defaults to None). | 62% |
| | |  | f3 | Each row read from the csv file is returned as a list of strings. No automatic data type conversion is performed unless the QUOTE_NONNUMERIC format option is specified | 38% |
| 13 | Ensuite, et acceptent des dictionnaires et rangent chaque valeur dans sa colonne. | `python-doc-csv` | f2 | The csv module’s reader and writer objects read and write sequences. Programmers can also read and write data in dictionary form using the DictReader and DictWriter classes. | 14% |
| | |  | f3 | Each row read from the csv file is returned as a list of strings. No automatic data type conversion is performed unless the QUOTE_NONNUMERIC format option is specified | 14% |
| 14 | Le paramètre attend toujours une chaîne d'un seul caractère. | `python-doc-csv` | f7 | A one-character string used to separate fields. It defaults to ','. | 71% |
| | |  | f8 | A one-character string used to quote fields containing special characters, such as the delimiter or the quotechar, or which contain new-line characters | 57% |
| 15 | **Cause :** Par défaut, et renvoient toutes les valeurs en chaînes de caractères ( ), sans conversion automatique. | `python-doc-csv` | f3 | Each row read from the csv file is returned as a list of strings. No automatic data type conversion is performed unless the QUOTE_NONNUMERIC format option is specified | 56% |
| | |  | f8 | A one-character string used to quote fields containing special characters, such as the delimiter or the quotechar, or which contain new-line characters | 22% |
| 16 | Par défaut, le paramètre vaut et lève une exception. | `python-doc-csv` | f7 | A one-character string used to separate fields. It defaults to ','. | 60% |
| | |  | f18 | Controls how instances of quotechar appearing inside a field should themselves be quoted. When True, the character is doubled. | 40% |
| 17 | Sinon, passe à pour ignorer les clés en trop : Écris un script autonome qui crée un fichier avec . | `python-doc-csv` | f11 | If fieldnames is omitted, the values in the first row of file f will be used as the fieldnames and will be omitted from the results. | 20% |
| | |  | f16 | To decode a file using a different encoding, use the encoding argument of open | 20% |

## Termes en gras absents du glossaire

- en-tête

## Sorties de commande sans date de relevé

- aucune
