# Relecture expert : QCM 0.3 chapitre 3 (q37 à q51), 27 décembre 2026

**Verdict : 0 bloquant, 2 importants, 5 mineurs.**
- J'ai répondu aux 15 questions avant d'ouvrir les réponses et je tombe sur les mêmes bonnes réponses.
- Les réponses sont identiques en Python 3.14 et en 3.12.
- `outils/qcm.py --valider` donne 0 bloquant et 0 alerte.
- Les 17 phrases du cours citées au journal existent encore mot pour mot.

Fichier concerné : `00-fondations/03-qualite/qcm/03-deboguer.yaml`

## Bloquant

Aucun.

## Important

### q45 : la sortie montrée ne correspond pas au code montré
- **Texte (ligne 350)** : `> /home/issouf/mangues/cart.py(13)net_load()`
- **Preuve** : dans le code de l'énoncé, `return check_load(weight - 40)` est à la ligne 10. Rejoué tel quel, pdb affiche `cart.py(10)net_load()` en 3.14 et en 3.12. Le 13 vient sans doute d'une version avec une docstring de module et deux lignes vides en tête. Le journal affirme pourtant que le programme a été extrait du YAML final. La réponse (`25`) reste juste.
- **Remplacement** :
```
      > /home/issouf/mangues/cart.py(10)net_load()
```

Sur ta question : q45 n'est pas une copie de l'exemple 3 de la leçon 3.3. Là-bas, on cherche des variables absentes de la fonction. Ici, le même nom existe dans deux fonctions.

### q42 : trop proche de `debogueur-1` et de l'exemple 3 de la leçon 3.2
- **Texte** : « Elle lance avec `F5`, puis tape `F5` une fois. Que vaut `total` à cette pause ? »
- **Preuve** :
  - `debogueur-1` dit : « Tu tapes `F5` pour lancer, puis `F5` une fois. Que valent `amount`, `fee` et `total` à cette deuxième pause ? » C'est le même geste, la même variable et la même conclusion (la ligne attend encore).
  - L'exemple 3 a déjà la condition sur la ligne de calcul du prix, la remise au-dessus d'un seuil et la lecture de `total` à la pause.
  - Seul le tour sauté mais exécuté est nouveau. La consigne dit : « même suite de gestes et même conclusion, c'est une copie ».
- **Remplacement** : la question est inversée. On donne la condition sur `total` et on cherche le tour. Rejoué en 3.14 et 3.12, avec pdb : première pause à `crates` 8, `total` 2100. La bonne réponse reste `c`.

```yaml
  - id: "0.3-q42"
    objectif: O3
    notion: debogueur
    type: unique
    difficulte: 3
    question: |
      À Meknès, Salma livre des cageots d'oranges. Tarif inventé : 50 dirhams le cageot.

      ```python
      """Prix d'une journée de livraisons (tarif inventé)."""


      def day_total(deliveries):
          """Renvoie le total de la journée, en dirhams."""
          total = 0
          for crates in deliveries:
              price = crates * 50
              total = total + price
          return total


      print(day_total([12, 30, 8, 40, 20]))
      ```

      Son seul point d'arrêt est sur la ligne 8, `price = crates * 50`, avec la condition `total > 2000`. Elle lance avec `F5`. Que vaut `crates` à la première pause ?
    choix:
      - id: a
        texte: "12 : le programme s'arrête au premier passage"
        explication: "Faux. Au premier passage, `total` vaut 0. La condition est fausse, donc le programme continue."
      - id: b
        texte: "30 : cette livraison fait passer `total` à 2 100"
        explication: "Faux. Quand la ligne 8 est atteinte avec 30, `total` vaut encore 600. Il change seulement à la ligne 9."
      - id: c
        texte: "8 : `total` vaut 2 100 au début de ce tour"
        explication: "Juste. Les deux premiers tours sont finis : 600 + 1 500 = 2 100. La condition est vraie pour la première fois."
      - id: d
        texte: "40 : le prix de cette livraison est de 2 000"
        explication: "Faux. La condition regarde `total`, pas `price`. Elle est déjà vraie un tour plus tôt."
    bonnes_reponses: [c]
```

## Mineur

