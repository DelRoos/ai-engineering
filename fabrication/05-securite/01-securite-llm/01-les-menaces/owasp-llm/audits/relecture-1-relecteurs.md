# Relecture 1 de la leçon owasp-llm — 26 novembre 2026

Rapport fusionné : Awa et relecteur expert. L'édition 2026 du Top 10 existe bien (publiée en août 2026), les 10 codes et intitulés sont exacts, les 78 citations se retrouvent dans `pages/`, le code tourne, la longueur est bonne (678 mots). Awa réussit le mini-exercice, mais lit beaucoup de passages sans les comprendre : la leçon est trop dense. **Verdict : non relue** (0 bloquant, 10 majeurs). Une seule correction est prévue : traite tout. Tu ne peux pas lire de nouvelle page.

## Majeur

1. **Origine des descriptions (l.37-52).** Pour 9 risques sur 10, la description vient de l'OWASP AI Exchange (`d7940c1db45d0dc5.txt`), pas de l'entrée officielle 2026, que tu n'as pas lue. Dis-le clairement (« selon l'OWASP AI Exchange, … ») et ne présente pas ces phrases comme la définition officielle. Note au journal que les fiches `2026/final/LLM0x_*.md` restent à lire.
2. **Le scénario (l.3-4).** Awa ne connaît ni Korhogo ni Yacouba. En 2 ou 3 phrases : qui est Yacouba, ce que fait l'agent (RAG et outils), ce que contenait le document piégé.
3. **Le classement (l.21).** « Le vote compte pour 75 % du classement, les incidents (6 639 classés sur 7 714) pour 25 %. »
4. **L'effet de défense (l.23-24).** Dis le contraste : l'injection reste 1re de la liste grâce au vote, mais elle sortirait du top 10 si l'on comptait les seuls incidents publics (f65). Conclusion : peu d'incidents ne veut pas dire peu de risque.
5. **Ordre (l.27-29).** Les changements depuis 2025 arrivent avant la liste et emploient des noms pas encore définis. Mets ce paragraphe après la liste, et dis la règle : « les numéros changent d'une édition à l'autre : écris toujours l'année avec le code (LLM01:2026) ». « Hidden Context Exposure » est un cadre élargi (f69).
6. **XSS (l.52, question 4).** Définis-le : « du code JavaScript caché dans la réponse, que le navigateur de l'utilisateur exécute ».
7. **Sigles (l.57, 60, 63).** AISVS (nom complet, avec `[^owasp-ai-exchange-overview]` : f45, f46, f47 sont sans renvoi), Top 10 for Agentic Applications 2026 (nom complet et renvoi, f42), NIST, MITRE ATLAS, CWE : une demi-phrase chacun (ce que c'est, à quoi il sert), ou renvoie à la notion `cadres-securite-ia` et retire-les d'ici. « Sécurité classique » : la sécurité des applications sans IA.
8. **Phrases trop compressées (l.45).** Dis en entier : les droits d'accès des documents d'origine ne sont souvent pas recopiés dans la base vectorielle ; on peut tenter de retrouver le texte d'origine à partir des embeddings. Un exemple (une fiche patient indexée que tout le monde retrouve).
9. **L'encadré (l.69).** « Ne compte pas sur le prompt ni sur l'entraînement du modèle pour décider qui a le droit de voir quoi. »
10. **Tableau récapitulatif.** Les risques sont rangés par zones, donc les numéros sont mélangés : ajoute un petit tableau de LLM01 à LLM10 (code, nom anglais, idée en français), et dis que les zones sont un choix de la leçon (si l'OWASP ne les donne pas).

## Mineur

11. l.4 : « les risques des **applications** LLM » (f71). l.7 : c'est la communauté qui est neutre face aux éditeurs (f3).
12. l.9-11 : un renvoi par fait (f6, f7, f8). l.10 : plus dure à sécuriser **qu'un formulaire ou une requête SQL**, aux champs fixes. l.9 : RAG et fine-tuning : glose selon le glossaire, ou rien (prérequis).
13. l.13 : dis d'abord que l'OWASP publie un Top 10 des risques des applications LLM, mis à jour régulièrement.
14. l.16 : l'analogie du mobile money : relie-la (les plafonds de la caisse = des règles qui ne dépendent pas de la vigilance de l'agent ; la liste des fraudes courantes = le Top 10), comme dans le plan.
15. l.37 : définis l'injection de prompt (un texte qui fait suivre au modèle les consignes de l'attaquant), directe et indirecte.
16. l.42 : « le modèle ne sait pas vérifier qui a le droit de voir une information ». l.43, 49 : définis « artefact » et « élever ses privilèges ». l.49 : ce sont les hallucinations et les injections qui déclenchent des actions non voulues (f58).
17. l.60-61 : « mémoire inter-sessions », « effets en aval », « étiquette agentique » : en mots simples ou retire.
18. l.64-65 : ANSSI et CNIL sont des autorités **françaises** : dis-le. CNIL (f54) : l'usage « doit être précédé » d'une analyse de risques, et ne reprends jamais une sortie telle quelle.
19. l.77 : « codes du Top 10 OWASP pour les applications LLM 2026 » (il existe aussi un Top 10 web et un Top 10 agentique). l.82 : « Clé d'accès d'un outil » (f75, *credentials*).
20. Avant l'exemple : « un incident peut relever de plusieurs risques ». Solution 3 : dis pourquoi LLM04 l'emporte (origine non vérifiée = chaîne d'approvisionnement) et cite LLM05 comme risque voisin.

## Pour le mainteneur (hors leçon)

- `05-securite/01-securite-llm/fiche.md` l.132 indique encore « édition 2025 » ; l.157 garde un TODO sur la version : l'édition 2026 est publiée (août 2026).
- Lire les entrées officielles LLM01 à LLM10:2026 lors d'une prochaine reprise de la leçon.
