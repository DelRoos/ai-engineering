# Journal de production — 0.1/decouper

## Plan

- **Décisions** :
  - Rester strictement au niveau du chapitre 10 : pas de `*args`/`**kwargs`, pas de `lambda`, pas d'annotations de type ni de docstrings (chapitre 11). Les commentaires sont en français conformément aux règles de l'étape 0.
  - Fil rouge : Fatou et Ibrahima au marché de Sandaga (bilan des ventes de beignets, nettoyage des montants, remise, formatage du reçu).
  - Montrer clairement le passage d'une fonction monolithique à 4 petites fonctions composées par une fonction orchestratrice, puis montrer comment cette modularité simplifie les tests unitaires et la réutilisation.
- **Écarté** :
  - Les concepts avancés de programmation fonctionnelle (`map`, `filter`, `functools`, `lambda`) mentionnés plus loin dans le `Functional Programming HOWTO` : hors programme du chapitre 10.
- **Doutes** :
  - Aucun doute sur les faits sourcés : toutes les affirmations reposent sur `Functional Programming HOWTO`, le tutoriel Python, PEP 8 et PEP 20.

## Rédaction

- **Décisions** :
  - Structure complète du guide pédagogique § 1.4 : problème du fil rouge, mécanisme en 4 étapes, analogie de la cuisine de beignets avec sa limite, schéma SVG 360px, 2 exemples progressifs et exécutables, 2 erreurs fréquentes, 2 mini-exercices avec solutions raisonnées, « À retenir ».
  - Nouveaux termes proposés pour le glossaire : `modularité` (B), `composabilité` (B), `test unitaire` (B).
- **Table des affirmations** :

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Découper un problème consiste à séparer un grand traitement en plusieurs petites étapes simples » | f1 |
| « Chaque étape devient une fonction courte qui reçoit des données en entrée et renvoie un seul résultat clair en sortie » | f1 |
| « Au lieu d'écrire une grosse fonction qui fait tout en même temps, tu construis plusieurs petites briques spécialisées » | f2 |
| « Chaque brique accomplit une seule tâche bien définie » | f2 |
| « Le Zen de Python (PEP 20) résume cette philosophie en deux principes célèbres » | f9 |
| « Simple vaut mieux que complexe, et plat vaut mieux qu'imbriqué » | f9 |
| « Une petite fonction doit faire une seule chose, et la faire bien » | f2 |
| « Il est beaucoup plus facile de spécifier, d'écrire et de lire une fonction à rôle unique… » | f2 |
| « Le guide PEP 8 rappelle que le code est lu bien plus souvent qu'il n'est écrit » | f8 |
| « Choisis donc un nom de fonction précis en snake_case… » | f7 |
| « Le Zen de Python ajoute que si une fonction est facile à expliquer, c'est souvent une bonne piste » | f10 |
| « Sépare aussi chaque fonction par des lignes vides, comme le conseille le tutoriel officiel Python » | f6 |
| « Garde tes fonctions de calcul pures : elles reçoivent des nombres ou des listes, et renvoient un résultat avec return » | f1 |
| « Cette capacité à combiner des briques simples pour bâtir un programme plus grand s'appelle la composabilité » | f5 |
| « Chaque petite fonction forme un point de contrôle clair entre ses entrées et sa sortie » | f3 |
| « Si le bilan final est faux, tu vérifies les résultats intermédiaires étape par étape… » | f3 |
| « Un test unitaire vérifie une seule fonction isolée en lui donnant une entrée choisie et en contrôlant sa sortie » | f4 |
| « Tu n'as pas besoin de simuler tout le programme pour tester si la remise s'applique bien… » | f4 |
| « Enfin, tu te constitues peu à peu une boîte à outils réutilisable » | f5 |
| « Tu pourras reprendre clean_amounts ou apply_discount dans le bilan de la semaine… » | f5 |
