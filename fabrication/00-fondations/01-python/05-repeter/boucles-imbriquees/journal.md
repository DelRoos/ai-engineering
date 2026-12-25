# Journal de production — 0.1/boucles-imbriquees

## Plan

- **Décisions** :
  - Rester strictement sur `for ... in range(...)`, `while`, `if`, `break`, `continue`, accumulateurs et `f-strings`, sans utiliser de listes (`list`), tuples ou `enumerate` qui ne sont enseignés qu'aux chapitres 6 et 7.
  - Utiliser `range(100, 201, 50)` dans le mini-exercice 2 (ou une boucle `for` sur `range`) afin d'éviter toute écriture de tuple ou de liste.
  - Ancrer tous les exemples sur le fil rouge de Fatou et Ibrahima au marché de Sandaga à Dakar (jours de marché, fournées, prix en FCFA).
- **Écarté** :
  - Parcourir une liste de listes (matrice), car les listes ne sont vues qu'au chapitre 6.
- **Doutes** :
  - Aucun : tous les faits techniques sont couverts par la documentation officielle Python (`compound_stmts.html`, `simple_stmts.html`, `controlflow.html`).

## Rédaction

- **Décisions** :
  - Ajout d'une section sur la boucle interne qui dépend de la boucle externe (`range(2, n)` du tutoriel Python) et d'une explication sur l'arrêt des deux boucles avec un indicateur booléen (`stop = False` / `stop = True`).
  - Utilisation de l'italique pour l'emphase ordinaire afin que seuls les 3 nouveaux termes techniques apparaissent en gras dans `tableau-faits.md`.
  - Correction suite à la relecture expert : rectification du nombre de lignes dans le symptôme d'erreur d'indentation (8 lignes au lieu de 6) et précision de la réduction à 2 jours dans la légende du schéma.
- **Écarté** :
  - Listes et tuples (chapitres 6 et 7), non encore enseignés.

| Phrase (début) | Fait ou règle |
| --- | --- |
| « La documentation officielle précise que ce bloc indenté peut contenir d'autres instructions composées. » | f1 |
| « La boucle interne exécute alors *tous* ses tours du début à la fin. » | f2 |
| « C'est le cas dans le tutoriel officiel de Python. » | f6 |
| « D'après la référence du langage Python, `break` termine uniquement la boucle englobante la plus proche. » | f4 |
| « De même, `continue` passe directement au tour suivant de la boucle englobante la plus proche. » | f5 |
| « Le tutoriel officiel de Python illustre ce comportement sur la recherche de nombres premiers. » | f6 |
| « Une boucle `for` réaffecte sa variable de contrôle à chaque tour. » | f3 |
| « Cette affectation écrase toute valeur précédente gardée dans cette variable, même si elle vient du bloc de la boucle. » | f3 |
