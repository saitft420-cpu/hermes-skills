#!/usr/bin/env python3
"""Script-craft checker: the 19 pass/fail rules for a short vertical explainer reel
(skill explainer-reel-script-craft) on a structured script file (JSON).

  python3 check_script.py <script.json>                                   # pre-voice: timing estimated
  python3 check_script.py <script.json> --timeline <tl.json> --captions <captions.json>   # real take

A script ships only when BOTH runs pass. Pre-voice, rule 15 (captions) is n/a and not
counted; on the real take it needs the caption build (kit/captions/captions.json).

Pre-voice timing uses the AI voice calibration (edge-tts Andrew -8%, measured on
the Ep 1 and Ep 2 takes): 2.71 words/s of speech, 0.32 s between lines, and a
comma/colon/full stop inside a line adds nothing (the takes show no extra time).
Writes <script>.md (voice lines + fact table) next to the JSON for the quote
check and the AI-writing lint. Exit 1 on any FAIL.
"""
import json
import re
import subprocess
import sys
from pathlib import Path

WPS = 2.71          # AI voice, words/s of speech. Takes so far: Ep 1 2.81, Ep 2 2.71, Ep 2 craft 2.99.
                    # Kept at the slowest so estimates err late (the safe side for timing gates).
GAP = 0.32          # silence between lines
CTA = re.compile(r"\b(comment|subscribe|follow|like and|let me know|tell me|share this|link in bio|what's your|what is your)\b", re.I)
NUMWORD = r"(?:\d[\d,.]*|zero|one|two|three|four|five|six|seven|eight|nine|ten|eleven|twelve|fifteen|twenty|thirty|forty|fifty|sixty|seventy|eighty|ninety|hundred|thousand|million|billion)"
RANGE = re.compile(rf"\b{NUMWORD}(?:\s*(?:to|-|–)\s*){NUMWORD}\b", re.I)
NUM = re.compile(rf"\b{NUMWORD}\b", re.I)
STOP = {"a", "an", "the", "of", "by", "to", "in", "on", "and", "is", "it", "if", "you", "what", "happens", "be", "your"}
SLOP = Path("/home/ceekaycabz/Projects/sai-pms/scripts/ai_slop_lint.py")


def words(s):
    return re.findall(r"[A-Za-z0-9'’]+", s)


def sentences(s):
    return [x for x in re.split(r"(?<=[.!?])\s+", s.strip()) if x]


def count_numbers(sent):
    s = RANGE.sub(" N ", sent)          # "thirty to forty" is one number
    s = re.sub(r"\bone (?=(expert|day|morning|of)\b)", " ", s, flags=re.I)  # "one expert" is not a number
    return len(NUM.findall(s)) + s.count(" N ")


def estimate(beats):
    t, out = 0.0, []
    for b in beats:
        sents, lines = sentences(b["voice"]), []
        st = t
        for s in sents:
            d = len(words(s)) / WPS
            lines.append({"text": s, "start": round(st, 2), "end": round(st + d, 2)})
            st += d
        out.append({"start": round(t, 2), "end": round(st, 2), "sentences": lines, "pauses": [0.0]})
        t = st + GAP
    return out, round(t - GAP, 2)


def measured(beats, tl_path):
    tl = json.load(open(tl_path))
    lines = [l for s in tl["scenes"] for l in s["lines"]]
    assert len(lines) == len(beats), f"timeline has {len(lines)} lines, script {len(beats)} beats"
    out = []
    for b, l in zip(beats, lines):
        ws, sl, i = l["words"], [], 0
        for s in sentences(b["voice"]):
            n = len(words(s))
            seg = ws[i:i + n]
            sl.append({"text": s, "start": seg[0]["start"], "end": seg[-1]["end"]})
            i += n
        pauses = [round(c["start"] - a["end"], 3) for a, c in zip(ws, ws[1:])]
        out.append({"start": l["start"], "end": l["end"], "sentences": sl, "pauses": pauses or [0.0]})
    return out, tl.get("spoken_end", out[-1]["end"]), tl.get("duration")


def fact_md(spec, path):
    rows = {}
    for line in Path(spec["fact_table_from"]).read_text(encoding="utf-8").splitlines():
        m = re.match(r"\|\s*(\d+)\s*\|", line)
        if m and line.count("|") >= 5:
            rows[int(m.group(1))] = line
    for r in spec.get("extra_fact_rows", []):
        m = re.match(r"\|\s*(\d+)", r)
        if m:
            rows[int(m.group(1))] = r
    used = sorted({f for b in spec["beats"] for f in b.get("facts", [])})
    missing = [u for u in used if u not in rows]
    md = [f"# {spec['episode']}", "", "## Voice", ""] + [b["voice"] for b in spec["beats"]]
    md += ["", "## Fact-check table", "", "| # | Claim | Quote | Source |", "|---|---|---|---|"]
    md += [rows[u] for u in used if u in rows]
    Path(path).write_text("\n".join(md) + "\n", encoding="utf-8")
    return missing


