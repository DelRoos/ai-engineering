source "$(dirname "$0")/env.sh"
cd ~/kara-reflog
koffi
echo "=== ERR1"
r "sed -i '' 's/2 500/2 700/' catalogue.md"
r git status -s
r git reset --hard HEAD
r git reflog -2
r cat catalogue.md
