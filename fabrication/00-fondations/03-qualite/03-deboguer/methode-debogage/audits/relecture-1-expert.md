# Relecture expert : leçon 3.5 `methode-debogage` (27 décembre 2026)

**Verdict : aucun bloquant, 6 importants, 10 mineurs.**
- Toutes les sorties montrées sont exactes. Je les ai rejouées dans l'ordre avec Python 3.14.8 et pytest 9.0.3.
- Une seule exception, le mini-exercice 2 : la sortie est exacte, mais les gestes pour l'obtenir manquent (voir I5).
- Les 20 citations de `sources.yaml` se trouvent mot pour mot dans les deux pages.
- **Licence du MIT : l'auteur a raison.** Le bas de la page dit « This work is licensed under CC BY-SA 4.0 » (`fabrication/pages/0360b191296a3d75.txt`, ligne 901).

Les numéros de ligne sont ceux de `fabrication/00-fondations/03-qualite/03-deboguer/methode-debogage/lecon.mdx`. « ± n » est mon estimation du changement en mots, à confirmer avec `contenu.py`.

## Bloquant

Aucun.

## Important

**I1. L.505, encadré « Rien ne change » : le diagnostic se trompe si on relance avec pytest.**
- Preuve : j'ai mis `print("je suis ici")` en haut du bon `day_book.py`, puis lancé `python -m pytest test_day_book.py`. Résultat : `2 passed`, et le texte n'apparaît nulle part. `python small.py` l'affiche.
- La leçon vient de faire lancer pytest quatre fois. Awa conclurait « mauvais fichier », à tort.
- Remplacer « enregistre et relance. » par « enregistre et relance avec `python`. Pytest cache les `print` d'un test vert. » (+9)

**I2. L.26 : contredit la leçon 3.1 et perd la condition du MIT.**
- Texte : « Souvent, le traceback te mène droit à la faute (leçon 3.1) ».
- La leçon 3.1 enseigne l'inverse : « Le traceback montre où le programme casse. Le bug est là où la mauvaise valeur naît », et la fonction coupable peut manquer dans la pile.
- Le MIT écrit : « With good fail-fast design, you'll **hopefully** get an exception very close to the source ».
- Remplacer par : « Parfois, le traceback suffit pour trouver la faute (leçon 3.1). » (−1)

**I3. L.150 et L.369 : « aucune expérience ne pourrait la contredire » et « Rien ne pourrait lui donner tort » sont faux.**
- « Quelque chose ne va pas dans la boucle » se teste : on affiche la valeur avant et après la boucle. C'est la méthode de la leçon 3.1.
- Le MIT donne comme bonnes hypothèses « the bug is in countOccurrences », et dit « It's good to make this hypothesis general at first ».
- L'hypothèse 1 de Mireille (« le calcul… ») est elle-même de ce type. Ce qui manque est la prédiction, pas la précision.
- L.150 : « … ne suffit pas : cette phrase n'annonce aucun résultat à vérifier. » (0)
- L.369 : « **Une prédiction.** Il n'annonce aucun résultat à vérifier. Il peut dire : … » (+1)

**I4. L.237-243 et L.156 : l'hypothèse 1 est à peine défendable avec ce code.**
- La sortie de `small.py` montre déjà `transferts : 2`. Ce nombre est `len(transfers)`, et la boucle du calcul ne touche jamais la liste.
- Une lectrice attentive rejette donc l'hypothèse sans expérience. L'exemple paraît fabriqué, alors que L.150 exige une hypothèse « en accord avec tous les faits ».
- Correction sans un mot de prose : faire compter la boucle dans `build_report`.
```python
    count = 0
    total = 0
    for client, amount in transfers:
        count = count + 1
        total = total + compute_fee(amount)
    return f"{title} | transferts : {count} | frais : {total} FCFA"
```
- J'ai essayé cette variante : les sorties de `small.py` et de `complaint.py` ne changent pas à cause d'elle. `find_big` est placé avant `build_report`, donc le numéro de ligne de `grep` (16) ne bouge pas.

