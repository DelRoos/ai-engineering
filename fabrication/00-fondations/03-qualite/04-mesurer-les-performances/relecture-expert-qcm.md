# Relecture expert : QCM du chapitre 4, module 0.3 (q52 à q66), 27 décembre 2026

Fichier : `00-fondations/03-qualite/qcm/04-mesurer-les-performances.yaml`

**Verdict : aucun bloquant.** Les 15 clés sont justes, avec une seule réponse défendable à chaque fois. Il y a 3 défauts importants (q53, q61, q63) et 4 mineurs. Aucun fichier du dépôt n'a été modifié.

## Bloquant
Aucun.

## Important

### 1. q53, choix a (ligne 80) : explication fausse
- **Texte :** « Faux. L'écart se réduit à chaque ligne. »
- **Problème :** l'écart en secondes grandit. C'est le rapport qui se réduit.
- **Preuve, calculée sur le tableau montré :**

| Billets | Écart | Rapport |
| --- | --- | --- |
| 500 | 0,108 s | 13 |
| 1 000 | 0,169 s | 5,6 |
| 2 000 | 0,185 s | 1,8 |

L'erreur porte sur l'idée que la question enseigne : regarder le rapport, pas la différence.
- **Remplacement :**
```yaml
        explication: "Faux. À 500 billets, elles durent 13 fois plus que les doublons ; à 2 000, moins de 2 fois plus. Les doublons les rattrapent."
```

### 2. q61 : trop proche du mini-exercice `timeit-1`
- **Texte :** « Mohamed nettoie des plaques de voiture. Ses deux versions donnent les mêmes résultats. […] Combien gagne-t-il environ en passant de A à B ? »
- **Problème :** le mini-exercice dit « Une fonction nettoie le nom d'un client. Deux versions donnent les mêmes résultats ». Il montre aussi une version A à `50000 loops, best of 5`, puis une version B. Sa question 3 fait multiplier le gain par le nombre d'appels.
- La partie 4 de l'exercice 16 demande encore ce calcul (2,4 usec contre 900 nsec, 80 appels, `GAIN_MS`).
- La conclusion inverse ne suffit pas, car la question posée est le calcul lui-même. `consignes/qcm.md` demande une autre question sur la même sortie, ou une autre situation.
- **Remplacement :** mêmes relevés, autre question, bonne réponse toujours c.
```yaml
    difficulte: 2
    question: |
      À Nouadhibou, Mohamed contrôle des plaques de voiture. Il a deux versions justes de la même fonction. La version B est plus difficile à relire. Il la gardera seulement si elle fait gagner au moins 1 seconde par lancement. Voici ses mesures, sur son PC, la version A puis la version B :

      ```text
      50000 loops, best of 5: 5.54 usec per loop
      200000 loops, best of 5: 1.14 usec per loop
      ```

      Le programme appelle la fonction une fois par plaque. Pour quel fichier garde-t-il la version B ?
    choix:
      - id: a
        texte: "2 000 plaques : B est presque cinq fois plus rapide que A"
        explication: "Faux. Le rapport ne suffit pas. 4,4 microsecondes × 2 000 donnent 8 800 microsecondes, soit moins d'un centième de seconde."
      - id: b
        texte: "20 000 plaques : le gain total est d'environ 9 secondes"
        explication: "Faux. C'est une erreur d'unité. 4,4 × 20 000 donne 88 000 microsecondes, soit environ 0,09 seconde."
      - id: c
        texte: "2 000 000 de plaques : le gain total dépasse 8 secondes"
        explication: "Juste. Un appel gagne 4,4 microsecondes. Multiplié par 2 000 000, cela fait 8,8 s. Un petit gain compte s'il se répète beaucoup."
      - id: d
        texte: "Aucun fichier : un gain en microsecondes reste invisible"
        explication: "Faux. C'est le gain d'un seul appel. Répété assez souvent, il se compte en secondes."
    bonnes_reponses: [c]
```
- **À mettre à jour dans le journal :** la ligne de q61 et le compte des niveaux.

