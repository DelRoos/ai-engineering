"""Juge le rapport du marché : le résultat d'abord, puis les lectures et les opérations.

Aucune durée n'est jugée. Les lectures et les opérations se comptent sur deux marchés,
le second quatre fois plus grand (voir spies.py).
"""

import ast
import importlib
import os
import traceback
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

import spies
from lancer_tests import run_learner_tests

TARGET_DIR = Path(__file__).resolve().parent.parent / os.environ.get(
    "CHECK_TARGET", "starter"
)
TEST_FILE = "test_market_report.py"
GIVEN_TESTS = [
    "test_one_vendor",
    "test_vendors_keep_their_order_and_totals",
    "test_best_product_adds_its_sales",
]
WRONG_REPORT = """def build_report(vendors_path, sales_path):
    return "rapport faux"
"""

MAX_READS = 2
SMALL, LARGE = 40, 160
# Marché quatre fois plus grand : la solution fait 4 fois plus d'opérations. La plus légère
# des boucles imbriquées en fait plus de 8 fois plus (voir le journal).
MAX_GROWTH = 5

# Situation : vendeurs inscrits, ventes, rapport calculé à la main.
CASES = {
    "les ventes de trois vendeurs sont mélangées": (
        ["V-2", "V-7", "V-5"],
        [
            ("V-7", "huile", 9000),
            ("V-2", "farine", 3000),
            ("V-7", "sombe", 2000),
            ("V-5", "sombe", 4000),
            ("V-2", "huile", 5000),
            ("V-2", "farine", 2500),
            ("V-7", "sombe", 1500),
        ],
        # Moyenne : 27 000 / 3 = 9 000.
        [
            ("V-2", 10_500, "farine", True),
            ("V-7", 12_500, "huile", True),
            ("V-5", 4000, "sombe", False),
        ],
    ),
    "un vendeur inscrit n'a rien vendu": (
        ["V-2", "V-7", "V-5"],
        [("V-2", "farine", 6000), ("V-5", "huile", 2000)],
        # Moyenne : 8 000 / 3, environ 2 667.
        [
            ("V-2", 6000, "farine", True),
            ("V-7", 0, None, False),
            ("V-5", 2000, "huile", False),
        ],
    ),
    "deux produits d'un vendeur sont à égalité": (
        ["V-2", "V-7"],
        [
            ("V-7", "farine", 1000),
            ("V-2", "sombe", 3000),
            ("V-2", "farine", 5000),
            ("V-2", "sombe", 2000),
        ],
        # Moyenne : 11 000 / 2 = 5 500. V-2 a vendu du sombe avant la farine.
        [("V-2", 10_000, "sombe", True), ("V-7", 1000, "farine", False)],
    ),
    "un vendeur est exactement à la moyenne": (
        ["V-2", "V-7", "V-5"],
        [("V-2", "farine", 4000), ("V-7", "huile", 7000), ("V-5", "sombe", 1000)],
        # Moyenne : 12 000 / 3 = 4 000.
        [
            ("V-2", 4000, "farine", False),
            ("V-7", 7000, "huile", True),
            ("V-5", 1000, "sombe", False),
        ],
    ),
    "un vendeur de passage n'est pas inscrit": (
        ["V-2", "V-7"],
        [("V-2", "farine", 4000), ("P-1", "huile", 20_000), ("V-7", "sombe", 3000)],
        # Moyenne : 27 000 / 2 = 13 500, avec la vente de P-1.
        [("V-2", 4000, "farine", False), ("V-7", 3000, "sombe", False)],
    ),
    "il n'y a aucune vente": (
        ["V-2", "V-7"],
        [],
        [("V-2", 0, None, False), ("V-7", 0, None, False)],
    ),
    "aucun vendeur n'est inscrit": ([], [("P-1", "huile", 2000)], []),
}


def fail_if(condition, message):
    """Échoue avec le message seul, sans détail technique."""
    __tracebackhide__ = True
    if condition:
        raise AssertionError(message)


def describe(error):
    """Résume une erreur, avec la ligne du code de l'apprenante si elle est connue."""
    lines = [
        f", ligne {frame.lineno}"
        for frame in traceback.extract_tb(error.__traceback__)
        if Path(frame.filename).name == "market_report.py"
    ]
    return f"{type(error).__name__} ({error}){lines[-1] if lines else ''}"