### q47 : même cas que l'encadré Attention de la leçon 3.4
- **Preuve** : le cours dit « Si tu convertis un code PIN avec `int`, un code mal saisi s'écrirait en clair […] écris `logger.error` avec un message à toi, sans la valeur ni `logger.exception` ». L'énoncé reprend `int(text)` sur un code secret, avec la même conclusion. Il suffit de se souvenir de l'encadré. Seul le piège `debug` ajoute un raisonnement. La question reste juste.
- **Remplacement** : même piège, autre erreur et autre donnée, donc il faut transférer. La règle « jamais de numéro de téléphone complet » est dans la leçon 3.4. `KeyError` et sa clé affichée sont au module 0.1, chapitre 7. Rejoué dans les deux versions : `a` et `b` écrivent le numéro, `c` jamais, `d` seulement en `DEBUG`.

```yaml
    question: |
      À Port-Gentil, Prisca gère la caisse d'une tontine. Le dictionnaire `names` donne le nom d'un membre à partir de son numéro de téléphone :

      ```python
      def find_member(names, payment, phone):
          """Renvoie le nom du membre qui a ce numéro."""
          try:
              return names[phone]
          except KeyError:
              # la ligne à choisir
              return None
      ```

      Pour le paiement P-12, le numéro `000000052`, inventé, n'est pas dans `names`. Prisca veut une trace de cet échec dans son log, réglé sur `INFO`. Le numéro complet ne doit jamais y être écrit, même si elle passe un jour à `DEBUG`. Quelle ligne choisit-elle ?
    choix:
      - id: a
        texte: "`logger.exception(\"%s : numéro inconnu\", payment)`"
        explication: "Faux. `logger.exception` ajoute le traceback. Sa dernière ligne montre la clé absente : `KeyError: '000000052'`."
      - id: b
        texte: "`logger.error(\"%s : numéro inconnu, %s\", payment, phone)`"
        explication: "Faux. Le second `%s` est remplacé par `phone`. Le numéro complet serait donc écrit en clair."
      - id: c
        texte: "`logger.error(\"%s : numéro inconnu\", payment)`"
        explication: "Juste. L'échec est noté avec l'identifiant du paiement, sans le numéro ni le traceback. `ERROR` passe le seuil `INFO`."
      - id: d
        texte: "`logger.debug(\"%s : numéro inconnu, %s\", payment, phone)`"
        explication: "Faux. Avec le seuil `INFO`, rien n'est noté. Avec `DEBUG`, le numéro complet serait écrit en clair."
    bonnes_reponses: [c]
```

### q40, choix d : `F5` ne relance pas pendant une pause
- **Texte** : « VARIABLES est en retard : il faut relancer avec `F5` » ; explication : « Relancer mènerait à la même valeur, au même endroit. »
- **Preuve** : la leçon 3.2 dit que, pendant une pause, `F5` « avance jusqu'au prochain point d'arrêt, ou jusqu'à la fin ». Ici, c'est le dernier tour : `F5` finit le programme. Rejoué avec pdb, `c` affiche `hausse : 30`, puis la fin. L'explication ne décrit donc pas ce que fait `F5`.
- **Remplacement** :
```yaml
        texte: "VARIABLES est en retard : il faut arrêter et relancer"
        explication: "Faux. VARIABLES montre l'état exact du programme en pause. Relancer mènerait à la même valeur, au même endroit."
```

### q50 : condition un peu lâche
- **Texte** : « Il veut un seul essai de plus, pour rejeter au moins une des deux. »
- **Preuve** : les distracteurs peuvent aussi rejeter. Pour `[40, 20]`, si le programme affiche autre chose que 20, H1 et H2 tombent toutes les deux. Seule `[10, 20]` (5 contre 10) le **garantit**.
- **Remplacement** :
```
      Il veut un seul essai de plus. Quel que soit le résultat, cet essai doit rejeter au moins une des deux. Quelle liste choisit-il ?
```

### q45, choix d : explication inexacte après un plantage
- **Texte** : « Elle attend encore la réponse de `check_load`, donc il existe toujours. »
- **Preuve** : on est en post-mortem, l'exception a déjà arrêté les deux fonctions. pdb garde les valeurs du moment (leçon 3.3). De plus, « elle » puis « il » se suivent mal.
- **Remplacement** :
```yaml
        explication: "Faux. `net_load` a aussi un paramètre `weight`. Elle n'était pas finie au moment du plantage, et pdb garde ses valeurs."
```

### q51 : juste, mais se résout surtout en lisant le code
- **Avis** : la question touche bien « corriger la cause ou le symptôme ». Les choix `b` et `d` réparent le cas montré et cassent les autres jours. Mais on peut trouver `a` sans penser à la méthode, et `b` (`best = -15`) s'élimine d'un coup d'œil. Elle peut rester.
- **Si tu la gardes**, ferme le cas de la liste vide, où `temperatures[0]` lève une `IndexError` alors que le code de départ renvoie 0 :
```
      Pour `[-18, -21, -15]`, il attend -15 et obtient 0. Chaque jour a au moins une mesure. Quelle modification corrige la cause, et reste juste les autres jours ?
```
- **Si tu veux évaluer la méthode** (ma préférence), garde l'en-tête et le code de `highest`. Remplace ce qui suit le code, les choix et `bonnes_reponses`. Résultats rejoués dans les deux versions : -22, -16, 4, -19.
```yaml
      Pour `[-18, -21, -15]`, il attend -15 et obtient 0. Un collègue ajoute deux lignes avant le `return` :

      ```python
          if best == 0:
              best = temperatures[-1]
      ```

      La fonction renvoie maintenant -15. Cheikh pense que le bug est seulement caché. Quel essai le prouve ?
    choix:
      - id: a
        texte: "`[-20, -17, -22]`"
        explication: "Juste. Il attend -17 et obtient -22, la dernière mesure. La cause est restée : `best` part toujours de 0."
      - id: b
        texte: "`[-30, -22, -16]`"
        explication: "Faux. La dernière mesure est encore la plus haute. La fonction renvoie -16, le bon résultat, et le bug reste caché."
      - id: c
        texte: "`[4, -3, -6]`"
        explication: "Faux. Une mesure dépasse 0, donc `best` devient 4. Le résultat est juste, et il l'était déjà avant l'ajout."
      - id: d
        texte: "`[-19]`"
        explication: "Faux. La seule mesure est aussi la dernière. La fonction renvoie -19 : cet essai ne montre rien."
    bonnes_reponses: [a]
```

## Tes autres points
- **q37 / `trace-erreur-1`** : à garder. L'idée est la même (la fonction coupable a déjà fini), mais c'est le cœur de la leçon. La faute est différente (condition inversée, pas `return` oublié). Il faut aussi comparer l'entrée et la sortie de deux fonctions déjà finies, alors que le mini-exercice n'en a qu'une.

## Sans défaut
q37, q38, q39, q41, q43, q44, q46, q48, q49.

Sur toute la banque :
- je n'ai vu aucune réponse trahie par sa longueur ou son ton ;
- les tarifs et règles inventés sont annoncés ;
- je n'ai trouvé aucune reprise des exercices 11 à 13. Pour les QCM 01 et 02, j'ai comparé seulement le début des énoncés, pas les choix.

Si tu appliques q42, q45, q47 ou q51, mets aussi à jour leurs lignes dans le tableau des preuves du journal.

## Non vérifié
- La fenêtre de VS Code : q40, q41 et q42 ont été rejouées avec pdb seulement, ni avec debugpy ni dans VS Code.
- Ubuntu 24.04 : tout a tourné sur un Mac. Le chemin `/usr/lib/python3.14/random.py` de q38 est adapté. La ligne 353 est confirmée en 3.14 (347 en 3.12).
- q38, q39, q41, q43, q44 et `read_meter` (q48) : l'énoncé ne donne pas tout le code. J'ai écrit des fonctions compatibles. Elles redonnent les sorties utiles, mais ce ne sont pas les fichiers de l'auteur.
- Les remplacements proposés : leur code et leurs résultats ont été rejoués, mais le YAML modifié n'est pas passé dans `qcm.py`.

Je n'ai modifié aucun fichier du dépôt. Script et sorties : `/private/tmp/claude-501/s/905996829603/scratchpad/expert-qcm3/run.py`, `/private/tmp/claude-501/s/905996829603/scratchpad/expert-qcm3/o314`, `/private/tmp/claude-501/s/905996829603/scratchpad/expert-qcm3/o312`.
