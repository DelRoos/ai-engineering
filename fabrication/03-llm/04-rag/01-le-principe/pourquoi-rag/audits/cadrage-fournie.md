# Reprise de la leçon pourquoi-rag au plan — 27 novembre 2026

**Nouvelle règle du mainteneur** : les leçons de 800 mots sont « trop vides ». Une leçon fait maintenant **1 200 à 2 000 mots** et suit le déroulé du guide pédagogique § 1.4 : problème, mécanisme expliqué pas à pas, schéma, 2 ou 3 exemples qui montent en difficulté, erreurs fréquentes, 2 mini-exercices, « À retenir ». Tu repars du plan ; la recherche et `sources.yaml` sont gardés (tu peux ajouter un fait tiré d'une page déjà lue, avec sa citation exacte).

La version précédente (relue, mais trop mince) est rangée dans `versions/` (dernier dossier `vN/lecon.mdx`). **Garde ses acquis**, corrigés à la relecture 1 :

- le chiffre 58 % à 82 % attribué au billet Stanford HAI (mai 2024), questions de droit américain, sans l'attribuer à une étude non lue ; le préprint Magesh et al. (17 % à 33 %) et l'écart avec « plus de 34 % » ;
- la définition de l'hallucination de l'étude ; Lewis 2020 : mettre à jour les **connaissances** et prouver la provenance restaient des problèmes ouverts ;
- « Générer » réduit les erreurs et **permet** de citer des sources vérifiables ; le RAG n'est pas infaillible ;
- c'est l'application qui cherche, pas le modèle ; la recherche réelle se fait par similarité d'embeddings (module 3.3) ;
- coût : plus de tokens = plus cher avec une API payante ; en local, plus lent et fenêtre de contexte (module 3.1) ;
- le code tire ses mots de la question et gère « aucune fiche » (`next(..., None)`).

## Ce qui manquait pour être fournie

- **Le mécanisme** : ce qui se passe à chaque étape (une question → des passages retrouvés → un prompt augmenté → une réponse), et **pourquoi** cela réduit les hallucinations (le modèle recopie et reformule ce qu'il a sous les yeux au lieu de puiser dans sa mémoire). Pourquoi c'est moins coûteux que réentraîner. Ce que le RAG ne corrige pas, et pourquoi.
- **Un schéma** des trois étapes (question, index, passages, prompt, LLM, réponse avec citation).
- **Exemples** : 1) le prompt augmenté sur les fiches de l'association ; 2) un cas réaliste ou piège : la recherche ramène un mauvais extrait (mot commun à deux fiches), ou aucun ; montre ce que le prompt devient. Option : comparer la même question sans et avec l'extrait (prompts seulement, sans appeler de modèle).
- **Erreurs fréquentes** : croire que le modèle cherche lui-même ; croire qu'un RAG ne se trompe plus ; mettre trop de passages (fenêtre de contexte).
- **Deux mini-exercices** : le classement des quatre cas (déjà écrit) ; un second qui applique l'idée (par exemple, prévoir ce que le prompt contiendra pour une question donnée, ou repérer pourquoi une réponse cite une mauvaise fiche).
- Le renvoi « voir `chaine-rag` » devient un texte lisible (« la leçon sur la chaîne du RAG, plus loin dans ce module »).
