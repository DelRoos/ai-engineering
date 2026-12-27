# Consignes communes aux exercices 0.3-ex14 à ex16 (chapitre 4, « Mesurer les performances »)

Décidées par l'intégrateur le 27 décembre 2026. Les règles des chapitres 1 à 3 valent ici
(`../03-deboguer/consignes-exercices.md` et celles qu'elle cite), avec `outils/production/consignes/exercice.md`.

- Dossiers dans `00-fondations/03-qualite/exercices/`, objectif O5, **difficulté 2**, statut `brouillon`.
- **Ne juge jamais une durée absolue** : le PC d'Awa et le serveur de contrôle sont plus lents et irréguliers.
  Juge ce qui est stable : le résultat, le nombre d'appels ou de comparaisons (objets espions), le nombre de
  lectures du fichier, le pic de `tracemalloc` avec une large marge, ou, à défaut, un rapport de durées entre
  deux tailles, avec un écart énorme (facteur 10 au moins) entre une bonne et une mauvaise réponse.
- Le résultat juste est jugé d'abord : une version rapide et fausse est refusée, avec un message qui le dit.
- Une mesure faite par l'apprenant (nom de la fonction la plus lente, nombre d'appels lu dans cProfile) se note
  dans une constante et se vérifie. Une durée notée ne se vérifie pas : dis-le dans l'énoncé.
- L'énoncé dit le but chiffré en termes stables, et montre comment le mesurer soi-même.
- Pas de réseau, pas de date du jour, solution sous 10 s, contrôle rejoué 10 fois sans échec, dont 3 avec le PC chargé.
- Aucun mot `SyntaxError` ou `ImportError` dans une fonction de test visible dans la trace : mets-le dans une
  fonction avec `__tracebackhide__`, sinon `check.py --production` croit que le starter plante.
- **Ne lance pas `check.py --production`** : l'intégrateur le fait. Retire tes caches. Aucun commit.

| Exercice | Dossier | Notions | Idée |
| --- | --- | --- | --- |
| 0.3-ex14 | `14-trouver-le-coupable` | `mesurer-temps`, `profiler-code` | Une coopérative de cacao à Daloa (Côte d'Ivoire) : le bilan des pesées est lent. Trois fonctions suspectes, la plus longue à lire est innocente. Awa profile, note dans `enquete.py` la fonction coupable (`tottime`) et un nombre d'appels, puis corrige seulement elle, sans changer le bilan. |
| 0.3-ex15 | `15-tenir-en-memoire` | `memoire-programme` | Les relevés de pluie d'une année pour des stations du Burkina Faso : le programme charge tout en liste. Awa le réécrit pour lire ligne par ligne, avec le même résultat et un pic de mémoire qui ne grandit pas avec le fichier. |
| 0.3-ex16 | `16-bilan-accelerer-un-bilan` | `timeit`, `optimiser-boucles` et tout le chapitre | Bilan. Un marché de Lubumbashi (RDC) : le rapport par vendeur relit un fichier à chaque tour et a des boucles imbriquées. Les tests sont fournis et verts. Awa accélère sans changer aucun résultat ; on compte les lectures et les comparaisons. |