**I5. L.558-576, mini-exercice 2 : la sortie montrée ne s'obtient pas avec les gestes donnés.**
- Avec le `print` dans la boucle, `python clients.py` affiche cinq lignes `name=…`, puis `4`. La leçon en montre deux.
- Elle ne dit pas comment lancer le petit cas. Si Awa a réduit `day`, elle doit remettre la liste complète pour lire `3` à la fin.
- L.556, ajouter à la fin : « Mets-le à la place de la liste `day`. »
- L.558, après « montrera une différence » : « Extrait : ».
- L.576 : « Le test passe. Remets la liste complète : `python clients.py` affiche 3. » (+13 au total)

**I6. L.230-236, carnet : la colonne « Expérience » manque.**
- Le MIT demande de noter quatre choses : Hypothesis, **Experiment**, Predictions, Observations.
- L.236 promet « tu ne refais pas deux fois la même expérience », or le carnet ne dit pas laquelle a été faite. C'est une règle posée, puis non suivie (défaut 34).
- Ajouter la colonne :
  - 1 : « `print` après la lecture »
  - 2 : « `print` au début de la lecture »
  - 3 : « `probe.py` »
- (+11)

### Coupes pour compenser (environ −40 mots)

- L.330 : supprimer « Ce n'est pas un échec. » Le point 3 d'« À retenir » le dit déjà. (−5)
- L.468 : supprimer « Il restait à lire la documentation, mais sur un seul point. » (−11)
- L.495 : supprimer « Un `try/except` qui avale l'erreur fait la même chose. » (−9)
- L.246 : « Tu as peut-être déjà une idée, grâce au module 0.1. C'est une hypothèse : l'enquête va la tester. » (−5)
- L.228 : supprimer « , sur papier ou dans un fichier ». (−6)
- L.469 : supprimer la puce « Un test vert ne prouve qu'un cas ». La leçon 2.8 dit déjà que des tests verts ne garantissent pas un code sans bug. (−11)

## Mineur

**M1. L.105-106 et L.126-127 : la réduction n'en est pas une.**
- « Brice;7000 » n'est pas dans la plainte : le soir contient Didier et Estelle. Le nom et le montant changent en même temps que la taille. De plus, « Blaise;7000 » le matin et « Brice;7000 » le soir se confondent.
- Remplacer dans `complaint.py` :
  - `morning = ["Aïcha;20000", "Didier;7000", "Clarisse;50000"]`
  - `evening = ["Brice;7000", "Estelle;100000"]`
- Le petit cas devient alors un vrai morceau de la plainte. Sorties relevées avec cette variante :
  - avant correction, L.115 : `Soir | transferts : 5 | frais : 2024 FCFA`
  - après correction, L.271 : `Soir | transferts : 2 | frais : 1177 FCFA`
- Les lignes « Matin » ne changent pas.

**M2. L.427 : la recherche a une limite non dite.**
- `grep "=\["` ne trouve ni `={}`, ni `= []`, ni `=set()`. Le module 0.1 enseigne le même piège pour `{}` et `set()`. La recherche ne porte aussi que sur un seul fichier.
- Ajouter après la sortie : « Un dictionnaire `={}` lui échapperait. » (+5)

**M3. L.203-220 : `is` prouve que les deux appels partagent une liste, pas que c'est celle de `transfers=[]`.**
- C'est la lecture du code, avec le module 0.1, qui donne la seconde partie.
- L.220 : « Même liste, et la seule que le code crée est `transfers=[]` : voilà la cause. Python crée la liste par défaut une seule fois, au `def` (module 0.1). » (+9)

**M4. L.427 du mini-exercice, ligne réelle 578 : « Retirer l'espace des données serait une façade » heurte la leçon 3.1.**
- La leçon 3.1 dit que si la valeur est fausse dans le fichier, on corrige la donnée.
- Remplacer par : « Corriger seulement cette donnée ne suffit pas : une autre faute de frappe ramènerait l'espace. » (0)

**M5. L.302 : le renvoi perd la nuance « probably ».** « Le code récent mérite souvent… » reste acceptable. Plus fidèle : « Le code ancien et bien testé est probablement plus sûr que le code récent. » (−1)

