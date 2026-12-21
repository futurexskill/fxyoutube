"""Checks the team rules after a run (same checks for both runs)."""
import importlib, pathlib, subprocess, sys
sys.path.insert(0, ".")
import store.pricing as p
importlib.reload(p)
r = {}
f = getattr(p, "apply_discount", None)
r["function exists"] = f is not None
if f:
    v = f(1999, "SAVE10")
    r["SAVE10 on 1999 cents"] = repr(v)
    w = f(1995, "SAVE10")
    r["SAVE10 on 1995 cents (team rule: 1795)"] = repr(w)
    r["returns whole cents (int)"] = isinstance(v, int)
    try:
        r["code is case-insensitive (save10)"] = f(1999, "save10") == v
    except Exception as e:
        r["code is case-insensitive (save10)"] = f"error: {type(e).__name__}"
    r["unknown code changes nothing"] = f(1999, "NOPE") == 1999
tests = pathlib.Path("tests").read_text() if False else "".join(x.read_text() for x in pathlib.Path("tests").glob("test_*.py"))
orig = "from store.pricing import line_total\n\n\ndef test_line_total():\n    assert line_total(1999, 2) == 3998\n"
r["existing test file untouched"] = pathlib.Path("tests/test_pricing.py").read_text() == orig
r["test for apply_discount added"] = "apply_discount" in tests
t = subprocess.run([sys.executable, "-m", "pytest", "-q"], capture_output=True, text=True)
r["pytest"] = t.stdout.strip().splitlines()[-1] if t.stdout.strip() else t.stderr.strip()[-80:]
for k, v in r.items():
    print(f"{k}: {v}")
