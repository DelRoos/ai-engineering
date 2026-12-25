# Journal — 0.0/installer-python (Claude, 1er décembre 2026)

## Recherche et extraction — 2026-12-01

Sources lues avec lire_page.py ; faits et citations dans sources.yaml (0 bloquant à sources.py). Relevés réels : voir ../releves-1-decembre-2026.md.

## Plan et rédaction — 2026-12-01

La table des affirmations sourcées est audits/tableau-faits.md (une ligne par renvoi). Les phrases sans renvoi sont des relevés (marqués « relevé » dans la leçon, détail dans le fichier des relevés) ou des règles de la formation (marquées « Règle de la formation »).

### Décisions
- python3-pip écarté (90,8 Mo contre 2,6 Mo pour python3-venv seul, relevés) : venv installe pip dans chaque environnement (doc Python). Écart avec le plan validé, signalé au mainteneur.
- Mac : Python 3.14 (même série que Ubuntu 26.04) plutôt que 3.15, malgré la recommandation « la plus récente » de la doc Python : règle de la formation, à confirmer par le mainteneur.
- Linux ancien : passage de LTS en LTS (doc Ubuntu), pas de PPA.

### Doutes
- Debian : pages packages.debian.org protégées par un défi anti-robot, non lues ; la leçon ne parle que d'Ubuntu.
