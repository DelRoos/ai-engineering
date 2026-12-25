# Journal de production — 0.1/comprehension-ou-boucle

## Recherche

- **Décisions** : Utilisation exclusive des sources officielles Python en cache dans `pages/` : PEP 8 (lisibilité, limite à 79 caractères, coupure implicite dans les crochets, exception quand une règle nuit à la lisibilité), tutoriel officiel `datastructures.html` (cas d'usage des compréhensions, variable de boucle qui persiste après un `for`, préférence aux fonctions intégrées), PEP 274 (boucle `for` explicite toujours possible vs idiome succinct), référence `expressions.html` (portée isolée des compréhensions) et `controlflow.html` (`break` et `continue` dans les boucles `for`/`while`).
- **Écarté** : `peps.python.org/pep-0020/` (non joignable hors ligne et absent du cache ; la citation de PEP 20 « Readability counts » est reprise directement depuis PEP 8 qui la cite mot pour mot).
- **Doutes** : Aucun.

## Extraction

- **Décisions** : 13 faits extraits (`f1` à `f13`) avec citations exactes issues des fichiers en cache.
- **Écarté** : Détails sur `map()` / `filter()` avancés ou les générateurs (chapitre 12).
- **Doutes** : Aucun.

## Plan

- **Décisions** : Fil rouge Fatou et Ibrahima au marché de Sandaga (Dakar). Analogie de la prise de commande au marché (abréviation courte vs recette détaillée) avec limite explicite sur l'allocation mémoire. Arbre de décision en 4 points dans le schéma SVG (`viewBox="0 0 360 288"`, 8 éléments).
- **Écarté** : Comparaison de performance fine avec `timeit` (hors portée du chapitre 8).
- **Doutes** : Aucun.

## Rédaction

- **Décisions** : Français niveau B1, tutoiement, phrases <= 20 mots, noms de variables en anglais, commentaires en français (étape 0), codes exécutables autonomes. Introduction de 3 termes nouveaux de catégorie B (`lisibilité`, `instruction`, `effet de bord`).
- **Table des affirmations** :

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Le guide de style officiel PEP 8 rappelle un principe clé de Guido van Rossum : un code est lu bien plus souvent qu'il n'est écrit » | f1 |
| « PEP 8 cite aussi le Zen de Python (PEP 20) : « La lisibilité compte » » | f2 |
| « Une compréhension est un outil syntaxique plus concis qu'une boucle `for` classique » | f11 |
| « Mais une boucle `for` explicite reste toujours possible en Python » | f11 |
| « PEP 8 précise même qu'il faut écarter une règle de style si elle rend le code moins lisible » | f6 |
| « Une compréhension brille quand tu veux construire une nouvelle collection en transformant ou en filtrant un itérable » | f7 |
| « C'est son usage naturel dans le tutoriel officiel de Python » | f7 |
| « Pour une transformation simple, comme calculer les carrés d'une suite de nombres, elle est plus concise et plus lisible » | f8 |
| « Dans une boucle `for` classique, la variable de boucle continue d'exister après la fin de la boucle » | f9 |
| « Elle peut même écraser une variable du même nom déjà présente dans ton script » | f9 |
| « À l'inverse, dans une compréhension, la variable de boucle reste isolée à l'intérieur et ne déborde pas à l'extérieur » | f12 |
| « PEP 8 recommande de limiter les lignes à 79 caractères au maximum » | f3 |
| « Un retour à la ligne automatique dans un éditeur casse la structure visuelle du code et le rend plus difficile à lire » | f4 |
| « Si ta compréhension est simple mais un peu longue, tu peux la couper proprement sur plusieurs lignes à l'intérieur des crochets » | f5 |
| « Les instructions `break` et `continue` appartiennent aux boucles `for` et `while` » | f13 |
| « Le tutoriel officiel conseille de préférer les fonctions intégrées aux structures complexes dans le code réel » | f10 |
