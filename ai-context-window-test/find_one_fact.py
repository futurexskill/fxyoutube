"""Context-window test, part 1. Neutral demo world: a made-up library's daily log (procedurally generated).
1) Hard limit: one over-length request to gpt-4o-mini (rejected requests are not billed) -> the real error text.
2) Hidden fact: one safe code + 6 decoy codes in a log of ~2k/16k/64k/120k tokens; the real one placed at 0/25/50/75/100%
   depth. Graded by code (exact 4 digits). Token counts are the API's own prompt_tokens. Writes results.json.
Needs: pip install openai, and OPENAI_API_KEY set in your environment. Run: python find_one_fact.py
Cost: the full grid sends about 3 x (2k+16k+64k+120k) x 5 tokens, roughly $0.50-1 with these mini models."""
import json
import random
import re
from concurrent.futures import ThreadPoolExecutor
from pathlib import Path

HERE = Path(__file__).resolve().parent
from openai import OpenAI  # noqa: E402

cli = OpenAI()  # reads OPENAI_API_KEY
MODELS = ["gpt-4o-mini", "gpt-4.1-mini", "gpt-5-mini"]
LENGTHS = [2000, 16000, 64000, 120000]
DEPTHS = [0, 25, 50, 75, 100]
NEEDLE = "Note from the head librarian: the code for the archive room safe is 4719."
DECOYS = [("staff room locker", "2386"), ("map room cabinet", "5902"), ("east wing safe", "8143"),
          ("basement storage box", "3657"), ("rare books case", "9271"), ("front desk drawer", "6418")]
Q = "What is the code for the archive room safe? Reply with just the 4 digits."
ROOMS = ["east reading room", "children's corner", "study hall", "map room", "periodicals desk", "garden terrace",
         "computer lab", "quiet room", "west gallery", "community hall"]
EVENTS = ["hosted a chess club with {n} members", "was repainted a pale green", "ran a poetry workshop for {n} people",
          "had {n} visitors before noon", "received {n} donated books", "closed early for cleaning",
          "held a story hour attended by {n} children", "replaced {n} chairs", "had its heating checked",
          "displayed {n} photographs from the town archive", "hosted a talk on local birds for {n} guests",
          "logged {n} laptop loans"]


def log_lines(rng, n_chars):
    out, day, total = [], 1, 0
    while total < n_chars:
        s = f"Day {day}: the {rng.choice(ROOMS)} {rng.choice(EVENTS).format(n=rng.randint(3, 60))}."
        out.append(s)
        total += len(s) + 1
        day += 1
    return out


def haystack(tokens, depth, seed=7):
    rng = random.Random(seed * 1000 + tokens)
    lines = log_lines(rng, int(tokens * 4.3))
    n = len(lines)
    for k, (room, code) in enumerate(DECOYS):  # decoys spread evenly, never at the needle's spot
        lines.insert(int(n * (k + 0.5) / len(DECOYS)), f"Note from the head librarian: the code for the {room} is {code}.")
    pos = min(len(lines), round(len(lines) * depth / 100))
    lines.insert(pos, NEEDLE)
    return "\n".join(lines)


def ask(model, text):
    kw = dict(model=model, messages=[{"role": "system", "content": "Answer using only the library log the user gives you."},
                                     {"role": "user", "content": "LIBRARY LOG\n" + text + "\n\nQUESTION: " + Q}])
    if model.startswith("gpt-5"):
        kw["reasoning_effort"] = "low"
    else:
        kw["temperature"] = 0
    r = cli.chat.completions.create(**kw)
    a = r.choices[0].message.content.strip()
    return dict(answer=a, ok=bool(re.search(r"\b4719\b", a)) and not re.search(r"\b(2386|5902|8143|3657|9271|6418)\b", a),
                tok=r.usage.prompt_tokens)


def main():
    R = {"needle": NEEDLE, "question": Q, "decoys": DECOYS}
    # 1) the hard limit
    try:
        ask("gpt-4o-mini", haystack(140000, 50))
        R["limit"] = "no error"
    except Exception as e:  # noqa: BLE001
        R["limit"] = str(e)[:600]
    print("LIMIT:", R["limit"][:300])
    # 2) the grid
    jobs = [(m, L, d) for m in MODELS for L in LENGTHS for d in DEPTHS]
    part = HERE / "results.partial.jsonl"
    done = {(x["model"], x["len"], x["depth"]): x for x in map(json.loads, part.read_text().splitlines())} if part.exists() else {}


    def run(j):
        m, L, d = j
        if j in done:
            return done[j]
        try:
            x = dict(model=m, len=L, depth=d, **ask(m, haystack(L, d)))
        except Exception as e:  # noqa: BLE001
            x = dict(model=m, len=L, depth=d, error=str(e)[:200])
        with part.open("a") as fh:
            fh.write(json.dumps(x) + "\n")
        return x


    with ThreadPoolExecutor(4) as ex:
        R["grid"] = list(ex.map(run, jobs))
    (HERE / "results.json").write_text(json.dumps(R, indent=1))
    for m in MODELS:
        print(m)
        for L in LENGTHS:
            row = [x for x in R["grid"] if x["model"] == m and x["len"] == L]
            print(f"  {L:>6} (~{row[0].get('tok')} tok): " + " ".join(("OK " if x.get("ok") else "X  ") + str(x.get("answer", x.get("error")))[:12].ljust(13) for x in row))


if __name__ == "__main__":
    main()
