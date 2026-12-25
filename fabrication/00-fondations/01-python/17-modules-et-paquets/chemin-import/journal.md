# Journal — `0.1/chemin-import`

## Recherche

- Consulté avec `lire_page.py` : `5. The import system` (`reference/import.html`), `6. Modules` (`tutorial/modules.html`), `sys` (`library/sys.html`), `1. Command line and environment` (`using/cmdline.html`), `Built-in Exceptions` (`library/exceptions.html`).
- Les 5 sources officielles de la Python Software Foundation couvrent l'ordre de recherche (`sys.modules`, `sys.builtin_module_names`, `sys.path`), l'initialisation de `sys.path` selon le mode de lancement (`script.py`, `-m`, `-c`/REPL, `PYTHONPATH`, `-P`), le masquage (*shadowing*) d'un module standard par un fichier local et la distinction entre `ImportError` et `ModuleNotFoundError`.

## Plan

- **Fil rouge** : boutique de tissus d'Awa à Lomé (Togo), puis atelier à Kpalimé dans le mini-exercice 1.
- **Décisions** :
  - Expliquer les 3 niveaux de recherche dans l'ordre (`sys.modules` -> modules intégrés -> `sys.path`), puis l'initialisation de `sys.path`, le piège du masquage (*shadowing*), et enfin le diagnostic `ModuleNotFoundError` / `ImportError`.
  - Dans l'exemple 1, vérifier des propriétés déterministes (`isinstance(sys.path, list)`, `'json' in sys.modules`) plutôt que d'imprimer un chemin absolu dépendant de la machine.
  - Dans l'exemple 2, simuler le masquage avec `tempfile.TemporaryDirectory()` et deux fichiers `tarifs.py` pour garantir une exécution reproductible et isolée.
- **Écarté** : ne pas utiliser `importlib.reload()` ni les `namespace packages` (hors périmètre de la leçon).
- **Doutes** : aucun.

## Rédaction

- **Analogie** : recherche d'un carnet de commandes dans une boutique (comptoir -> tiroir fixe de la caisse -> étagères dans l'ordre en commençant par son sac), avec sa limite (Python prend toujours le premier fichier trouvé sans vérifier l'auteur).
- **Schéma** : `assets/chemin-import-schema.svg` (`viewBox="0 0 400 420"`, 5 boîtes principales + flèche de sortie, police 14–15 px, contraste adapté aux modes clair et sombre).
- **Nouveaux termes à ajouter au glossaire (`docs/glossaire.md`)** :
  - `sys.path` (catégorie A, *sys.path*) : liste de chaînes de caractères contenant les dossiers où Python cherche les modules lors d'un import.
  - `PYTHONPATH` (catégorie A, *PYTHONPATH*) : variable d'environnement qui ajoute des dossiers au début de `sys.path` (après le dossier du script).
  - `ModuleNotFoundError` (catégorie A, *ModuleNotFoundError*) : exception (sous-classe d'`ImportError`) levée quand Python ne trouve pas le module demandé dans `sys.path`.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « D'abord, Python regarde dans sys.modules. » | f18 |
| « C'est un dictionnaire en mémoire qui associe chaque nom de module aux modules déjà chargés. » | f7 |
| « Par efficacité, chaque module n'est importé qu'une seule fois pendant une session de l'interpréteur. » | f1 |
| « Si le module s'y trouve déjà, Python le réutilise tout de suite sans relire le disque. » | f18 |
| « C'est pourquoi, si tu modifies un fichier pendant une session interactive, Python garde l'ancienne version… » | f1 |
| « Ensuite, si le module manque en mémoire, Python cherche parmi les modules intégrés… » | f2 |
| « Le tuple sys.builtin_module_names contient les noms de tous les modules compilés… » | f2, f19 |
| « Il parcourt alors, un par un, les dossiers de sys.path… » | f3 |
| « Au démarrage, Python construit la liste de chaînes sys.path selon ta façon de le lancer. » | f8, f10 |
| « Avec python script.py, il ajoute le dossier qui contient le fichier script.py. » | f10 |
| « Avec python -m module, il ajoute ton dossier de travail courant. » | f9 |
| « L'option -m demande à Python de localiser le module via le mécanisme d'import standard. » | f15 |
| « Avec python -c ou le mode interactif, il ajoute une chaîne vide "", qui désigne aussi le dossier courant. » | f11 |
| « À partir de Python 3.11, l'option -P ou la variable PYTHONSAFEPATH empêche d'ajouter ce premier dossier. » | f12, f20 |
| « En deuxième position viennent les dossiers listés dans la variable d'environnement PYTHONPATH. » | f8, f14 |
| « Comme la variable PATH du shell, elle contient un ou plusieurs chemins de dossiers. » | f14 |
| « Ils sont séparés par : sous Linux ou macOS, et par ; sous Windows. » | f14 |
| « Python ignore en silence les dossiers de PYTHONPATH qui n'existent pas. » | f14 |
| « En fin de liste, Python ajoute les dossiers par défaut de ton installation. » | f5, f8 |
| « On y trouve la bibliothèque standard, puis le dossier site-packages géré par le module site. » | f5 |
| « Tu peux aussi modifier sys.path depuis un programme Python… » | f13 |
| « Seules les chaînes de caractères y sont prises en compte lors d'un import. » | f13 |
| « Si tu crées un fichier random.py ou csv.py dans le dossier de ton script, Python le trouve en premier. » | f6 |
| « Il charge ton fichier local à la place du module officiel de la bibliothèque standard. » | f6 |
| « Dans la grande majorité des cas, ce remplacement est une erreur involontaire. » | f6 |
| « L'exception ImportError survient quand Python rencontre un problème pour charger un module… » | f16 |
| « L'exception ModuleNotFoundError (erreur de module introuvable) est une sous-classe d'ImportError. » | f17 |
| « Python la lève uniquement quand le module demandé reste introuvable après avoir parcouru tout sys.path. » | f17 |