def main():
    sp = Path(sys.argv[1]).resolve()
    spec = json.load(open(sp))
    beats = spec["beats"]
    tlp = sys.argv[sys.argv.index("--timeline") + 1] if "--timeline" in sys.argv else None
    if tlp:
        tm, spoken_end, duration = measured(beats, tlp)
        mode = f"real take ({Path(tlp).name})"
    else:
        tm, spoken_end = estimate(beats)
        duration = spoken_end + 0.3
        mode = f"pre-voice estimate ({WPS} w/s, {GAP} s gaps)"
    types = [b["type"] for b in beats]
    first = lambda t: next((i for i, x in enumerate(types) if x == t), None)
    R = []

    def rule(n, name, ok, detail):
        R.append((n, name, "PASS" if ok else "FAIL", detail))

    # 1 first spoken word
    rule(1, "first word <= 0.3 s", tm[0]["start"] <= 0.3, f"{tm[0]['start']:.2f} s")
    # 2 opening line
    op = tm[0]["sentences"][0] if beats[0]["type"] == "premise" else None
    ow = len(words(op["text"])) if op else 99
    rule(2, "opening: 1 sentence <= 12 words, ends <= 3.0 s", bool(op) and len(tm[0]["sentences"]) == 1 and ow <= 12 and op["end"] <= 3.0,
         f"{len(tm[0]['sentences'])} sentence(s), {ow} words, ends {op['end'] if op else '-'} s")
    # 3 title
    title = spec.get("title", "")
    key = {w.lower().strip("'’") for w in words(title)} - STOP
    okey = {w.lower().strip("'’") for w in words(beats[0]["voice"])} - STOP
    shared = key & okey
    rule(3, "title from frame 0, <= 8 words, shares a key word", bool(title) and len(words(title)) <= 8 and bool(shared),
         f"'{title}' ({len(words(title))} words), shared: {sorted(shared) or 'none'}")
    # 4 chip
    chips = spec.get("chip")
    nchips = 0 if not chips else (len(chips) if isinstance(chips, list) else 1)
    rule(4, "fact chips <= 1", nchips <= 1, f"{nchips}")
    # 5 answer, 6 turn
    a, tr = first("answer"), first("turn")
    rule(5, "first answer starts <= 5.0 s", a is not None and tm[a]["start"] <= 5.0, f"{tm[a]['start'] if a is not None else 'none'} s")
    rule(6, "'But' turn starts <= 7.0 s", tr is not None and tm[tr]["start"] <= 7.0 and beats[tr]["voice"].lower().startswith("but"),
         f"{tm[tr]['start'] if tr is not None else 'none'} s" + ("" if tr is None or beats[tr]["voice"].lower().startswith("but") else ", does not start with 'But'"))
    # 7 8 9 structure
    ns = types.count("step")
    lo, hi = spec.get("steps_range", [2, 3])   # a longer cut (Sai's call, e.g. Ep 2 v6) widens the range in the spec
    rule(7, f"{lo}-{hi} labelled steps", lo <= ns <= hi and all(b.get("label") for b in beats if b["type"] == "step"), f"{ns} steps")
    rule(8, "exactly 1 proof / comparison", types.count("proof") == 1, f"{types.count('proof')}")
    tk = first("takeaway")
    rule(9, "sourced takeaway line", tk is not None and bool(beats[tk].get("facts")), "present" if tk is not None else "missing")
    rule(10, "answer linked to the opening's promise", a is not None and beats[a].get("answers_hook") is True, "answers_hook" if a is not None and beats[a].get("answers_hook") else "no link")
    # 11 CTA
    hits = [b["voice"] for b in beats if CTA.search(b["voice"]) or b["type"] == "cta"]
    rule(11, "no spoken call to action", not hits, "; ".join(hits) or "none")
    # 12 13 sentences
    sents = [s["text"] for b in tm for s in b["sentences"]]
    longest = max(sents, key=lambda s: len(words(s)))
    rule(12, "longest sentence <= 25 words", len(words(longest)) <= 25, f"{len(words(longest))} words")
    over = [s for s in sents if count_numbers(s) > 1]
    rule(13, "<= 1 number per sentence", not over, "; ".join(over) or "ok")
    # 14 pauses
    mp = max(max(b["pauses"]) for b in tm)
    rule(14, "longest pause inside the speech <= 0.7 s", mp <= 0.7, f"{mp:.2f} s" + ("" if tlp else " (estimate: inside lines only)"))
    # 15 captions: real caption build only (pre-voice there are no captions yet)
    capp = sys.argv[sys.argv.index("--captions") + 1] if "--captions" in sys.argv else None
    if not tlp:
        R.append((15, "captions 1-5 words, <= 2 lines", "n/a", "pre-voice: no caption build yet"))
    elif not capp:
        rule(15, "captions 1-5 words, <= 2 lines", False, "real-take run needs --captions <captions.json>")
    else:
        ch = json.load(open(capp)).get("chunks", [])
        bad = [c.get("text", "?") for c in ch if not (1 <= len(c.get("words", [])) <= 5) or c.get("lines", 1) > 2]
        rule(15, "captions 1-5 words, <= 2 lines", bool(ch) and not bad, f"{len(ch)} chunks" + (f", bad: {bad[:3]}" if bad else ""))
    # 16 quotes, 17 lint
    md = sp.with_suffix(".md")
    missing = fact_md(spec, md)
    cq = subprocess.run([sys.executable, str(Path(spec["fact_table_from"]).with_name("check_quotes.py")), str(md)], capture_output=True, text=True)
    rule(16, "every fact quote matches its source", cq.returncode == 0 and not missing, (cq.stdout.strip().splitlines() or ["?"])[-1] + (f"; missing rows {missing}" if missing else ""))
    vf = sp.with_suffix(".voice.md")
    vf.write_text("\n\n".join(b["voice"] for b in beats) + "\n", encoding="utf-8")
    sl = subprocess.run([sys.executable, str(SLOP), str(vf)], capture_output=True, text=True)
    t1 = re.search(r"(\d+) tier1", sl.stdout)
    rule(17, "AI-writing check: no tier-1 phrases", t1 is not None and t1.group(1) == "0", (sl.stdout.strip().splitlines() or ["?"])[-1].split(":", 1)[-1].strip()[:90])
    # 18 pace
    sp_words = sum(len(words(b["voice"])) for b in beats)
    sp_time = sum(s["end"] - s["start"] for b in tm for s in b["sentences"])
    wps = sp_words / sp_time if sp_time else 0
    rule(18, "pace 2.5-3.4 words/s of speech", 2.5 <= wps <= 3.4, f"{wps:.2f} w/s")
    # 19 ending: loop (default) or a next-episode tease (spec "ending": "tease", Sai's call on Ep 2 v6)
    last = beats[-1]
    tail = (duration - spoken_end) if duration else None
    if spec.get("ending") == "tease":
        one = len(sentences(last["voice"])) == 1
        rule(19, "tease: last line marked, 1 sentence starting 'Next', video ends <= 3.0 s after", last["type"] == "tease" and one
             and last["voice"].startswith("Next") and (tail is None or tail <= 3.0),
             f"type={last['type']}, sentences={len(sentences(last['voice']))}" + (f", tail={tail:.2f} s" if tail is not None else ""))
    else:
        ends_open = not re.search(r"[.!?]\s*$", last["voice"]) or re.search(r"\b(so|because|which|and)\W*$", last["voice"], re.I)
        rule(19, "loop: last line marked, ends open, video ends <= 0.5 s after", last["type"] == "loop" and bool(ends_open) and (tail is None or tail <= 0.5),
             f"type={last['type']}, ends open={bool(ends_open)}, tail={tail:.2f} s" if tail is not None else f"type={last['type']}")

    print(f"{spec['episode']}\nmode: {mode}\nwords: {sp_words}, speech ends {spoken_end:.2f} s\n")
    R.sort(key=lambda r: r[0])
    for n, name, st, d in R:
        print(f"{st:<4}  {n:>2}. {name}: {d}")
    nf = sum(1 for r in R if r[2] == "FAIL")
    na = sum(1 for r in R if r[2] == "n/a")
    print(f"\n{len(R) - nf - na}/{len(R) - na} pass" + (f", {nf} FAIL" if nf else "") + (f" ({na} n/a)" if na else ""))
    json.dump([dict(zip(["n", "rule", "status", "detail"], r)) for r in R], open(sp.with_suffix(".result.json"), "w"), indent=1)
    print("\nTimeline:")
    for b, t in zip(beats, tm):
        print(f"  {t['start']:6.2f}-{t['end']:6.2f}  {b['type']:<9} {b['voice']}")
    return 1 if nf else 0


if __name__ == "__main__":
    sys.exit(main())
