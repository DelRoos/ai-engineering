. "$(dirname "$0")/env.sh"
echo "### ERR1"
cd $S/pc-koffi/site-karite
echo "L’équipe de la coopérative de Kara" > equipe.md
git add equipe.md; git commit -q -m "Page de l’équipe"
git push -q origin main 2>&1
cd ~/site-karite
r git switch main
r git fetch
r git status
r git fetch upstream
r git status
r git log --oneline main..upstream/main
echo "### ERR1-fin (sync, non montré)"
r git merge --ff-only upstream/main
r git push origin main