### 3. q63 : `.reverse()` n'est pas enseigné, et une donnée manque
- **Texte :** « `PRICES.reverse()` », et l'explication de b, « les mêmes 10 000 prix en désordre ».
- **`.reverse()` :** le journal dit que « `clear` et `reverse` viennent du module 0.1 ». Une recherche de `.reverse` dans les cours 0.1, 0.2 et 0.3 ne trouve rien. Le module 0.1 enseigne seulement l'argument `reverse=True` et la tranche `[::-1]`. `.clear()`, lui, y est bien, au chapitre 6. Un débutant peut croire que `.reverse()` trie, ce qui en ferait un code trompeur comme `.sort()`. Il ne peut pas écarter c avec le cours seul.
- **Le désordre :** l'énoncé n'en parle jamais, alors que l'explication de b s'appuie dessus.
- **Remplacement du premier paragraphe :**
```
      À Djougou, Rachid a une liste `PRICES` de 10 000 prix en désordre, dans `stock.py`. Il veut la durée de quatre opérations sur 10 000 prix. L'une d'elles, `.reverse()`, retourne la liste sur place : le premier prix passe à la fin. Il lance quatre commandes séparées, qui commencent toutes ainsi :
```
- **Proximité avec l'exemple 3 de la leçon 4.4 : acceptable.** Le cours cite déjà « un code qui vide une liste, comme `.pop()` ». Mais le choix c teste une distinction nouvelle : changer la liste n'est pas changer la quantité de travail. Il faut donc garder ce choix.
- **Journal :** corriger la phrase sur `reverse`.

## Mineur

### 4. q53, choix c (lignes 85-86) : choix incohérent
- **Texte :** « Aucune : les deux durées doublent quand le fichier double »
- **Problème :** si les deux durées doublaient, les étiquettes resteraient devant. « Aucune » ne suit donc pas de la raison donnée, et le choix s'élimine par la logique.
- **Remplacement :**
```yaml
        texte: "Aucune : les doublons les rattrapent, puis restent à égalité"
        explication: "Faux. Si la croissance continue, rien ne les arrête à égalité. À chaque doublement, ils font au moins 4 fois plus, les étiquettes environ 2 fois."
```

### 5. q53, choix d (ligne 89) : formulation trompeuse
- **Texte :** « Après trois doublements, ils passent devant. »
- **Problème :** la phrase laisse croire que le dépassement arrive au troisième doublement. Avec ×2 et ×4, il arrive dès 4 000 billets : environ 0,84 s contre 0,94 s.
- **Remplacement de la dernière phrase :** « À 16 000 billets, après trois doublements, ils sont loin devant. »
- **Contrôle :** en partant de 2 000 billets, on obtient environ 3,4 s contre 15 s. Le relevé réel du journal va dans le même sens : 8,7 s contre 19,5 s.

### 6. q64, choix d (ligne 463) : explication pas toujours vraie
- **Texte :** « Dès le premier colis de la zone, le programme s'arrête sur une erreur. »
- **Problème :** si la première zone n'a aucun colis et que la ligne est placée à la fin de la boucle des zones, il n'y a pas d'erreur.
- **Preuve (3.14 et 3.12) :** avec la zone A vide, pas d'`UnboundLocalError`, mais des totaux faux : B vaut 43 355 au lieu de 44 022, car le prix de la zone précédente est réutilisé. Avec quatre zones servies, l'erreur a bien lieu aux deux emplacements possibles.
- **Remplacement dans l'énoncé :** « Chaque colis va dans une seule de ces zones, et chaque zone a au moins un colis. »
- **Remplacement de l'explication :** « Faux. Le calcul a besoin de `price` avant cette ligne. Dès le premier colis de la première zone, le programme s'arrête sur une erreur. »

