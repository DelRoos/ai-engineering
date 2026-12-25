# Relecture 1 de la leçon pourquoi-rag — 26 novembre 2026

Rapport fusionné : Awa et relecteur expert. Les 22 citations sont exactes, le code tourne et donne la sortie montrée, la longueur est bonne (environ 590 mots). **Verdict : non relue** (0 bloquant, 8 majeurs). Une seule correction est prévue : traite tout. Tu ne peux pas lire de nouvelle page.

## Majeur

1. **Chiffre de seconde main (l.7).** « 58 % à 82 % » vient du billet Stanford HAI, qui parle d'une étude antérieure (« our previous study ») sans nommer les modèles ; d'après le relecteur, l'étude d'origine (Dahl et al., *Large Legal Fictions*, 2024, non lue) donne d'autres chiffres. Écris « un billet de Stanford HAI (mai 2024) rapporte… », précise que les questions portent sur des décisions de tribunaux américains, et n'attribue pas les chiffres à une étude que tu n'as pas lue.
2. **Une ou deux études (l.7, 21).** Awa ne sait pas si les deux chiffres viennent de la même étude. Dis clairement : la même équipe compare des assistants généralistes (l.7) et des outils juridiques avec RAG (l.21, préprint Magesh et al., « et ses co-auteurs »). l.21 : « selon le préprint », « en droit américain », outils de 2024 ; le billet HAI donne « plus de 34 % » pour Westlaw : signale l'écart en une demi-phrase.
3. **Définition de l'hallucination (l.21).** « Pour cette étude, une réponse hallucinée est soit fausse, soit juste mais appuyée sur une source qui ne la prouve pas. »
4. **Lewis 2020 déformé (l.7).** La source dit que mettre à jour les **connaissances** et prouver la provenance restent des problèmes ouverts (en 2020). Pas « les paramètres ».
5. **« Générer » promet trop (l.15).** Microsoft : « activant des citations précises » = rend possible. Écris « ce qui réduit les erreurs et permet de citer la source » ; « citations vérifiables » plutôt que « précises », pour ne pas contredire la l.21.
6. **Lien avec le module 3.3 (l.13, 42).** Dis que, dans un vrai RAG, la recherche se fait par similarité d'embeddings (module 3.3, détaillée dans `chaine-rag`), et qu'ici on la simule. Dans le code, tire les mots de recherche de `question` (pas un mot écrit à la main), et traite le cas « aucune fiche trouvée » : pas d'extrait, réponse « je ne sais pas », sans `IndexError` ; montre cette sortie aussi. Remplace `[...][0]` (ruff RUF015) par `next(..., None)`. Optionnel : une commande facultative pour envoyer le prompt à un petit modèle Ollama.
7. **Coût (l.25).** Awa travaille en local : « avec une API payante, plus de tokens coûtent plus cher ; en local, la réponse est plus lente et la fenêtre de contexte (module 3.1) peut être dépassée ». Le fait sur les tokens (f25) porte son renvoi.
8. **Mini-exercice ambigu (l.72-79).** Reprends la consigne du plan : « limite que le RAG vise à résoudre / limite qui reste même avec un RAG ». Cas 2 : dis que la recherche n'a trouvé aucune fiche utile. Cas 4 : dis que le document a été ajouté à la base de l'association. Solution l.77 : « demande-lui de dire « je ne sais pas », et vérifie qu'il le fait » (une consigne ne garantit rien).

## Mineur

9. l.5 : « peuvent ne pas suffire » (Microsoft), et `[^aws-rag-fr]` sur la date limite des connaissances (f7). « Raisonnement impossible à tracer » → « on ne peut pas savoir d'où vient la réponse ».
10. l.9 : c'est l'application qui cherche, pas le modèle : « on place sous ses yeux la page utile ». « Paramétrique / non paramétrique » : explique (« ce que le modèle a appris dans ses poids » / « des documents qu'on lui donne à lire ») ou retire.
11. l.11-15 : relie chaque étape à son mot anglais (*retrieve*, *augment*, *generate*). l.13 : « index » = une structure qui retrouve vite les passages, pas un « répertoire ».
12. l.17 : « tu **peux** contrôler l'accès à chaque passage » (Barnett : « seem to offer »), avec un exemple (une note réservée aux juristes) ; « plus précises » est une tendance, pas une garantie.
13. l.44-46 : « uniquement à partir de l'extrait » ; une demi-phrase : délimiter l'extrait contre l'injection viendra plus tard.
14. l.59 : « Si on envoie seulement la question, le modèle n'a aucune fiche à lire. »
15. l.3-9 : garde un seul point de vue (« tu… tes fiches »).
16. l.3 : le code du travail camerounais est annoncé mais l'exemple parle de permanences : aligne (un extrait fictif du code du travail) ou change l'annonce.
17. Sources jamais citées (llamaindex-rag, ollama-python-readme, ollama-blog-embeddings) : cite-les ou retire-les de `sources.yaml`.

## Pour le mainteneur (hors leçon)

- Glossaire : ajouter « hallucination », « index », « injection de prompt » (*prompt injection*).
- Lire l'étude d'origine (arXiv 2401.01301) si l'on veut ses chiffres exacts.
