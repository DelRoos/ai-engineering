# owasp-llm réécrite par Claude Code, puis relecture 2 — 28 novembre 2026

Les dix entrées officielles LLM01 à LLM10:2026 sont lues (sources owasp-llm01-2026 … owasp-llm10-2026, faits f80 à f103). Réécriture : pourquoi un LLM est à part, comment la liste est faite (75/25, effet de défense), les dix risques par partie de l'agent avec schéma et tableau récapitulatif, 2 exemples (incidents rangés par code ; *lethal trifecta* sur 4 versions de l'agent), 3 erreurs, 2 mini-exercices. ANSSI, CNIL, Top 10 web et README retirés (plus cités). Version précédente : `versions/v2/` (première réécriture Claude) ; `versions/v1/` (Gemini).

## Awa : aucun blocage, mini-exercices réussis
Corrigé : schéma aligné (« un risque peut viser plusieurs parties », codes avec l'année) ; noms anglais traduits, *agency* faux ami ; « employé au guichet » ; scénario de fuite par SMS ; conclusion de l'exemple 1 ; SQL retiré ; JavaScript glosé ; question bonus séparée ; « artefact » retiré ; trio fatal ; AISVS développé.

## Expert : 1 bloquant, 6 majeurs
Corrigé : bloquant (v2 « sans SMS » garde un canal : la page affichée ; exemple refait avec 4 versions, image markdown d'exfiltration f98) ; trifecta alignée sur LLM01:2026 (f96) ; « combattent » au lieu de « bloquent » + aucune prévention fiable (f97) ; solution du mini-exercice 2 nuancée ; LLM09 = frontière de confiance ; frontière LLM01/LLM05 (f99) et empoisonnement involontaire (f100) ; tableau LLM01 à LLM10 ; mineurs : « autoriser avant la recherche » (LLM02, f101), clé = LLM02 (f102), LLM10 exécution de code, schéma (utilisateur ou attaquant ; LLM02 et LLM10 sur l'outil), date de publication 4 août 2026 (f103), citation f83 allongée.
Non fait : glossaire (pour le mainteneur) ; champs `repond_a` et `date_publication` des nouvelles sources ; type « norme » gardé pour les entrées officielles.

## Contrôles
contenu.py --lecon --executer : 0 bloquant, 0 alerte (≈ 1 960 mots). sources.py : 0 bloquant, 0 alerte.
