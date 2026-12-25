# Journal — `0.1/concevoir-classes`

## Recherche

- Consulté avec `lire_page.py` : `PEP 20`, `PEP 8`, `9. Classes`, `dataclasses`, `abc`, `Functional Programming HOWTO`.
- Les 6 sources officielles de la Python Software Foundation couvrent directement la simplicité et la lisibilité (`PEP 20`), les conventions et la conception des attributs/classes (`PEP 8`, `9. Classes`), les `dataclasses` et `frozen=True` (`dataclasses`), les contrats abstraits (`abc`), ainsi que l'approche multi-paradigme, la modularité, les effets de bord et la testabilité (`Functional Programming HOWTO`).

## Plan

- **Fil rouge** : stand de beignets de Fatou au marché de Sandaga (Dakar) avec Ibrahima, puis kiosque de jus d'Aminata à Abidjan dans le mini-exercice 1.
- **Décisions** :
  - Structurer la leçon en 4 axes : responsabilité unique, choix fonction / `dataclass` / classe, composition vs héritage (+ `abc`), isolation de la logique métier par rapport aux entrées/sorties.
  - Garder 3 exemples Python autonomes et exécutables avec `assert` et `print()` pour prouver la testabilité sans clavier ni fichier.
- **Écarté** : pas de framework de test avancé (`pytest` fixtures ou `unittest.mock`), car les `assert` et un faux composant `MemoryWriter` suffisent et restent accessibles à l'étape 0.1.
- **Doutes** : aucun.

## Rédaction

- **Analogie** : répartition des rôles au stand de Sandaga (Fatou prépare, Ibrahima tient la caisse, le livreur assure les courses), avec sa limite (en code, les frontières sont strictes).
- **Schéma** : `assets/concevoir-classes-schema.svg` (`viewBox="0 0 360 360"`, 6 boîtes, police 13.5–15 px, séparation nette entre interface I/O et logique métier).
- **Nouveaux termes pour le glossaire** :
  - `responsabilité unique` (catégorie B, *single responsibility*)
  - `logique métier` (catégorie B, *business logic*)
  - `entrées/sorties` (catégorie B, *input/output*)

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « En Python, une classe regroupe des données et des fonctions… » | f7 |
| « Le guide de conception de Python rappelle que la simplicité vaut mieux… » | f1 |
| « Si une implémentation s'explique facilement, elle part souvent sur une bonne base. » | f3 |
| « Une petite brique qui fait une seule chose reste plus facile à spécifier… » | f15 |
| « Python accepte la programmation orientée objet, mais il ne l'impose pas… » | f14 |
| « Le décorateur @dataclass génère automatiquement __init__() et __repr__()… » | f10 |
| « Avec frozen=True, Python lève même une erreur… » | f11 |
| « Crée une vraie classe seulement quand un état interne et ses règles… » | f8 |
| « Nomme tes classes en CapWords… selon PEP 8. » | f6 |
| « Décide quels attributs sont publics, et expose directement les données simples… » | f4, f5 |
| « Une sous-classe reprend les méthodes de sa classe de base… » | f9 |
| « Utilise alors le module abc pour définir une classe de base abstraite… » | f12 |
| « Python empêche d'instancier une sous-classe tant que ses méthodes abstraites… » | f13 |
| « Afficher à l'écran ou écrire sur disque sont des effets de bord… » | f16 |
| « Une fonction isolée sans dépendance au système se teste ainsi facilement unitairement. » | f17 |
