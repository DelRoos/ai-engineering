export HOME=$1; cd ~/kara-workflow-tests; export NO_COLOR=1 LANG=C LC_ALL=C.UTF-8 PIP_DISABLE_PIP_VERSION_CHECK=1
source .venv/bin/activate
r(){ echo "\$ $*"; "$@"; echo "[code de sortie : $?]"; }
git add . ; git -c color.ui=never commit -q -m "Tests automatiques à chaque push"
echo "### 1. tout est vert"; r python commande.py; r python -m pytest; r ruff check
r git --no-pager log --oneline
echo "### 2. bug d'Aïcha (quantité oubliée)"
git switch -q -c calcul-plus-court
python - <<'P'
p='commande.py';s=open(p).read()
s=s.replace("""    total = 0
    for product, quantity in order.items():
        total += PRICES[product] * quantity
    return total
""","""    return sum(PRICES[product] for product in order)
""");open(p,'w').write(s)
P
cat commande.py
r python commande.py; r python -m pytest; r ruff check
git switch -q main -f
echo "### 3. pytest seul"; r pytest
echo "### 4. machine neuve, pytest oublié"
deactivate; cp requirements.txt /tmp/req.$$; printf 'ruff==0.17.6\n' > requirements.txt
python3.14 -m venv .venv-neuf; source .venv-neuf/bin/activate
python -m pip install -q -r requirements.txt; r python -m pytest
deactivate; cp /tmp/req.$$ requirements.txt; rm /tmp/req.$$; source .venv/bin/activate
echo "### 5. import inutilisé"; sed -i '' '1i\
import json\
' commande.py; r python -m pytest -q; r ruff check --output-format=concise; git checkout -q commande.py
echo "### 6. dossier de tests absent"; mv tests /tmp/tt.$$; r python -m pytest; mv /tmp/tt.$$ tests
echo "### 7. bug via pytest cible"; git status --short; python --version; git --version
