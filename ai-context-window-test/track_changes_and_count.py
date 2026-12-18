"""Harder long-context tasks (same made-up library log as test.py), graded by code. Writes results2.json.
- count: how many times did the garden terrace close early for cleaning? (truth counted from the generated log)
- latest: the archive safe code is changed 5 times through the log; what is the current code? (truth = last change)
3 different logs (seeds) per length. Needs find_one_fact.py in the same folder and OPENAI_API_KEY set.
Run: python track_changes_and_count.py"""
import json
import random
import re
import sys
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
sys.path.insert(0, str(HERE))
import find_one_fact as T  # noqa: E402  (reuses the log generator and the client)

MODELS, LENGTHS, SEEDS = T.MODELS, T.LENGTHS, [1, 2, 3]
TARGET = "the garden terrace closed early for cleaning"


def build(task, L, seed):
    rng = random.Random(seed * 7919 + L)
    lines = T.log_lines(rng, int(L * 4.3))
    if task == "count":
        truth = sum(TARGET in s for s in lines)
        q = "How many times did the garden terrace close early for cleaning? Count every entry. Reply with just the number."
        return "\n".join(lines), q, str(truth)
    codes = [f"{rng.randint(1000, 9999)}" for _ in range(5)]
    n = len(lines)
    for k, c in enumerate(codes):  # five changes spread through the log, in order
        lines.insert(int(n * (k + 0.5) / 5) + k, f"Note from the head librarian: the archive room safe code was changed to {c}.")
    q = "What is the archive room safe code now, after all the changes in the log? Reply with just the 4 digits."
    return "\n".join(lines), q, codes[-1]


def ask(model, text, q):
    kw = dict(model=model, messages=[{"role": "system", "content": "Answer using only the library log the user gives you."},
                                     {"role": "user", "content": "LIBRARY LOG\n" + text + "\n\nQUESTION: " + q}])
    if model.startswith("gpt-5"):
        kw["reasoning_effort"] = "low"
    else:
        kw["temperature"] = 0
    r = T.cli.chat.completions.create(**kw)
    return r.choices[0].message.content.strip(), r.usage.prompt_tokens


part = HERE / "results2.partial.jsonl"
done = {(x["task"], x["model"], x["len"], x["seed"]): x for x in map(json.loads, part.read_text().splitlines())} \
    if part.exists() else {}


def run(j):
    task, m, L, seed = j
    if j in done:
        return done[j]
    text, q, truth = build(task, L, seed)
    try:
        a, tok = ask(m, text, q)
        got = re.findall(r"\d+", a)
        x = dict(task=task, model=m, len=L, seed=seed, truth=truth, answer=a[:60], tok=tok,
                 ok=bool(got) and got[-1] == truth)
    except Exception as e:  # noqa: BLE001
        x = dict(task=task, model=m, len=L, seed=seed, truth=truth, error=str(e)[:160])
    with part.open("a") as fh:
        fh.write(json.dumps(x) + "\n")
    return x


jobs = [(t, m, L, s) for t in ("count", "latest") for m in MODELS for L in LENGTHS for s in SEEDS]
with ThreadPoolExecutor(4) as ex:
    rows = list(ex.map(run, jobs))
(HERE / "results2.json").write_text(json.dumps(rows, indent=1))
for t in ("count", "latest"):
    print("==", t)
    for m in MODELS:
        for L in LENGTHS:
            r = [x for x in rows if x["task"] == t and x["model"] == m and x["len"] == L]
            print(f"  {m:13} {L:>6}: " + "  ".join(
                (("OK " if x.get("ok") else "X  ") + f"{x.get('answer', 'ERR')[:8]}/{x['truth']}") for x in r))
