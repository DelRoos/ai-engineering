# Relecture 1 de la leçon apprendre — 26 novembre 2026

Rapport fusionné : Awa et relecteur expert. Les 28 citations se retrouvent mot pour mot dans `pages/`, le code tourne et donne la sortie montrée, la longueur est bonne (environ 590 mots). **Verdict : non relue** (1 bloquant, 8 majeurs). Une seule correction est prévue : traite tout. Tu ne peux pas lire de nouvelle page.

**Déjà corrigé par le pilote** : tes renvois étaient des liens de redirection `vertexaisearch…` (illisibles, ils expirent). Le pilote les a remplacés par les URL réelles dans `sources.yaml`, `pages.yaml` et la leçon. Garde ces URL ; ne recopie plus jamais un lien de redirection d'une recherche.

## Bloquant

1. **Comment vérifier (l.3, 9).** Grâce n'a qu'un seul lot de 5 000 prêts : la leçon ne dit pas d'où vient « un autre » jeu. Dis concrètement qu'elle met de côté une partie des prêts (par exemple 1 000), que le programme ne voit pas pendant l'entraînement, et qu'elle mesure le score sur ceux-là. Le mot *train/test* peut attendre une autre leçon.

## Majeur

2. **La réponse au titre en une phrase (l.5-9).** Écris l'idée clé du plan : apprendre, c'est ajuster les paramètres d'une relation pour bien prédire sur des cas jamais vus, et non mémoriser (f25/f26, f11). Sans elle, la définition NIST s'applique aussi au dictionnaire du mini-exercice.
3. **Fidélité aux sources (l.5).** NIST (f1) : présente-la comme la définition et garde « apprennent » ; *accuracy* se dit **exactitude** (ou « faire moins d'erreurs »), pas « précision », qui est une autre métrique. CNIL (f2) : « branche de l'IA qui donne aux machines la capacité d'apprendre à partir de données » ; ta phrase actuelle range toute statistique dans l'IA.
4. **Faits sans renvoi (l.9)** : les phrases sur la mémorisation trop étroite (f23, f24) portent `[^google-mlcc-overfitting-fr]`. Fusionne les deux phrases qui se répètent. Dis que ce phénomène a un nom, *overfitting*, vu plus loin.
5. **« Données réelles » (l.9, 70)** : l'historique aussi est réel. Écris « de nouveaux clients, arrivés après l'entraînement ».
6. **La règle et le score (l.21, 35)** : dis en français la règle (« si le taux est supérieur ou égal au seuil, le programme prédit un retard ; le seuil est le paramètre que l'entraînement choisit ») et définis le score (nombre de bonnes prédictions ; *accuracy* = exactitude). La ligne `sum((ratio >= threshold) == late …)` empile trois idées que l'étape 0 n'a pas enseignées (`True` vaut 1) : remplace-la par une boucle avec un compteur, ou explique-la.
7. **« Ajuster » (l.7, 9)** : non défini. Écris « entraîné », ou définis une fois « ajuster (entraîner) ».
8. **L'exemple et la mémorisation (l.19-54)** : l'erreur à 0,42 n'est pas une mémorisation. Dis pourquoi le modèle se trompe : une seule variable, un seuil choisi parmi 3 candidats. Dis aussi qu'un score sur 3 dossiers ne mesure presque rien. Option : montrer en regard le dictionnaire, qui ne sait rien dire d'un nouveau prêt.
9. **Solution 1 (l.68)** : le « Non » sec est contestable (Samuel parle de *rote learning*, f21). Écris : « Pas au sens utile : il a mémorisé l'historique et ne sait rien dire d'un cas qu'il n'a jamais vu. » Fonde la réponse sur la généralisation.
10. **Encadré Attention (l.13-17)** : abstrait, sans Grâce. Exemple concret : les 5 000 prêts ne contiennent que des clients déjà acceptés par le comité (ou d'une seule ville), donc ils ne représentent pas les futurs demandeurs. Fidélité : « à tort ou à raison » (f14), « peuvent fausser le système de façon systématique » (f16), « la confiance qu'on peut lui accorder » (f18).

## Mineur

11. l.5 : « intelligence artificielle » : une demi-phrase de rappel, la notion `ia-ml-dl` vient plus loin. « Pour prédire » : quoi (un retard de paiement).
12. l.3 : dis dès le début que les 5 000 prêts forment un **dataset** ; et que le taux d'endettement est une colonne calculée (mensualité / revenu), absente de la liste annoncée.
13. l.11 : la limite de l'analogie n'explique rien et le renvoi ne la prouve pas : dis ce qui diffère (le modèle ne comprend pas, il ajuste des nombres), sans renvoi si c'est ta déduction.
14. l.33-34 : pourquoi `best_score = -1`, pourquoi ces trois seuils ; une ligne pour lancer le fichier (`python apprendre_seuil.py`).
15. l.45 : « Score sur les nouveaux dossiers » (l'accent ne pose aucun problème d'encodage).
16. l.60 : « presque 100 % » ; ajoute qu'un nouveau client a presque toujours une combinaison montant × durée × activité inédite.
17. Notes : la définition NIST vient du glossaire CSRC (SP 800-55v1) : nomme-le. Une note presque à chaque phrase hache la lecture : regroupe selon la règle (fin de paragraphe, pas de répétition).
18. Sources jamais citées (d2l-generalization, google-mlcc-datasets-fr, samuel-1967-checkers) : cite Samuel dans la solution 1 ou retire-les.

## Pour le mainteneur (hors leçon)

- Glossaire : ajouter « machine learning » et « modèle » (catégorie à trancher : A dans la fiche, B dans le plan).
- Fiche 1.4 : la notion `apprendre` est reliée à O1 (régression / classification / clustering), qu'elle ne travaille pas.