def load_build_report():
    """Pose les espions une fois, charge market_report.py et renvoie build_report."""
    __tracebackhide__ = True
    try:
        market_data = importlib.import_module("market_data")
        if not hasattr(market_data, "with_spies"):
            spies.install(market_data)
            market_data.with_spies = True
        module = importlib.import_module("market_report")
    except (Exception, SystemExit) as error:  # noqa: BLE001 - toute erreur est expliquée
        problem = describe(error)
    else:
        function = getattr(module, "build_report", None)
        fail_if(
            not callable(function),
            "La fonction build_report n'existe plus dans market_report.py. Garde son nom.",
        )
        return function
    raise AssertionError(f"market_report.py ne peut pas être chargé : {problem}")


def write_files(folder, vendors, sales):
    """Écrit les deux fichiers et renvoie leurs chemins."""
    vendors_path, sales_path = folder / "vendors.csv", folder / "sales.csv"
    vendors_path.write_text("\n".join(["vendor", *vendors]) + "\n", encoding="utf-8")
    lines = ["vendor,product,amount"]
    lines += [f"{vendor},{product},{amount}" for vendor, product, amount in sales]
    sales_path.write_text("\n".join(lines) + "\n", encoding="utf-8")
    return str(vendors_path), str(sales_path)


def check_report(build_report, folder, situation, vendors, sales, expected):
    """Compare le rapport à celui qui est attendu, ligne par ligne."""
    __tracebackhide__ = True
    paths = write_files(folder, vendors, sales)
    spies.reset(*paths)
    advice = (
        "Rapide ou non, un rapport faux est refusé. Relis les règles, ajoute un test "
        "pour cette situation, puis corrige."
    )
    try:
        report = build_report(*paths)
    except Exception as error:  # noqa: BLE001 - toute erreur est expliquée
        problem = describe(error)
    else:
        fail_if(
            not isinstance(report, list) or len(report) != len(expected),
            f"Rapport faux quand {situation} : il faut une liste de {len(expected)} "
            f"ligne(s), une par vendeur inscrit. Obtenu : {str(report)[:150]}. {advice}",
        )
        for line, right in zip(report, expected, strict=True):
            fail_if(
                line != right,
                f"Rapport faux quand {situation} : ligne attendue {right}, obtenue "
                f"{line}. {advice}",
            )
        return
    raise AssertionError(
        f"build_report s'arrête sur une erreur quand {situation} : {problem}. {advice}"
    )


def check_cases(build_report, folder):
    """Vérifie tous les petits marchés calculés à la main."""
    __tracebackhide__ = True
    for situation, case in CASES.items():
        check_report(build_report, folder, situation, *case)


def make_market(size):
    """Un marché de 5 vendeurs types répétés. La moyenne vaut toujours 5 500 FC."""
    vendors = [f"V-{number:03}" for number in range(size)]
    prices = [1000 * (number % 5 + 1) for number in range(size)]
    sales = [
        (vendor, "farine", price) for vendor, price in zip(vendors, prices, strict=True)
    ]
    sales += [(vendor, "huile", 2500) for vendor in vendors]
    expected = [
        (vendor, price + 2500, "farine" if price > 2500 else "huile", price > 3000)
        for vendor, price in zip(vendors, prices, strict=True)
    ]
    return vendors, sales, expected


def measure(build_report, folder, size):
    """Vérifie le rapport d'un grand marché, et renvoie les compteurs."""
    __tracebackhide__ = True
    situation = f"le marché a {size} vendeurs et {2 * size} ventes"
    check_report(build_report, folder, situation, *make_market(size))
    return dict(spies.work), dict(spies.opened)


def check_learner_tests(folder):
    """Les tests fournis sont encore là, et tous les tests sont verts."""
    __tracebackhide__ = True
    fail_if(
        not (TARGET_DIR / TEST_FILE).exists(),
        f"{TEST_FILE} n'existe plus. Remets-le : il protège ton programme.",
    )
    # Deux lancements : le vrai programme, puis un rapport absurde. Avec le second, un
    # test qui reste vert ne vérifie rien.
    wrong = folder / "wrong_report.py"
    wrong.write_text(WRONG_REPORT, encoding="utf-8")
    runs = [("copie", None), ("copie_fausse", {"market_report.py": wrong})]
    with ThreadPoolExecutor(max_workers=2) as pool:
        (results, code, output), (wrong_results, _, _) = pool.map(
            lambda run: run_learner_tests(
                folder / run[0], TARGET_DIR, [TEST_FILE], run[1]
            ),
            runs,
        )
    fail_if(code == -1, f"{TEST_FILE} n'a pas fini : {output}")
    states = {name.split("::")[-1]: state for name, state in results.items()}
    for name in GIVEN_TESTS:
        fail_if(
            name not in states,
            f"Le test fourni {name} n'a pas tourné. Lance python -m pytest dans ton "
            "dossier : ce test doit être là, avec son nom.",
        )
    for name, state in states.items():
        fail_if(
            state != "passed",
            f"Ton test {name} n'est pas vert dans {TEST_FILE}. Calcule son résultat à la "
            "main : si le test a raison, corrige market_report.py ; sinon, corrige le test.",
        )
    for name, state in wrong_results.items():
        fail_if(
            state == "passed",
            f"Ton test {name.split('::')[-1]} reste vert même quand build_report renvoie "
            "n'importe quoi : il ne vérifie rien. Compare le rapport entier avec assert.",
        )


