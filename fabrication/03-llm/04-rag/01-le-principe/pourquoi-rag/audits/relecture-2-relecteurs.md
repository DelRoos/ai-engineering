# Relecture 2 de pourquoi-rag (version fournie, v2) — 28 novembre 2026

Relecteurs : relecteur-eleve (Awa) et relecteur-expert, sans le contexte de la rédaction. Corrections appliquées par Claude Code (nouvelle règle : Claude rédige). Version d'avant : `versions/v2/`.

## Awa — aucun blocage d'abandon, 2 mini-exercices réussis, « assez fournie »
Appliqué : explication de `next`/`any`/`None` (StopIteration) ; chiffres juridiques réduits à un paragraphe ; cas 2 du mini-exercice 1 précisé (fiche hors sujet) ; « juridiction » remplacé par un exemple local ; « dans tes documents » ; 2020 expliqué ; Stanford HAI présenté ; mémoire en contexte définie ; schéma : « consignes + extraits + question → un seul prompt » ; cas 1 « nouvelle permanence créée le mois dernier ».
Non appliqué : encadré `<Vocabulaire>` (il est au cadre du chapitre) ; réponse de LLM avec et sans RAG (pas de sortie inventée : la leçon `premier-rag` appelle un vrai modèle).

## Expert — 0 bloquant, 7 majeurs, 10 mineurs
Appliqué : 1 écart 17-33 % / 34 % (un seul chiffre gardé, sourcé) ; 2 recherche par mots-clés aussi du RAG (f60) ; 3 « jamais le LLM » → « dans un RAG simple » ; 4 Lewis présenté comme résultat de l'étude, *specific* ; 5 lenteur locale non sourcée retirée de l'Erreur 3 et de l'Attention ; 6 cas 1 : fiche dans la base ; 8 droit américain à la l.9 ; 9 « réduire », base de documents → renvoi gao ; 10 renvoi OpenAI sur la phrase du manuel ; 11 « consignes claires » ; 12 « En mai 2024 » ; 13 *prompt injection*, *weights* ; 14 filtrage par droits ; 15 `build_rag_prompt` renvoie `None`, le refus est affiché par l'appelant ; 17 schéma : flèche question → Augmenter, « (application) ».
Pour le mainteneur : 7 glossaire (hallucination, index, injection de prompt, fenêtre de contexte, poids). Non appliqué : 16 appel Ollama facultatif (relève de `premier-rag`).

## Contrôles après correction
contenu.py --lecon --executer : 0 bloquant, 0 alerte (≤ 2 000 mots). sources.py : 0 bloquant, 0 alerte. SVG valide, 542 de haut. Aperçu : page et schéma servis (200).
visuel.py : non lancé — `next build` échoue sur la fiche 0.0 (chapitre 1 : 9 notions, 8 au plus), à régler avec la fiche 0.0.
