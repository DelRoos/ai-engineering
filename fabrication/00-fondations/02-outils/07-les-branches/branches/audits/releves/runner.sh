# usage: runner.sh script
while IFS= read -r l; do printf '$ %s\n' "$l"; eval "$l"; done < "$1"
