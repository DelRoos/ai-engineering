source <dossier-temporaire>/outils/commun.sh
echo "=== DEPOT SANS DATES (comme chez Awa)"
r 'cd ~'
r 'git init -b main kara-git-log-avance-2'
r 'cd kara-git-log-avance-2'
git config user.name "Awa Test"; git config user.email "awa@example.com"
r 'K="Koffi Mensah <koffi@example.com>"'
r 'A="Aïcha Diallo <aicha@example.com>"'
r 'echo "# Coopérative de karité de Kara" > README.md'
r 'echo "Savon au karité : 800 FCFA" > produits.md'
r 'git add .'

r 'git commit --author="$K" -m "Création du site de la coopérative"'
r 'echo "Kara, Togo" > contact.md'
r 'git add .'

r 'git commit --author="$A" -m "Ajout de la page contact"'
r 'echo "Pommade : 1 500 FCFA" >> produits.md'
r 'git add .'

r 'git commit --author="$K" -m "Ajout de la pommade au catalogue"'
r 'mv produits.md catalogue.md'
r 'git add .'

r 'git commit --author="$A" -m "Renommage de produits.md en catalogue.md"'
r "sed -i 's/800 FCFA/900 FCFA/' catalogue.md"
r 'git add .'

r 'git commit --author="$A" -m "Correction du prix du savon"'
r 'echo "Ouvert du lundi au samedi" >> contact.md'
r 'git add .'

r "git commit --author=\"\$K\" -m \"Ajout des horaires d'ouverture\""
r "sed -i 's/1 500 FCFA/1 600 FCFA/' catalogue.md"
r 'git add .'

r 'git commit --author="$K" -m "Hausse du prix de la pommade"'
unset GIT_AUTHOR_DATE GIT_COMMITTER_DATE
r 'git log --oneline'
r 'cat catalogue.md'
echo "=== MINI ET DATES CHEZ AWA"
r 'git log --oneline --since="2026-12-05" --until="2026-12-16"'
r 'git log --oneline --since="1 hour ago" | wc -l'
r 'git log --oneline --until="1 hour ago"'
r 'git log --since="1 hour ago" --format="%h %as %an : %s" -- contact.md'
r 'git log --oneline --author="Koffi" --grep="prix"'
r 'git log -1 --format="%an / %cn"'
H=$(git log --format=%h --grep="page contact")
r "git show $H:contact.md"
