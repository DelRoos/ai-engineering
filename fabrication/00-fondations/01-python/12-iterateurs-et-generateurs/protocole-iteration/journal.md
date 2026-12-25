# Journal de production — 0.1/protocole-iteration

## Plan

- **Décisions** :
  - Présentation minimaliste de `class`, `__init__` et `self` avec renvoi explicite au chapitre 15 (« Les classes »), conformément à la consigne.
  - Progression en trois temps : (1) mécanisme `for` -> `iter()` -> `__iter__()` et `next()` -> `__next__()` / `StopIteration` ; (2) itérateur simple (`BeignetBatch`, `__iter__` renvoie `self`) ; (3) distinction entre itérateur jetable et conteneur réutilisable (`SalesBook` + `SalesIterator`) + contrat après épuisement (`StepCounter`).
  - Fil rouge : Fatou et son neveu Ibrahima au marché de Sandaga (Dakar), montants en FCFA.
- **Écarté** :
  - `__getitem__` (protocole de séquence historique) : hors objectif et source de confusion avant les classes complètes.
  - Itérateurs asynchrones (`__aiter__`, `__anext__`, `StopAsyncIteration`) : hors programme du module 0.1.
- **Doutes** : Aucun ; tous les faits sont sourcés dans la documentation officielle Python 3.

## Rédaction

- **Décisions** :
  - Vocabulaire technique : `protocole d'itération` (catégorie B), `__iter__`, `__next__`, `StopIteration` (catégorie A).
  - Les trois blocs Python sont autonomes et exécutables.
  - Schéma SVG `assets/protocole-iteration-schema.svg` en `viewBox="0 0 400 220"` avec police 16 px.

### Table des affirmations

| Phrase (début) | Fait ou règle |
| --- | --- |
| « En arrière-plan, la boucle `for` appelle d'abord `iter(objet)`… » | f1 |
| « Lorsqu'il n'y a plus de valeur à fournir, l'itérateur lève… » | f2 |
| « Ils délèguent le travail à deux méthodes spéciales… » | f5 |
| « Ensemble, ces deux méthodes forment le protocole d'itération… » | f5 |
| « Tirer le ticket suivant avec `next(it)` revient à appeler… » | f3 |
| « Quand le rouleau est vide, le distributeur signale la fin… » | f10 |
| « L'analogie a toutefois une limite importante : un rouleau jetable… » | f9 |
| « Si ta classe définit déjà `__next__()`, sa méthode `__iter__()`… » | f4 |
| « Cette méthode `__iter__()` qui renvoie l'itérateur lui-même… » | f6 |
| « S'il n'y en a plus, tu arrêtes le parcours avec… » | f2 |
| « Si tu lances une deuxième boucle `for` sur la même variable… » | f9 |
| « À l'inverse, un objet conteneur comme une liste produit… » | f9 |
| « Pour rendre ton propre objet réutilisable sur plusieurs boucles… » | f7 |
| « Le conteneur stocke les données… et sa méthode `__iter__()` crée… » | f9 |
| « Une fois que la méthode `__next__()` d'un itérateur a levé `StopIteration`… » | f8 |
| « Un itérateur qui repartirait tout seul au début… » | f8 |
| « Quand tu as besoin d'un itérateur simple à usage unique… » | f4 (et tutorial 9.9) |