def test_resultat_et_lectures(tmp_path):
    build_report = load_build_report()
    check_learner_tests(tmp_path)
    check_cases(build_report, tmp_path)
    for size in (SMALL, LARGE):
        calls, openings = measure(build_report, tmp_path, size)
        for name in ("sales", "vendors"):
            fail_if(
                calls[name] == 0,
                f"Le rapport est juste, mais il n'appelle pas read_{name}. Lis {name}.csv "
                f"avec cette fonction de market_data.py : c'est elle qui compte.",
            )
            reads = max(calls[name], openings[name])
            fail_if(
                reads > MAX_READS,
                f"Le rapport est juste, mais il lit {name}.csv {reads} fois pour {size} "
                f"vendeurs. Le but est {MAX_READS} fois au plus. Cherche ce qui relit ce "
                "fichier à chaque tour, aussi dans les fonctions appelées par la boucle.",
            )


def test_resultat_et_operations(tmp_path):
    build_report = load_build_report()
    check_cases(build_report, tmp_path)
    small, large = (
        measure(build_report, tmp_path, size)[0]["operations"]
        for size in (SMALL, LARGE)
    )
    fail_if(
        small == 0,
        "Le rapport est juste, mais il n'utilise pas les ventes de read_sales. Lis les "
        "fichiers avec les fonctions de market_data.py.",
    )
    fail_if(
        large > MAX_GROWTH * small,
        f"Le rapport est juste, mais il refait trop de travail : {small} opérations pour "
        f"{SMALL} vendeurs, {large} pour {LARGE}. Le marché est 4 fois plus grand, le "
        f"travail {large / small:.1f} fois. Le but est {MAX_GROWTH} fois au plus. Cherche "
        "ce qui parcourt tout le marché, ou refait le même calcul, pour chaque vendeur.",
    )


def read_gain():
    """Lit GAIN_MS sans exécuter gain.py, et renvoie son texte."""
    __tracebackhide__ = True
    try:
        tree = ast.parse((TARGET_DIR / "gain.py").read_text("utf-8"))
    except Exception as error:  # noqa: BLE001 - toute erreur est expliquée
        problem = error
    else:
        for node in tree.body:
            if isinstance(node, (ast.Assign, ast.AnnAssign)) and node.value:
                targets = getattr(node, "targets", None) or [node.target]
                if "GAIN_MS" in map(ast.unparse, targets):
                    return node.value
        return ast.Constant(None)
    raise AssertionError(f"gain.py ne peut pas être lu : {problem}")


def compute(node):
    """Calcule un nombre, ou un calcul simple comme 3 * 2 / 1000. Sinon, None."""
    if isinstance(node, ast.Constant) and type(node.value) in (int, float):
        return node.value
    if isinstance(node, ast.UnaryOp) and isinstance(node.op, ast.USub):
        value = compute(node.operand)
        return None if value is None else -value
    if isinstance(node, ast.BinOp):
        left, right = compute(node.left), compute(node.right)
        if left is None or right is None:
            return None
        if isinstance(node.op, ast.Add):
            return left + right
        if isinstance(node.op, ast.Sub):
            return left - right
        if isinstance(node.op, ast.Mult):
            return left * right
        if isinstance(node.op, ast.Div) and right:
            return left / right
    return None


def test_gain():
    node = read_gain()
    text = ast.unparse(node)
    fail_if(
        text == "None",
        "GAIN_MS n'est pas rempli dans gain.py. Fais le calcul de la partie 4.",
    )
    value = compute(node)
    fail_if(
        value is None,
        f"GAIN_MS vaut {text} : ce n'est pas un nombre. Écris un point à la place de la "
        "virgule, sans guillemets et sans unité.",
    )
    fail_if(
        abs(value - 0.12) > 0.001,
        f"GAIN_MS vaut {text} : ce n'est pas le gain d'un rapport, en millisecondes. Mets "
        "d'abord les deux durées dans la même unité. Calcule ensuite le gain d'un appel, "
        "puis multiplie-le par le nombre d'appels.",
    )