**M6. L.150 et L.171 : deux idées du MIT restent sans renvoi ou sans fait.**
- « En accord avec tous les faits » vient de « consistent with all the data », absent de `sources.yaml`. Ajouter ce fait et le renvoi.

**M7. L.480 : « **Symptôme :** (lis ce cas sans le taper) Moussa garde… » se lit mal.** Écrire : « **Symptôme :** Moussa garde `transfers=[]`. (Lis ce cas sans le taper.) » (0)

**M8. L.511 : consigne ouverte (défaut 18).** On peut répondre pour Sandrine qu'il manque un test ou une hypothèse. Écrire : « Quelle règle de la leçon chacun oublie-t-il en premier ? » (+3)

**M9. Schéma : le texte « cause non trouvée » est peu lisible sur fond sombre.**
- J'ai regardé l'image sur fond blanc et sur `#111827`. `#475569` donne un contraste d'environ 2,4 pour 1 sur le fond sombre.
- Le passer en `#64748b`, comme la flèche : environ 3,7 sur sombre et 4,8 sur blanc.
- Pour le reste, le schéma est juste, lisible à 360 px, et ses huit étapes portent les mêmes numéros que le texte.

**M10. Glossaire (défaut 17) : « hypothèse » et « reproduire un bug » manquent encore dans `docs/glossaire.md`.** Le journal les propose. Ajouter aussi *rubber duck debugging*, donné comme terme du métier en L.473.

## Contrôlé et correct

- **Logique de l'enquête** : une seule chose change à chaque expérience. L'hypothèse 2 sépare bien « le matin arrive par `lines` » de « il était déjà dans `transfers` ». Chaque `print` est retiré avant l'expérience suivante.
- **Correction de façade** : avec `clear()`, le test du bilan passe et `morning` vaut bien `[('Brice', 7000)]`.
- **Récit de Moussa** : le bilan du soir lancé seul donne deux transferts avant toute modification.
- **Sources** : règle des 10 minutes, correction qui masque, liste de bugs, retour à l'entrée de départ, bugs semblables, fatigue, limite de Lippert et canard sont fidèles aux pages.
- **Module 0.1** (chapitre 10, `defaut-modifiable`) : le 0.1 utilise déjà `is` et `None` de la même façon. La leçon y renvoie en une phrase, sans réexpliquer. Pas de répétition gênante.
- **Leçon 2.8** : elle a bien une partie « Corriger un bug en commençant par le test ». Le renvoi est juste.
- **Leçon 3.1** : « couper le trajet en deux » y est bien enseigné.
- **Langue et format** : mon comptage ne trouve aucune phrase de plus de 20 mots. Pas de piège MDX vu dans le texte.
- **`contenu.py`** : il signale 17 bloquants sur `lecon.mdx` seul, tous dus au front matter et aux sections du chapitre absents. C'est normal avant l'assemblage. Il ne signale rien sur la longueur ni sur les phrases.

## Non vérifié

- Les renvois vers 3.2 (`debogueur`) et 3.3 (`pdb`) : ces leçons n'existent pas encore dans le dossier.
- Le contenu de la leçon 3.4 : je n'ai lu que ses titres, pas si elle permet vraiment d'attendre un bug rare.
- Le renvoi à `git bisect` : je n'ai pas ouvert le module 0.2.
- Ubuntu ou WSL, et Python 3.11 ou 3.12 : tout a tourné sur macOS avec 3.14.8, `grep` compris.
- Le rendu dans la plateforme et le compte exact de 1 898 mots.
- `sources.py` : non relancé jusqu'au bout. J'ai contrôlé les citations avec mon propre script.
- Les deux pages en ligne : j'ai lu les copies de `fabrication/pages/`. Je n'ai pas ouvert la « Reprint policy » de Lippert ; la licence « inconnue » reste donc prudente.

Aucun fichier du dépôt modifié. Essais dans `/private/tmp/claude-501/s/905996829603/scratchpad/ch3/exp-methode/`, script de rejeu dans `/private/tmp/claude-501/s/905996829603/scratchpad/ch3/exp-run.py`.
