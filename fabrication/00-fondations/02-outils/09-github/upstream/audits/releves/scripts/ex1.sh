. "$(dirname "$0")/env.sh"
echo "### EX1"
cd ~/site-karite
r git remote -v
r git remote add upstream $KOFFI_URL
r git remote -v
r git fetch upstream
r git log --oneline main..upstream/main
