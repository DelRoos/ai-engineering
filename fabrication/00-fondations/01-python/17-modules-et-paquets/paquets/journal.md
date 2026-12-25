# Journal de production — 0.1/paquets

## Plan

- **Décisions** :
  - Fil rouge : l'application de la coopérative de cacao à Daloa (Côte d'Ivoire), où Mariam et Koffi rangent leurs fichiers `.py` dans une arborescence `coop_app/` (`billing/` et `storage/`).
  - Un seul sujet : structurer un package avec `__init__.py` (`regular package` vs `namespace package`), importer des sous-modules (import absolu vs import relatif `.` / `..`) et contrôler l'interface publique (`__all__`).
  - Exemples autonomes et exécutables : utilisation de `tempfile.TemporaryDirectory()`, `pathlib.Path` et `sys.path` pour créer les fichiers du package à la volée, afin que chaque bloc `python` tourne seul via `contenu.py --executer` (avec une courte explication sous le code pour Awa).
- **Écarté** :
  - La recherche sur `sys.path` en détail et `python -m` / `if __name__ == "__main__"` : réservés aux leçons suivantes du chapitre 17 (`chemin-import` et `main`). On se limite ici à mentionner l'erreur d'import relatif dans le script principal sans développer `sys.path` ni `__main__` en profondeur.
  - Les hooks d'import (`sys.meta_path`, `importlib.machinery`) : hors niveau 0.1.
- **Doutes** :
  - Aucun doute sur les faits techniques : `docs.python.org/3/tutorial/modules.html`, `docs.python.org/3/reference/import.html`, `docs.python.org/3/reference/simple_stmts.html` et `pep-0008` ont été lus via `lire_page.py` et couvrent tous les points demandés.

## Rédaction

- **Décisions** :
  - Analogie du classeur à intercalaires pour distinguer le package (classeur), le sous-package (intercalaire), le module (fiche) et `__init__.py` (intercalaire de garde exécuté à l'ouverture).
  - Les deux exemples et le second mini-exercice utilisent `tempfile.TemporaryDirectory()` pour rester 100 % autonomes et exécutables avec `--executer`.
  - Dans le texte d'exemple 1, explication explicite en une phrase de `tempfile.TemporaryDirectory()` (notion système non encore vue).
- **Écarté** :
  - Utilisation de l'ancien style `from package import *` dans le code exécuté : expliqué uniquement dans la théorie, les erreurs et le mini-exercice 1, conformément à PEP 8.
- **Doutes** :
  - Vérifier le nombre exact de mots avec `contenu.py` (cible : 1 200 à 2 000 mots).

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Un package regroupe plusieurs modules dans un dossier et leur donne des noms séparés par des points… » | f1 |
| « Tout comme les modules séparent les variables globales de deux fichiers, les noms pointés évitent les conflits… » | f1 |
| « En fait, Python considère tout module qui possède un attribut `__path__` comme un package. » | f5 |
| « Sur le disque, il définit deux sortes de packages : les regular packages et les namespace packages. » | f6 |
| « Un package régulier est un dossier qui contient un fichier nommé `__init__.py`. » | f6 |
| « Ce fichier est nécessaire pour que Python reconnaisse le dossier comme un package régulier. » | f2 |
| « Il protège aussi ton projet contre un piège discret : sans `__init__.py`, un simple dossier nommé `string`… » | f3 |
| « Lors du tout premier import d'un package régulier, Python exécute automatiquement le code placé dans `__init__.py`. » | f7 |
| « Les variables, fonctions ou classes définies dans ce fichier deviennent alors accessibles directement… » | f7 |
| « Dans le cas le plus simple, `__init__.py` peut rester un fichier vide. » | f4 |
| « Il peut aussi servir à préparer la configuration du package ou à exposer ses outils principaux. » | f4 |
| « À l'inverse, un namespace package ne contient pas de fichier `__init__.py`. » | f8 |
| « Cette fonctionnalité avancée permet de répartir les sous-dossiers d'un même package à plusieurs endroits… » | f8 |
| « Une fois ton package structuré, tu peux importer un sous-module de trois façons… » | f9 (et syntaxe `import`/`from` de f17) |
| « Quand tu écris `from package import item`, Python vérifie d'abord si `item` est déjà défini dans `__init__.py`… » | f9 |
| « Avec la syntaxe `import a.b.c`, chaque nom avant le dernier doit désigner un package… » | f9 (`python-tutorial-packages`) |
| « Un import absolu indique le chemin complet depuis la racine du package… » | f14 |
| « PEP 8 recommande ce style par défaut : il est plus lisible et produit des messages d'erreur plus clairs… » | f14 |
| « Un import relatif utilise des points en tête pour désigner le package courant ou un package parent. » | f16 |
| « Un seul point (`.`) désigne le package courant, et deux points (`..`) remontent d'un niveau… » | f16 |
| « D'abord, ils s'écrivent uniquement avec `from ... import ...` : écrire `import .pricing` est interdit… » | f17 |
| « Un fichier lancé directement comme script principal n'appartient à aucun package : il doit toujours utiliser des imports absolus. » | f18 |
| « Contrairement à une idée reçue, Python ne parcourt pas le dossier pour charger tous les fichiers `.py`… » | f12 |
| « Si `__all__` n'est pas défini dans `__init__.py`, Python charge seulement le package et importe les noms publics… » | f11, f12 |
| « Pour exporter certains sous-modules lors d'un import avec `*`, l'auteur du package doit définir la liste `__all__`… » | f10 |
| « PEP 8 déconseille toutefois d'utiliser `from ... import *` dans du code en production… » | f13 |
| « Trois points (`...`) remontent de deux niveaux, et ainsi de suite. » | f21 |

## Relecture expert (étape 8)

- Corrections appliquées suite au retour du relecteur expert (`relecteur-expert`, modèle `flash`) :
  - Correction du bloquant sur le masquage de `string` (rétablissement du sens exact de `f2`/`f3` : un dossier sans `__init__.py` ne masque pas `string`).
  - Correction de la contradiction sur `import a.b.c`.
  - Définition immédiate de `package régulier`, `namespace package` et `__all__` à leur première apparition, avec respect des catégories A/B.
  - Explication de `sys.path.insert` sous l'Exemple 1, réduction de l'Exemple 2 à < 40 lignes et test réel de `from coop_app.billing import *` (sans `sys.modules`).
  - Refonte de `assets/paquets-schema.svg` en `viewBox="0 0 360 300"` avec police >= 14 px et flèches orientées/légendées `.` et `..`.
  - Ajout de `f21` dans `sources.yaml` et corrections mineures de clarté et de typographie (`45 000 FCFA`).
