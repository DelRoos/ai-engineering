import json, sys, yaml
home = sys.argv[1]
print("PyYAML", yaml.__version__)
data = yaml.safe_load(open(f"{home}/kara-github-actions/.github/workflows/verifier-site.yml", encoding="utf-8"))
print(data)
steps = data["jobs"]["verifier"]["steps"]
print(steps)
assert len(steps) == 2 and steps[0]["uses"] == "actions/checkout@v7"
full = open(f"{home}/kara-github-actions/.github/workflows/verifier-site.yml", encoding="utf-8").read() + "      - name: Vérifier le prix du beurre\n        run: grep \"2 500 FCFA\" catalogue.md\n"
print(yaml.safe_load(full)["jobs"]["verifier"]["steps"])
def essai(titre, texte):
    print("---", titre)
    try:
        print(yaml.safe_load(texte))
    except yaml.YAMLError as e:
        print(type(e).__name__, ":", e)
base = open(f"{home}/kara-github-actions/.github/workflows/verifier-site.yml", encoding="utf-8").read()
essai("tabulation", base.replace("  verifier:", "\tverifier:"))
essai("retrait faux", base.replace("        run: cat", "      run: cat"))
essai("espace oublié", base.replace("run: cat", "run:cat"))
essai("deux-points dans la valeur", "name: Vérifier : la page")
essai("tiret oublié", base.replace("      - name: Vérifier la page", "        name: Vérifier la page"))
