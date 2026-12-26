source "$(dirname "$0")/env.sh"
echo "=== EX1 (Aïcha reproduit le bug)"
r cd \~/kara-issues
tape 3
r python3 --version
r git log --oneline -1
