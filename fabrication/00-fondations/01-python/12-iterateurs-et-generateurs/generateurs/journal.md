# Journal de production — 0.1/generateurs

## Plan

- **Décisions** :
  - Un seul sujet traité en profondeur : les fonctions génératrices avec `yield` (création de l'objet générateur, pause/reprise de l'état local, arrêt sur `StopIteration` et comparaison avec `return`).
  - Fil rouge : Fatou et Ibrahima au marché de Sandaga à Dakar (numérotation de tickets de commande et filtrage des ventes en FCFA).
  - Analogie du distributeur de tickets d'une agence de mobile money, avec sa limite explicite (un générateur épuisé ne se recharge pas sans rappeler la fonction).
- **Écarté** :
  - Les expressions génératrices (`(x for x in ...)`), `yield from`, `send()`, `throw()`, `close()` et la lecture de fichiers (`open()`), qui appartiennent à d'autres notions ou chapitres ultérieurs.
- **Doutes** :
  - Aucun : tous les faits techniques proviennent de la documentation officielle Python 3.15 lue avec `lire_page.py`.

## Rédaction

| Phrase (début) | Fait ou règle |
| --- | --- |
| « En Python, tu utilises le mot-clé **yield**… » | f1 |
| « Dans une fonction classique, l'instruction `return`… » | f8 |
| « Dès que tu places au moins un `yield`… » | f1 |
| « Quand tu appelles cette fonction génératrice… » | f2 |
| « À la place, il crée et renvoie un objet appelé **générateur**… » | f10 |
| « Python fabrique automatiquement pour lui les méthodes `__iter__()` et `__next__()`… » | f6 |
| « L'exécution du code démarre seulement au premier appel à `next()`… » | f4 |
| « À ce moment précis, `yield` envoie la valeur indiquée… » | f4 |
| « Python garde en mémoire toutes les variables locales… » | f5 |
| « Lorsque tu appelles `next()` une nouvelle fois… » | f3 |
| « Quand le code arrive à la dernière ligne… » | f7 |
| « Il signale que le générateur est terminé… » | f9 |
| « Si tu écris une valeur après ce `return`… » | f9 |
| « La variable locale `offset` garde sa valeur… » | f5 |
| « Lorsque `range(3)` est fini… » | f7 |
| « appeler une fonction génératrice crée seulement l'objet générateur… » | f2 |
