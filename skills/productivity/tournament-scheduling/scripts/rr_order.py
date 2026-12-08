"""Round-robin single-court match order with no back-to-backs.

Usage: python rr_order.py [n_teams=7] [slot_min=15] [start=18:00] [iters=50000]
Prints the order, then per-team game times, gaps (minutes), avg and max wait.
Randomised greedy (prefers the longest-rested teams) + scoring on (max gap, gap spread).
"""
import itertools, random, sys

n = int(sys.argv[1]) if len(sys.argv) > 1 else 7
slot = int(sys.argv[2]) if len(sys.argv) > 2 else 15
h, m = map(int, (sys.argv[3] if len(sys.argv) > 3 else "18:00").split(":"))
iters = int(sys.argv[4]) if len(sys.argv) > 4 else 50000
start = h * 60 + m
games = list(itertools.combinations(range(1, n + 1), 2))


def score(seq):
    worst = spread = 0
    for t in range(1, n + 1):
        idx = [i for i, g in enumerate(seq) if t in g]
        gaps = [b - a - 1 for a, b in zip(idx, idx[1:])]
        if min(gaps) == 0:
            return None
        worst = max(worst, max(gaps))
        spread += max(gaps) - min(gaps)
    return (worst, spread)


def build():
    seq, pool = [], games[:]
    random.shuffle(pool)
    while pool:
        cand = [g for g in pool if not seq or not set(g) & set(seq[-1])]
        if not cand:
            return None
        last = lambda t: max([i for i, x in enumerate(seq) if t in x], default=-5)
        cand.sort(key=lambda g: max(last(t) for t in g))
        g = cand[0] if random.random() < 0.7 else random.choice(cand)
        seq.append(g)
        pool.remove(g)
    return seq


best = None
for _ in range(iters):
    s = build()
    if s and (sc := score(s)) and (best is None or sc < best[0]):
        best = (sc, s)
if best is None:
    sys.exit("no valid order found; raise iters")

fmt = lambda i: f"{((start + i * slot) // 60 - 1) % 12 + 1}:{(start + i * slot) % 60:02d}"
seq = best[1]
for i, (a, b) in enumerate(seq):
    print(f"{i+1:>2} {fmt(i)}  {a} vs {b}")
for t in range(1, n + 1):
    idx = [i for i, g in enumerate(seq) if t in g]
    gaps = [(b - a - 1) * slot for a, b in zip(idx, idx[1:])]
    print(t, [fmt(i) for i in idx], "gaps", gaps, "avg", round(sum(gaps) / len(gaps)), "max", max(gaps))
