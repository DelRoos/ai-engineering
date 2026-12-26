source <dossier-temporaire>/outils/commun.sh
echo "=== DEPOT"
r 'cd ~'
r 'git init -b main kara-git-log-avance'
r 'cd kara-git-log-avance'
git config user.name "Koffi Mensah"; git config user.email "koffi@example.com"
r 'K="Koffi Mensah <koffi@example.com>"'
r 'A="Aïcha Diallo <aicha@example.com>"'
r 'echo "# Coopérative de karité de Kara" > README.md'
r 'echo "Savon au karité : 800 FCFA" > produits.md'
r 'git add .'
quand "2026-12-01T09:12:00+0000"
r 'git commit --author="$K" -m "Création du site de la coopérative"'
r 'echo "Kara, Togo" > contact.md'
r 'git add .'
quand "2026-12-03T15:40:00+0000"
r 'git commit --author="$A" -m "Ajout de la page contact"'
r 'echo "Pommade : 1 500 FCFA" >> produits.md'
r 'git add .'
quand "2026-12-08T10:05:00+0000"
r 'git commit --author="$K" -m "Ajout de la pommade au catalogue"'
r 'mv produits.md catalogue.md'
r 'git add .'
quand "2026-12-11T11:30:00+0000"
r 'git commit --author="$A" -m "Renommage de produits.md en catalogue.md"'
r "sed -i 's/800 FCFA/900 FCFA/' catalogue.md"
r 'git add .'
quand "2026-12-15T16:20:00+0000"
r 'git commit --author="$A" -m "Correction du prix du savon"'
r 'echo "Ouvert du lundi au samedi" >> contact.md'
r 'git add .'
quand "2026-12-18T09:45:00+0000"
r "git commit --author=\"\$K\" -m \"Ajout des horaires d'ouverture\""
r "sed -i 's/1 500 FCFA/1 600 FCFA/' catalogue.md"
r 'git add .'
quand "2026-12-20T14:10:00+0000"
r 'git commit --author="$K" -m "Hausse du prix de la pommade"'
unset GIT_AUTHOR_DATE GIT_COMMITTER_DATE
r 'git log --oneline'
r 'cat catalogue.md'
