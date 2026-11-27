"""Run: python3 tests/test_tools.py  (standard library only)"""
import json, os, random, subprocess, sys, tempfile
ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PANEL = os.path.join(ROOT, "skills", "buyer-panel")

def run(*args, ok=True):
    r = subprocess.run([sys.executable, *args], capture_output=True, text=True)
    assert (r.returncode == 0) == ok, r.stdout + r.stderr
    return r

def main():
    d = tempfile.mkdtemp()
    cust = os.path.join(ROOT, "example", "customer.json")
    a, b = os.path.join(d, "a.json"), os.path.join(d, "b.json")
    run(os.path.join(PANEL, "make_buyers.py"), cust, "--count", "100", "--out", a)
    run(os.path.join(PANEL, "make_buyers.py"), cust, "--count", "100", "--out", b)
    A, B = json.load(open(a)), json.load(open(b))
    assert A == B, "same seed must give the same panel"
    assert len(A["buyers"]) == 100 and len({x["id"] for x in A["buyers"]}) == 100
    run(os.path.join(PANEL, "make_buyers.py"), cust, "--seed", "7", "--out", os.path.join(d, "c.json"))
    assert json.load(open(os.path.join(d, "c.json"))) != A, "different seed must differ"
    # tally on invented answers (a test of the counting, not a real panel)
    ans = os.path.join(d, "answers"); os.makedirs(ans)
    rng = random.Random(1)
    rows = [{"id": x["id"], "decision": "buy" if i < 6 else ("try" if i < 9 else "pass"), "reason_key": x["main_worry_key"], "reason": "test"} for i, x in enumerate(A["buyers"])]
    json.dump(rows[:50], open(os.path.join(ans, "batch-01.json"), "w"))
    json.dump(rows[50:], open(os.path.join(ans, "batch-02.json"), "w"))
    out = os.path.join(d, "results.md")
    r = run(os.path.join(PANEL, "tally.py"), ans, "--buyers", a, "--expect", "100", "--out", out)
    assert "6 of 100 would buy" in r.stdout and "3 more would try" in r.stdout, r.stdout
    # missing buyers must fail loudly
    os.remove(os.path.join(ans, "batch-02.json"))
    run(os.path.join(PANEL, "tally.py"), ans, "--buyers", a, "--out", out, ok=False)
    run(os.path.join(PANEL, "tally.py"), ans, "--expect", "100", "--out", out, ok=False)
    # an invented buyer id must fail
    json.dump([{"id": "B999", "decision": "pass", "reason_key": "price"}], open(os.path.join(ans, "ghost.json"), "w"))
    run(os.path.join(PANEL, "tally.py"), ans, "--buyers", a, "--out", out, ok=False)
    os.remove(os.path.join(ans, "ghost.json"))
    # an invalid reason key must fail
    json.dump([{"id": "B001", "decision": "pass", "reason_key": "vibes"}], open(os.path.join(ans, "badkey.json"), "w"))
    run(os.path.join(PANEL, "tally.py"), ans, "--out", out, ok=False)
    os.remove(os.path.join(ans, "badkey.json"))
    # bad decision value must fail
    json.dump([{"id": "B001", "decision": "maybe"}], open(os.path.join(ans, "bad.json"), "w"))
    run(os.path.join(PANEL, "tally.py"), ans, "--out", out, ok=False)
    # a text price must fail
    json.dump({"who": "x", "price": "cheap", "currency": "SGD", "segments": ["a"]}, open(os.path.join(d, "txt.json"), "w"))
    run(os.path.join(PANEL, "make_buyers.py"), os.path.join(d, "txt.json"), "--out", a, ok=False)
    # bad customer file must fail
    json.dump({"who": "x"}, open(os.path.join(d, "bad_c.json"), "w"))
    run(os.path.join(PANEL, "make_buyers.py"), os.path.join(d, "bad_c.json"), "--out", a, ok=False)
    print("all tests passed")

main()
