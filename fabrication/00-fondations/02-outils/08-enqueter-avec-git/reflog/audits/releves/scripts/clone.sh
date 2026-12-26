source "$(dirname "$0")/env.sh"
echo "=== CLONE"
r cd \~
r git clone kara-reflog kara-reflog-copie
r cd kara-reflog-copie
r git reflog
