. "$(dirname "$0")/env.sh"
echo "### EX2"
cd ~/site-karite
r git switch main
r git status
r git merge --ff-only upstream/main
r git push origin main
r git log --oneline
r git switch -c page-contact