### 7. q66 : version 3 non expliquée et incomplète
- **Texte :** `prices = [*map(dict(fares).__getitem__, map(itemgetter(0), trips))]`
- **Problème :** `itemgetter` n'est vu dans aucun cours, et son import manque. Joué tel quel, le code donne `NameError: name 'itemgetter' is not defined`.
- L'obscurité voulue est légitime. Mais un apprenant seul peut croire qu'il devait connaître ces outils. La réponse n'en dépend pas, d'où le classement en mineur.
- **Remplacement :**
```
      Et la version 3. Tu n'as pas besoin de la comprendre en détail :

      ```python
      from operator import itemgetter

      prices = [*map(dict(fares).__getitem__, map(itemgetter(0), trips))]
      ```
```

## Avis sur les points signalés
- **q52 : à garder.** Le défaut est celui de l'encadré « Chaque étape est plus longue que la précédente », mais le geste diffère. L'encadré fait corriger le code ; ici on retrouve les durées par soustraction, et la plus grande valeur affichée n'est pas la bonne réponse.
- **q53 : à garder après corrections.** Elle demande une prévision croisée, absente de l'exemple 3 et de `mesurer-temps-2`. Aucune notation O.
- **q61 : à changer** (point 2).
- **q63 : à garder après correction** (point 3).
- **q66 : à garder avec l'ajout** (point 7). La version 2 ressemble à la solution d'`optimiser-boucles-2` (`dict(...)`, puis lecture par clé), mais la question porte sur l'arrêt : ce n'est pas une copie.

## Vérifié

**Clés et calculs.** J'ai raisonné chaque question à partir de l'énoncé, mais le fichier affiche les clés : ce n'était pas une réponse à l'aveugle. Tous les calculs ont été refaits (q52 à q57, q61, q62) et sont justes, sauf l'explication de q53 a.

**Rejoué avec Python 3.14.8 et 3.12.16**, dans `/private/tmp/claude-501/s/905996829603/scratchpad/qcm4-expert/`. Code extrait du YAML :

| Question | Résultat |
| --- | --- |
| q52 | durées bien cumulées (trois fonctions remplacées par des attentes) |
| q58 | 5 Mo, puis 8 Mo |
| q60 | sortie de départ cohérente (première ligne à 0,0 Mo) ; b montre 5,5 Mo ; a et d donnent `RuntimeError` ; c donne 0,0 Mo |
| q62 | cinq durées, même ordre de grandeur |
| q64 | 2 000 lectures au départ, b 4, c 500 ; a et d en erreur avec quatre zones servies |
| q65 | 3000, 3000, 0, puis 3000 au lieu de 3500 |
| q66 | versions 2 et 3 donnent les mêmes prix, en quelques millisecondes |

**Rejoué avec les programmes gardés par l'auteur :**
- **q55 :** 250 000 appels ; `cumtime` moins `tottime` de `plan_routes` correspond à `find_distance`.
- **q56 :** 90 000 appels.
- **q57 :** le profil annonce environ le double de `real` ou plus, et la correction ne gagne presque rien.
- **q59 :** seul le tri fait grandir le pic, de 0,31 à 1,20 Mo ; les trois autres restent à 0,15 Mo (3.14 seulement).
- **q63 :** `clear` environ 65 nsec, contre plus de 90 usec avec une copie. `reverse`, `sum` et `sorted` font un travail constant.

**Conformité :**
- `outils/qcm.py --valider` : 0 bloquant, 0 alerte.
- Aucune bonne réponse ne dépend de la vitesse du PC.
- Ni notation O, ni table de hachage.
- Pas de reprise des exercices 14 et 15. Seule q61 recoupe l'exercice 16.
- Contexte, tutoiement et termes du glossaire corrects.

## Non vérifié
- Les durées exactes des énoncés : relevés de l'auteur, non reproductibles à l'identique.
- q53 et q54 : programmes lus, pas relancés. Les 8,7 s et 19,5 s à 16 000 billets viennent du journal.
- q61 : mesures `timeit` non relancées, calcul seul refait.
- q57 : `time` lancé avec le Bash de macOS, pas celui d'Ubuntu.
- Mes textes de remplacement n'ont pas été passés dans `outils/qcm.py`. Relancer la validation après correction, en regardant l'équilibre des longueurs.
