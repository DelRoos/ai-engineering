source "$(dirname "$0")/env.sh"
echo "=== SETUP"
r cd \~
r git init -b main kara-reflog
r cd kara-reflog
koffi
r 'echo "# Coopérative de karité de Kara" > README.md'
r 'echo "Beurre brut : 2 500 FCFA/kg" > catalogue.md'
r git add README.md catalogue.md
r git commit -m '"Site de la coopérative de Kara"'
r 'echo "Savon au karité : 800 FCFA" >> catalogue.md'
r git add catalogue.md
r git commit -m '"Ajout du savon au catalogue"'
r 'echo "Marché de Kara : samedi, de 7 h à 13 h" > horaires.md'
r git add horaires.md
r git commit -m '"Horaires du marché"'
r git log --oneline
echo "=== EX1a"
r cd \~/kara-reflog
r git status
r git reset --hard HEAD~1
r git log --oneline
r cat horaires.md
echo "=== EX1b"
r git reflog
echo "=== EX1c"
r git log --oneline -1 HEAD@{1}
r git branch recup-horaires $(git rev-parse --short HEAD@{1})
r git log --oneline --all --graph
echo "=== EX1d"
r git merge recup-horaires
r git branch -d recup-horaires
r git log --oneline
r cat horaires.md
r git reflog
