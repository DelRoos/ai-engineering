# Journal de fabrication — 0.1/slicing

## Plan

- **Décision** : centrer la leçon sur le slicing en lecture sur les listes et les chaînes (`[debut:fin]`, bornes omises, indices négatifs, hors limites, pas positif et négatif `[::-1]`), avec une mention claire de la création d'une nouvelle séquence et de la différence d'immuabilité entre `str` et `list`.
- **Écarté** : les détails avancés de l'affectation de tranches avec pas différent de 1 (`s[i:j:k] = t`) et l'objet `slice()`, qui relèvent d'un usage avancé non nécessaire pour l'objectif `O3`.
- **Doutes** : aucun.

## Rédaction

- **Structure** : fil rouge de Fatou au marché de Sandaga (ventes hebdomadaires et code de reçu `"SND-2026-0412"`), analogie de la bande de tissu pagne avec repères entre les motifs, schéma SVG 360 px sur `"SANDAG"[1:4]`.
- **Table des affirmations** :

| Phrase (début) | Fait ou règle |
| --- | --- |
| « Python propose un raccourci direct pour extraire toute une portion d'un seul coup : c'est le slicing… » | f1 |
| « Le slicing fonctionne sur toutes les séquences, comme les listes et les chaînes de caractères. » | f1, f5 |
| « Entre crochets, tu indiques l'indice de départ et l'indice d'arrivée, séparés par un deux-points : sequence[debut:fin]. » | f11 |
| « Le premier indice (debut) est toujours inclus dans le résultat. Le second indice (fin) est toujours exclu. » | f2 |
| « Un slice s[i:j] rassemble donc tous les éléments dont l'indice k vérifie i <= k < j. » | f7 |
| « Le trait 0 se trouve tout à gauche du premier motif. Le trait n se trouve tout à droite du dernier motif… » | f3 |
| « Pour des indices positifs dans les limites de la séquence, la longueur du morceau obtenu vaut toujours fin - debut… » | f2 |
| « Dans la syntaxe sequence[debut:fin], toutes les valeurs sont facultatives. La seule obligation est d'écrire au moins un deux-points… » | f11 |
| « Si tu omets debut, Python commence automatiquement à 0. » | f7 |
| « Si tu omets fin, Python va jusqu'au bout de la séquence, soit len(sequence). » | f7 |
| « L'expression s[:i] + s[i:] est toujours égale à s. » | f2 |
| « Sur une liste, cette écriture fabrique une nouvelle liste qui contient les mêmes éléments. » | f5 |
| « Python les convertit en ajoutant la longueur totale de la séquence, soit len(s) + i. » | f8 |
| « Quand tu écris word[42] sur un mot de six lettres, Python lève une IndexError. » | f4 |
| « Avec un slice comme word[4:42] ou word[42:], Python ne plante pas. » | f4 |
| « Il ramène simplement la borne qui dépasse à len(word), ou à 0 si elle est trop négative. » | f10 |
| « Il renvoie simplement une séquence vide : [] pour une liste ou "" pour une chaîne. » | f9 |
| « Tu peux aussi ajouter un deuxième deux-points et un troisième entier : sequence[debut:fin:pas]. » | f11 |
| « Par défaut, ce pas vaut 1. » | f10 |
| « Attention : un pas égal à 0 est interdit et provoque une erreur. » | f10 |
| « Si tu omets les bornes en écrivant sequence[::-1], Python part automatiquement de la fin pour remonter jusqu'au début. » | f10 |
| « Toute lecture par slicing crée un nouvel objet en mémoire. » | f5 |
| « Une chaîne de caractères est immuable : écrire code[4:8] = "2027" déclenche une TypeError. » | f6 |
| « Pour changer une partie d'un texte, tu dois construire une nouvelle chaîne par concaténation… » | f6 |
| « Tu peux donc affecter de nouvelles valeurs à un slice de liste pour remplacer plusieurs éléments d'un coup… » | f6 |
