#!/usr/bin/env python3
"""Funniest one-line world prediction for 2030: score original candidates, write the winner.

Benchmark (from paid prediction-text winners): <=85 chars, >=4 dated/checkable-style
specifics (year 2030, counted items, named tech/object, price/percent), and a
contrast punchline in the final clause. Generic reasoning loses; specific figures win.
"""
import os
import re

CANDIDATES = [
    "2030: fridge orders $9 oat milk, shames 3 leftovers, yet I phone Mom: 'rice?'",
    "In 2030 my watch counts 10,000 steps, nags at 9pm, yet I drive 200m for $4 fries.",
    "2030: AI writes 40 emails, books 2 dentists, yet I still rehearse phone calls aloud.",
    "By 2030 my car parks itself, pays $6 tolls, yet I lose it in every mall garage.",
    "2030: glasses translate 30 languages live, yet nobody reads the 2-line group chat.",
    "In 2030 rent is $2,400, my robot vacuums daily, yet the houseplant dies in 9 days.",
    "2030: phone unlocks by face in 0.3s, yet I forget why I opened it 12 times a day.",
    "By 2030 delivery drones drop $5 coffee in 8 minutes, yet meetings start 15 late.",
    "2030: my mirror rates sleep 82%, skin 71%, yet I still ask friends 'do I look tired?'",
    "In 2030 kids code robots at 7, yet Grandpa prints emails to read them twice.",
    "2030: fridge suggests 14 recipes from 3 eggs, yet dinner is instant noodles again.",
    "By 2030 subscriptions cost $180/mo for 9 apps, yet I watch the same 3 shows nightly.",
    "2030: AI therapist remembers 200 sessions, yet I lie to it about 2 drinks a week.",
    "In 2030 toilets scan health daily, yet I still Google symptoms at 2am, panicking.",
]

TECH = r"\b(?:fridge|my watch|AI|car|glasses|robots?|phone|drones?|mirror|subscriptions|toilets?)\b"
CONTRAST = r"\byet\b|\bbut\b|\bstill\b"


def specifics(line):
    found = []
    if re.search(r"\b2030\b", line):
        found.append("year:2030")
    for m in re.finditer(r"\$\d[\d,]*", line):
        found.append("price:" + m.group())
    for m in re.finditer(r"\d+(?:\.\d+)?%", line):
        found.append("percent:" + m.group())
    for m in re.finditer(r"\b\d[\d,]*\s*(?:steps|emails|dentists|languages|days|times|minutes|recipes|eggs|apps|shows|sessions|drinks|leftovers|m|am|pm|s)\b", line):
        found.append("count:" + m.group())
    for m in re.finditer(TECH, line, re.I):
        found.append("tech:" + m.group().lower())
    # de-duplicate, keep order
    seen, out = set(), []
    for f in found:
        if f not in seen:
            seen.add(f)
            out.append(f)
    return out


def categories(spec):
    """Distinct specific categories, e.g. year/price/count/tech.

    Six specifics from one bucket (say, six prices) would look padded;
    the benchmark wants varied, independently checkable detail, so the
    winner must span at least three categories.
    """
    return sorted({item.split(":", 1)[0] for item in spec})


def audit_candidates(candidates):
    """Reject a pool that could silently produce a malformed entry."""
    if not candidates:
        raise ValueError("candidate pool is empty")
    if len(set(candidates)) != len(candidates):
        raise ValueError("candidate pool contains duplicates")
    for line in candidates:
        if line != line.strip() or "\n" in line:
            raise ValueError(f"candidate is not a clean single line: {line!r}")
        if not 1 <= len(line) <= 180:
            raise ValueError(f"candidate outside 1-180 gate: {line!r}")


def score(line):
    spec = specifics(line)
    contrast = 1 if re.search(CONTRAST, line, re.I) else 0
    # final clause carries the punchline: reward contrast word in last half
    tail = line[len(line) // 2:]
    tail_contrast = 1 if re.search(CONTRAST, tail, re.I) else 0
    economy = max(0, 90 - len(line)) / 10.0
    total = len(spec) * 10 + contrast * 15 + tail_contrast * 10 + economy
    return total, spec, contrast, tail_contrast


def write_entry(winner):
    """Write winner + newline to /output if usable, else ./output.

    Reads the file back and verifies it byte-for-byte, so a partial or
    wrong-path write fails loudly instead of submitting stale text.
    """
    preferred = "/output" if os.path.isdir("/output") or os.access("/", os.W_OK) else "output"
    for out_dir in dict.fromkeys([preferred, "output"]):
        try:
            os.makedirs(out_dir, exist_ok=True)
            path = os.path.join(out_dir, "entry.txt")
            with open(path, "w", encoding="utf-8", newline="\n") as fh:
                fh.write(winner + "\n")
            with open(path, encoding="utf-8") as fh:
                if fh.read() != winner + "\n":
                    raise OSError(f"read-back mismatch for {path}")
            return path
        except OSError:
            continue
    raise OSError("could not write entry.txt to /output or ./output")


def main():
    audit_candidates(CANDIDATES)
    ranked = sorted(CANDIDATES, key=lambda c: (-score(c)[0], len(c), c))
    print(f"{'score':>6} {'chars':>5} {'spec':>4}  line")
    for line in ranked:
        total, spec, _, _ = score(line)
        print(f"{total:6.1f} {len(line):5d} {len(spec):4d}  {line}")
    winner = ranked[0]
    total, spec, contrast, tail = score(winner)
    assert 1 <= len(winner) <= 180, "gate: 1-180 chars"
    assert len(winner) <= 85, f"benchmark: <=85 chars, got {len(winner)}"
    assert len(spec) >= 4, f"benchmark: >=4 specifics, got {spec}"
    cats = categories(spec)
    assert len(cats) >= 3, f"benchmark: >=3 specific categories, got {cats}"
    assert contrast and tail, "benchmark: contrast punchline in final clause"
    assert "\n" not in winner
    print(f"\nWINNER ({len(winner)} chars, {len(spec)} specifics {spec}, "
          f"categories {cats}): {winner}")
    path = write_entry(winner)
    print(f"wrote {path}")


if __name__ == "__main__":
    main()
