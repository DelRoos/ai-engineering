# Journal de production — `0.1/pathlib`

## Plan

- **Décisions** :
  - Couvrir `from pathlib import Path`, l'opérateur `/`, les attributs de décomposition (`.parent`, `.name`, `.stem`, `.suffix`), les tests sur le disque (`.exists()`, `.is_file()`, `.is_dir()`), la création de dossiers (`.mkdir(parents=True, exist_ok=True)`), la lecture/écriture rapide (`.read_text()`, `.write_text()`, `.open()`) et le parcours (`.iterdir()`, `.glob()`).
  - Fil rouge : Aminata qui organise les factures et reçus de sa boutique à Abidjan par année et par mois sur Linux et Windows.
  - Analogie de l'adresse postale structurée avec des cases séparées (vs une phrase écrite à la main).
- **Écarté** :
  - Les classes pures (`PurePath`, `PurePosixPath`, `PureWindowsPath`), `Path.walk()`, `copy()`, `move()` (nouveautés 3.12/3.14) et la manipulation fine de permissions/liens symboliques pour rester focalisé sur l'essentiel du chapitre 13.
  - L'ancien module `os.path` et `shutil`, traités dans la leçon suivante (`os-shutil`).
- **Doutes** :
  - Aucun : tous les comportements et signatures sont vérifiés dans la documentation officielle Python (`library/pathlib.html`).

## Rédaction

- **Décisions** :
  - Trois exemples exécutables autonomes : décomposition d'un `Path` (`.as_posix()`, `.parent`, `.name`, `.stem`, `.suffix`), création de dossiers + écriture/lecture avec `tempfile.TemporaryDirectory()`, et parcours/filtrage avec `.iterdir()` et `sorted(folder.glob("*.txt"))`.
  - Utilisation de `.as_posix()` dans l'Exemple 1 et l'Erreur 1 pour garantir une sortie identique sous Windows et Linux.
  - Schéma SVG sobre (`360 × 360`, texte >= 14 px, couleurs contrastées sur fond clair et sombre).
  - Suite à la relecture expert : distinction explicite entre `.open("r", encoding="utf-8")` (lecture d'un gros fichier) et `.open("a", encoding="utf-8")` (ajout en fin de fichier), inversion du scénario de départ (`\` Windows -> Linux), clarification de l'instanciation `Path(...)`, ajout de `.iterdir()` dans le schéma SVG et mise en anglais des noms de variables dans le texte.
- **Écarté** :
  - `Path.rglob()` et `Path.walk()` pour garder la leçon centrée sur un seul niveau d'arborescence (sauf mention du motif `"**/*.txt"` avec `.glob()`).
- **Doutes** :
  - Aucun.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Tu construis un objet chemin structuré, adapté au système de la machine » | f1 |
| « De même, créer un objet Path ne crée aucun fichier ni dossier sur ton disque… » | f1 |
| « Quand tu crées un objet avec Path(...), Python choisit la classe adaptée… » | f1 |
| « Tu peux créer un Path de trois façons courantes… » | f4, f5 |
| « Place l'opérateur / directement entre un objet Path et une chaîne… » | f2 |
| « Tu peux passer cet objet Path directement à open()… » | f3 |
| « L'objet Path donne accès à quatre attributs très utiles… » | f6, f7, f8, f9 |
| « Attention au cas des fichiers qui ont plusieurs points dans leur nom… » | f7, f8 |
| « Tu peux même remonter de deux dossiers en enchaînant .parent… » | f9 |
| « L'objet Path propose trois méthodes de test qui renvoient True ou False… » | f10, f11, f12 |
| « De plus, ces méthodes renvoient simplement False si le chemin est absent… » | f10, f11, f12 |
| « Par défaut, Python refuse de créer un dossier si un dossier parent manque… » | f16, f17 |
| « Pour préparer un dossier de sauvegarde en début de script, ajoute parents=True… » | f16 |
| « Chacun ouvre le fichier, lit ou écrit tout le texte, puis referme le fichier… » | f13, f14 |
| « D'abord, .write_text() écrase le fichier s'il existe déjà… » | f13, f14 |
| « La méthode .open() s'utilise exactement comme open() » | f15 |
| « Pour explorer le contenu d'un dossier existant, tu disposes de deux méthodes… » | f18, f19 |
| « Pour chercher aussi dans les sous-dossiers, utilise le motif "**/*.txt" » | f19 |
| « Passe donc toujours le résultat dans sorted() si tu veux une liste triée… » | f18, f19 |
| « Cause : le morceau placé à droite de / commence par /… » | f2 |
| « Symptôme : folder.mkdir() lève FileNotFoundError… » | f16, f17 |
