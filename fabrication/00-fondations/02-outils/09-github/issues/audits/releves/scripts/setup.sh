source "$(dirname "$0")/env.sh"
echo "=== SETUP"
r cd \~
r git init -b main kara-issues
r cd kara-issues
koffi
cat > total.py <<'PY'
# total.py : total d'une commande de beurre de karité
PRICE_PER_KG = "2500"  # prix du kilo de beurre brut, en FCFA
quantity = int(input("Quantité (kg) : "))
total = PRICE_PER_KG * quantity
print(f"Total : {total} FCFA")
PY
r git add total.py
r git commit -m '"Calcul du total d’une commande"'
r git log --oneline
