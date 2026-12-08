#!/usr/bin/env python3
"""Spoken-word count and run time for a script file.

Counts only **Voice.** text between `## Script` and `## Claims`, per `## m:ss · beat`
section, and prints the running start time of each beat at the second rate given.

    python3 wordcount.py part-1.md            # rates 150 165 204
    python3 wordcount.py part-1.md 150 150 204 --retime   # also rewrite beat headings at 150 wpm
"""
import re, sys

args = [a for a in sys.argv[1:] if not a.startswith("--")]
path, rates = args[0], [int(x) for x in args[1:]] or [150, 165, 204]
retime = "--retime" in sys.argv
s = open(path, encoding="utf-8").read()
head, rest = s.split("## Script", 1)
body, tail = rest.split("## Claims", 1)
secs = re.split(r"\n## ", body)
fm = lambda x: f"{round(x) // 60}:{round(x) % 60:02d}"
pace = rates[1] if len(rates) > 1 else rates[0]   # the beat clock runs at the second rate given, or the only one
total, t, out = 0, 0.0, [secs[0]]
for sec in secs[1:]:
    n = len(" ".join(re.findall(r"\*\*Voice\.\*\*(.*?)(?=\*\*Screen\.\*\*)", sec, re.S)).split())
    title = sec.splitlines()[0].split(" · ", 1)[-1]
    print(f"{fm(t)}  {title:<40} {n:>4}")
    out.append(f"{fm(t)} · {title}" + sec[len(sec.splitlines()[0]):] if retime else sec)
    total += n
    t += n / pace * 60
print(f"total {total} words | " + " | ".join(f"{total / r:.2f} min @{r}" for r in rates))
if retime:
    open(path, "w", encoding="utf-8").write(head + "## Script" + "\n## ".join(out) + "## Claims" + tail)
    print("beat headings rewritten; update the segment table by hand")
