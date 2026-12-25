# Journal de production — `0.1/csv`

## Plan

- **Décisions** :
  - Couvrir `csv.reader`, `csv.writer` (`writerow`, `writerows`), `csv.DictReader`, `csv.DictWriter` (`fieldnames`, `writeheader`), `newline=""`, `encoding="utf-8"` et `delimiter`.
  - Fil rouge : Fatou et Ibrahima au marché de Sandaga (Dakar) qui suivent les ventes quotidiennes de beignets et de jus dans un tableau CSV.
  - Analogie du classeur à colonnes avec une première ligne d'étiquettes, en précisant la limite : tout ce qui est lu depuis un CSV arrive en `str`.
  - Exemples autonomes qui utilisent `tempfile.TemporaryDirectory` ou un fichier temporaire nettoyé (ou `io.StringIO` ? Non, `open()` avec un fichier dans un dossier temporaire ou `pathlib` pour montrer `newline=""` et `encoding="utf-8"` en conditions réelles !).
- **Écarté** :
  - La création de dialectes personnalisés (`csv.register_dialect`) et `QUOTE_NONNUMERIC` / `QUOTE_ALL`, inutiles pour un premier usage.
  - `try / except csv.Error`, car la gestion des exceptions est vue au chapitre 14.
- **Doutes** :
  - Aucun : tous les comportements sont vérifiés dans `https://docs.python.org/3/library/csv.html` et `https://docs.python.org/3/library/functions.html`.

## Rédaction

- **Décisions** :
  - Trois exemples exécutables autonomes utilisant `pathlib.Path` et nettoyant le fichier temporaire à la fin (`unlink()`).
  - Deux encadrés `<Erreur>` sur les pièges principaux : oubli de conversion `int()`/`float()` sur les chaînes lues, et `ValueError` sur une clé absente de `fieldnames` dans `DictWriter`.
  - Schéma SVG `360 x 328` avec texte >= 14 px, flèches bidirectionnelles et couleurs contrastées sur fond clair et sombre.
  - Corrections appliquées suite à la relecture expert : ajout des faits `f18` (`doublequote`), `f19` (`__next__`), `f20` (`restkey`) et citation exacte de `writerows` dans `sources.yaml` ; correction de `DictReader / DictWriter` et des flèches dans `assets/csv-schema.svg` ; regroupement des renvois par paragraphe, précision sur `StopIteration` / itérables en mémoire, et raccourcissement des phrases > 20 mots dans `lecon.mdx`.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Pour éviter ces bugs, Python propose le module csv dans sa bibliothèque standard » | f2 |
| « Un fichier CSV (Comma-Separated Values, valeurs séparées par des virgules) est un fichier texte qui stocke un tableau » | f1 |
| « Les colonnes sont séparées par un caractère précis, appelé séparateur (delimiter), qui est la virgule par défaut » | f7 |
| « Quand une case contient une virgule ou un retour à la ligne, le module l'entoure de guillemets doubles ("), appelés caractère de citation (quotechar) » | f8 |
| « Il sait aussi lire et écrire des tableaux soit sous forme de listes (lists), soit sous forme de dictionnaires (dictionaries) » | f2 |
| « La limite de cette image est simple : dans un fichier CSV, Python lit toujours chaque case comme une chaîne de caractères (string, type str), même si elle contient un nombre » | f3 |
| « Le paramètre newline="" empêche open() de traduire les fins de ligne à sa façon » | f4 |
| « Sans lui, un champ entre guillemets qui contient un retour à la ligne est mal découpé à la lecture » | f5 |
| « Sous Windows, écrire sans newline="" ajoute aussi un retour chariot supplémentaire (\r), ce qui crée des lignes vides entre chaque ligne » | f5 |
| « Passer newline="" est toujours sûr, car le module csv gère lui-même les fins de ligne sur tous les systèmes » | f6 |
| « L'argument encoding="utf-8" fixe l'encodage du texte à la lecture comme à l'écriture » | f16 |
| « UTF-8 n'est devenu l'encodage par défaut de open() qu'à partir de Python 3.15 » | f17 |
| « Pour écrire un tableau simple, tu crées un objet d'écriture avec csv.writer(f) » | f2 |
| « La méthode writerow(row) écrit une seule ligne à partir d'un itérable (iterable), comme une liste ou un tuple » | f9, f10 |
| « La méthode writerows(rows) écrit d'un coup toutes les lignes d'une liste de lignes » | f10 |
| « Chaque case peut contenir du texte ou un nombre, que writer convertit en texte avant d'écrire » | f9 |
| « Pour lire le fichier, tu crées un lecteur avec csv.reader(f) » | f2 |
| « Cet objet est un itérateur (iterator) : tu le parcours avec une boucle for ligne par ligne » | f2 |
| « Chaque ligne reçue est une liste de chaînes de caractères (list[str]) » | f3 |
| « Si la première ligne contient les titres des colonnes, appelée en-tête (header), tu peux la lire à part avec next(reader) avant la boucle » | f11 |
| « Les classes csv.DictReader et csv.DictWriter résolvent ce problème en associant chaque ligne à un dictionnaire » | f2 |
| « À la lecture, csv.DictReader(f) utilise par défaut la première ligne du fichier comme clés de dictionnaire, puis commence la boucle à la deuxième ligne » | f11 |
| « Si une ligne du fichier est incomplète et contient moins de cases que prévu, les clés manquantes reçoivent None par défaut » | f12 |
| « À l'écriture, csv.DictWriter(f, fieldnames=...) exige toujours la liste fieldnames pour connaître l'ordre des colonnes » | f13 |
| « Tu appelles d'abord writer.writeheader() pour écrire la ligne d'en-tête sur le disque » | f15 |
| « Ensuite, writerow() et writerows() acceptent des dictionnaires et placent chaque valeur dans la bonne colonne » | f9 |
| « Pour lire ou écrire ce format, tu passes l'argument nommé delimiter=";" à csv.reader, csv.writer, csv.DictReader ou csv.DictWriter » | f7 |
| « Le paramètre delimiter attend toujours une chaîne d'un seul caractère » | f7 |
| « Par défaut, csv.reader et csv.DictReader renvoient toutes les valeurs sous forme de chaînes de caractères (str), sans conversion automatique » | f3 |
| « Le dictionnaire passé à writerow() contient une clé qui n'existe pas dans la liste fieldnames donnée à DictWriter » | f14 |
| « Par défaut, le paramètre extrasaction vaut "raise" et lève une erreur » | f14 |
| « Ajoute la clé manquante dans fieldnames, ou passe extrasaction="ignore" à DictWriter pour ignorer les clés en trop » | f14 |
