source "$(dirname "$0")/env.sh"
echo "=== EX2 (Koffi corrige sur une branche)"
r cd \~/kara-issues
koffi
r git switch -c correction-total
sed -i '' 's/^PRICE_PER_KG = "2500"/PRICE_PER_KG = 2500/' total.py
r git diff
tape 3
r git add total.py
r git commit -m '"Corrige le calcul du total"' -m '"Fixes #12"'
r git log -1
r git log --oneline -2
