source "$(dirname "$0")/env.sh"
echo "=== MINI2"
r cd \~/kara-reflog
aicha
r git switch -c page-equipe
r 'echo "L’équipe de la coopérative de Kara" > equipe.md'
r git add equipe.md
r git commit -m '"Page de l’équipe"'
r git switch main
r git status
r git branch -D page-equipe
r git reflog -3
H=$(git rev-parse --short HEAD@{1})
r git branch page-equipe $H
r git log --oneline -2 page-equipe
