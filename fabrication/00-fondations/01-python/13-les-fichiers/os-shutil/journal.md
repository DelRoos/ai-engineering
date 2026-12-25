# Journal de production — `0.1/os-shutil`

## Plan

- **Décisions** :
  - Couvrir `os.listdir()`, `os.walk()`, `os.makedirs()`, `os.remove()`, `shutil.copy()`, `shutil.copy2()`, `shutil.move()`, `shutil.rmtree()`, et la distinction avec `pathlib` (notamment compatibilité Python 3.11+ de la formation face aux nouveautés de Python 3.14 sur `Path.copy()`/`Path.move()`).
  - Fil rouge : Fatou et Ibrahima au marché de Sandaga (Dakar) qui organisent leurs reçus et fichiers de ventes mensuels en FCFA.
  - Analogie de la réserve du marché : `os` pour les gestes unitaires (lire l'étiquette, ouvrir une boîte, jeter un papier), `shutil` pour la manutention de caisses entières.
  - Exemples exécutables autonomes utilisant `tempfile.TemporaryDirectory()` afin de ne laisser aucune trace sur le disque et de tourner sans dépendance externe.
- **Écarté** :
  - L'utilisation de `try / except` pour attraper `FileExistsError` ou `FileNotFoundError`, car les exceptions ne sont enseignées qu'au chapitre 14 (`Les erreurs`).
  - Les fonctions d'archivage (`shutil.make_archive`) et `os.scandir()`, qui dépasseraient le cadre d'une seule notion de 1 200 à 2 000 mots.
- **Doutes** :
  - Aucun : tous les faits sont vérifiés dans la documentation officielle Python (`os.html`, `shutil.html`, `pathlib.html`).

## Rédaction

- **Décisions** :
  - Deux exemples principaux exécutables avec `tempfile.TemporaryDirectory()` (`parcourir_dossiers.py` et `organiser_ventes.py`), deux encadrés `<Erreur>` (`FileExistsError` avec `os.makedirs()`, `OSError`/`PermissionError` avec `os.remove()` sur un dossier), et deux mini-exercices (un de code exécutable, un d'analyse/choix).
  - Schéma SVG `os-shutil-schema.svg` (`400 × 320`, police 16-17 px, couleurs contrastées pour fond clair et sombre).
  - Explication concise de `tempfile.TemporaryDirectory()` dès sa première apparition pour qu'Awa comprenne son rôle de dossier temporaire auto-nettoyé.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Le module `os` fournit des fonctions portables pour interagir avec le système d'exploitation » | f0 |
| « Le module `shutil` (*shell utilities*) fournit des opérations de haut niveau sur des fichiers ou des dossiers entiers » | f9 |
| « Cette fonction renvoie une liste contenant les noms des entrées présentes dans ce dossier » | f1 |
| « L'ordre de cette liste est arbitraire et dépend du système de fichiers » | f1 |
| « Elle ne contient jamais les entrées spéciales `.` (dossier courant) ni `..` (dossier parent) » | f1 |
| « Par défaut, si tu ne donnes aucun argument, `os.listdir()` liste le dossier de travail courant » | f1 |
| « Tu peux passer à `os.listdir()` une chaîne de caractères ou un objet **path-like** » | f2 |
| « Dans les deux cas, la fonction te renvoie des chaînes de caractères `str` avec les noms simples » | f2 |
| « Pour l'explorer en entier, tu appelles `os.walk(racine)` » | f3 |
| « À chaque dossier visité, `os.walk()` produit un tuple de trois éléments : `(dirpath, dirnames, filenames)` » | f3 |
| « `dirnames` et `filenames` ne contiennent que des noms courts, sans chemin complet » | f4 |
| « Pour reconstruire le chemin complet d'un fichier, tu dois coller `dirpath` et le nom avec `os.path.join(dirpath, name)` » | f4 |
| « Par défaut (`topdown=True`), `os.walk()` visite d'abord un dossier avant d'entrer dans ses sous-dossiers » | f5 |
| « Grâce à cet ordre, tu peux retirer un nom de `dirnames` en place pendant la boucle » | f5 |
| « La fonction `os.makedirs(chemin)` crée le dossier final ainsi que tous les dossiers intermédiaires qui manquent » | f6 |
| « Par défaut, le paramètre `exist_ok` de `os.makedirs()` vaut `False` » | f7 |
| « Si le dossier existe déjà, Python lève une exception `FileExistsError` et stoppe le script » | f7 |
| « Pour éviter ce blocage lorsque tu relances un script de rangement, passe toujours `exist_ok=True` » | f7 |
| « Le module `os` ne fournit pas de fonction simple pour copier un fichier : c'est le rôle du module `shutil` » | f9 |
| « Avec `shutil.copy(src, dst)`, Python copie le contenu du fichier ainsi que ses permissions » | f10 |
| « Si `dst` est un dossier existant, la copie garde le même nom de fichier à l'intérieur de ce dossier » | f10 |
| « En revanche, `shutil.copy()` ne conserve pas les **métadonnées** du fichier » | f10 |
| « Pour conserver un maximum de métadonnées lors d'une sauvegarde ou d'un archivage, utilise plutôt `shutil.copy2(src, dst)` » | f11 |
| « Garde toutefois en tête qu'aucune des deux fonctions ne copie absolument toutes les métadonnées système » | f12 |
| « Pour déplacer un fichier ou tout un dossier, appelle `shutil.move(src, dst)` » | f13 |
| « En interne, `shutil.move()` essaie d'abord un renommage rapide (`os.rename()`) si source et destination sont sur le même disque » | f14 |
| « Si le déplacement traverse deux disques différents, Python copie l'élément avec `copy2()` puis supprime l'original » | f14 |
| « Pour effacer un fichier isolé, utilise `os.remove(chemin)` » | f8 |
| « Si le fichier n'existe pas, Python lève une exception `FileNotFoundError` » | f8 |
| « Si tu passes le chemin d'un dossier à `os.remove()`, Python refuse et lève une erreur `OSError` » | f8 |
| « dès qu'un dossier contient des fichiers ou des sous-dossiers, il faut appeler `shutil.rmtree(chemin)` » | f15 |
| « Son argument doit pointer vers un vrai dossier, et non vers un lien symbolique vers un dossier » | f15 |
| « La méthode `Path.walk()` n'existe qu'à partir de Python 3.12 » | f16 |
| « Les méthodes `Path.copy()` et `Path.move()` n'arrivent qu'en Python 3.14 » | f17 |
| « Comme la formation cible Python 3.11 et plus, tu dois connaître `shutil` » | règle de la formation |
