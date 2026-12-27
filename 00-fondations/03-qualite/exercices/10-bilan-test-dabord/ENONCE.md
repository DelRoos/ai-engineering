---
id: "0.3-ex10"
titre: "Bilan : le test d'abord"
module: "0.3"
objectifs: [O1]
difficulte: 1
type: exercice
statut: relu
version: 1
mise_a_jour: 2026-12-27
---

# Bilan : le test d'abord

**Objectif évalué** : O1 — écrire des tests pytest qui couvrent les cas normaux, les cas limites et les erreurs.

## Contexte

À Cotonou, au Bénin, Sènami lance un petit service de moto-taxi. Avant chaque course, le client veut connaître le prix. Aujourd'hui, chaque conducteur le calcule de tête, et deux clients paient parfois deux prix différents pour le même trajet.

Sènami a écrit sa règle en français. Le programme n'existe pas encore. Tu vas l'écrire, en commençant par les tests.

## La règle

Cette règle et ces prix sont inventés pour l'exercice.

- Une course va de 1 à 15 000 mètres, ces deux distances incluses. Les autres distances sont refusées.
- La **prise en charge** est un prix fixe, payé une fois au départ : 150 FCFA.
- On ajoute 100 FCFA par **kilomètre entamé**. Un kilomètre commencé compte donc en entier, même pour un seul mètre. Un kilomètre fait 1 000 mètres.
- La nuit, on ajoute un supplément de 200 FCFA, une seule fois par course. La nuit commence à 22 h et finit à 5 h. Une course qui part à 22 h paie le supplément. Une course qui part à 5 h ne le paie pas.
- Seule l'heure de départ compte, pas l'heure d'arrivée.

Dans `ride.py` (*ride* veut dire « course »), tu écris une seule fonction :

```python
def compute_fare(distance_m, start_hour):
```

- `distance_m` : la distance en mètres, un nombre entier.
- `start_hour` : l'heure de départ sans les minutes, un nombre entier de 0 à 23. Pour un départ à 22 h 40, c'est 22. Tu n'as pas à vérifier ce nombre.
- La fonction **renvoie** le prix en FCFA, un nombre entier. Elle n'affiche rien.
- Si la distance est interdite, elle lève une `ValueError`. Tu choisis le message.

**Exemple calculé à la main.** Une course de 3 400 mètres part à 9 h :

1. le quatrième kilomètre est entamé, donc on compte 4 kilomètres ;
2. les kilomètres : 4 × 100 = 400 FCFA ;
3. avec la prise en charge : 150 + 400 = 550 FCFA ;
4. il fait jour, donc aucun supplément.

Donc `compute_fare(3_400, 9)` renvoie `550`.

## Ce que tu dois faire

Tu travailles dans le dossier `starter/`. Il contient deux fichiers, et tu gardes leurs noms :

- `test_ride.py` : presque vide. Tu y écris tes tests, avec les noms que tu veux.
- `ride.py` : la fonction, sans calcul.

### 1. Faire ta liste de cas, sur papier

N'écris encore aucun code. Relis la règle et note chaque cas avec son résultat, calculé à la main. Cette fois, personne ne te donne la liste. Pour la construire :

- choisis des **cas normaux**, loin des bords, le jour et la nuit ;
- cherche les **bords**, c'est-à-dire les endroits où la réponse change. La règle en a cinq sortes. Pour chacune, prends les **deux voisins** : le dernier nombre d'un côté, et le premier de l'autre côté ;
- note ce qui doit être **refusé**.

### 2. Faire un premier tour

Ouvre ton terminal Ubuntu, active l'environnement, puis va dans `starter/` :

```bash
source ~/projets/ai-engineering/.venv/bin/activate
cd ~/projets/ai-engineering/00-fondations/03-qualite/exercices/10-bilan-test-dabord/starter
code .
```

1. **Rouge.** Dans `test_ride.py`, importe `compute_fare` depuis `ride`. N'importe rien d'autre de `ride.py`. Écris le test de ton cas le plus simple, enregistre, puis lance `python -m pytest`. Tu lis `NotImplementedError` : la fonction n'est pas encore écrite. Ce n'est pas le bon rouge.
2. Dans `ride.py`, efface la ligne `raise NotImplementedError(…)`. La fonction renvoie maintenant `None`. Relance. Voici le bon rouge, avec l'exemple de la règle (extrait relevé le 27 décembre 2026) :

   ```text
   E       assert None == 550
   ```

3. **Vert.** Écris juste assez de code pour que ce test réussisse, puis relance.
4. **Refactoriser.** Range si c'est utile, puis relance : tout doit rester vert. Barre le cas sur ta liste.

### 3. Continuer, un cas à la fois

Reprends les mêmes gestes pour chaque cas de ta liste. Lis toujours la ligne `E` avant de toucher à `ride.py`. Tu dois y voir un résultat faux, ou `DID NOT RAISE` pour un refus.

Un nouveau test est vert tout de suite ? Casse le code exprès pour le voir échouer, puis remets la bonne ligne.

Si plusieurs tests se ressemblent, tu peux les réunir avec `parametrize`. Fais-le quand tout est vert.

### 4. Chercher un oubli

Mesure la couverture, avec l'outil installé en leçon 2.1 :

```bash
python -m pytest --cov=ride --cov-branch --cov-report=term-missing
```

Si la colonne `Missing` montre quelque chose, demande-toi quel comportement n'est pas testé. Si tu lis 100 %, relis quand même ta liste : une ligne lancée n'est pas toujours une ligne vérifiée. Cette étape n'est pas notée.

## Vérifier ton travail

Reviens à la racine du dépôt, puis lance le contrôle :

```bash
cd ~/projets/ai-engineering
python outils/check.py 00-fondations/03-qualite/exercices/10-bilan-test-dabord
```

Il juge deux choses, séparément. Le début du message dit laquelle est en cause :

| Début du message | Ce qui est jugé | Ce que tu corriges |
| --- | --- | --- |
| `TES TESTS` | Le contrôle remplace ton `ride.py` par le sien. Tes tests doivent tous être verts avec un code juste. Pour chaque code faux, au moins un doit devenir rouge. | `test_ride.py` |
| `TON CODE` | Ton `ride.py` doit donner les bons prix et les bons refus pour des courses que tu n'as pas choisies. | un test s'il en manque un, puis `ride.py` |

Le contrôle voit seulement tes fichiers terminés. Il **ne peut pas savoir** si tu as écrit chaque test avant le code. Personne ne te surveille : fais-le pour toi, c'est ce geste que l'exercice t'apprend.

## Pour toi, avant de finir

Un cas t'est-il venu en route, alors qu'il n'était pas sur ta première liste ? Lequel, et quel mot de la règle aurait dû t'y faire penser ? Réponds en une phrase, sur papier. Cette question n'est pas notée.

## Si tu bloques

Ouvre `indices.md` et lis **un seul indice à la fois**. N'ouvre les dossiers `solution/` et `tests/` qu'après avoir réussi, pour comparer ta façon de faire.
