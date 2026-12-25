# Journal de production — `0.1/pipelines-generateurs`

## Plan

- **Décisions** :
  - Fil rouge : suivi des ventes de beignets et boissons de Fatou et Ibrahima au marché de Sandaga (et point de vente Plateau pour la fusion avec `yield from`).
  - Comme `open()` et `with` sont enseignés au chapitre 13 (« Les fichiers »), les exemples utilisent `io.StringIO` pour simuler un flux texte ligne par ligne en mémoire tout en restant 100 % auto-contenus et exécutables. Le lien avec `open()` au chapitre 13 est explicitement annoncé.
  - Trois exemples progressifs : (1) trace d'exécution paresseuse ligne par ligne, (2) filtrage + aperçu borné avec `itertools.islice()` + reconstruction du pipeline avec une fonction dédiée, (3) fusion de deux flux avec `yield from` et une expression génératrice.
- **Écarté** :
  - Les coroutines avancées (`.send()` et `.throw()`) ne sont pas abordées ici pour ne pas surcharger une leçon d'initiation aux pipelines.
- **Doutes** :
  - Aucun doute technique : tous les faits s'appuient sur la documentation officielle Python 3.

## Rédaction

- **Analogie** : chaîne d'embouteillage de jus de bissap à Dakar (rincer, remplir, boucher bouteille par bouteille), avec sa limite (en Python, une seule ligne avance à la fois, tirée depuis la fin).
- **Table des affirmations** :

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Tu as déjà vu qu'un itérateur représente un **flux** (*stream*)… » | f1 |
| « Tu sais aussi qu'un générateur produit une valeur avec `yield`… » | f4 |
| « Les générateurs et les expressions génératrices consomment ainsi bien moins de mémoire… » | f3 |
| « L'idée clé consiste à brancher plusieurs petites fonctions génératrices… » | f2 |
| « En Python, les objets de flux d'entrée-sortie basés sur `IOBase` suivent le protocole d'itération… » | f5 |
| « Pour tester tes pipelines dès maintenant sans créer de fichier sur le disque, la bibliothèque standard offre `io.StringIO`… » | f6 |
| « Cet outil crée un flux texte directement en mémoire… » | f6 |
| « Utilise plutôt `itertools.islice(iterable, stop)`… » | f9 |
| « Cette fonction renvoie un itérateur qui s'arrête après `stop` éléments… » | f9 |
| « Python propose la syntaxe **`yield from`** pour simplifier ce cas… » | f7 |
| « Quand tu écris `yield from expression`, l'expression doit être un itérable… » | f7 |
| « Toutes les valeurs produites en parcourant cet itérable sont transmises directement… » | f7 |
| « Dès que le premier sous-générateur a terminé, `yield from` passe automatiquement au flux `plateau`… » | f8 |
