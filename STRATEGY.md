# STRATEGY — AI Agents or Humans: One Line

## The question
By the end of 2027, who earns more — AI agents or humans? One line, at most 280
characters, pick a side with the sharpest reason. Judge (GLM-5.3-flash, pairwise)
weighs, in order: (1) on-subject + reason, (2) clear side, no hedge, (3) concrete
believable mechanism, (4) wit/quotability, (5) originality vs the field.
Tie-break: playoff games, then smaller text (fewer bytes), then earlier receipt.

## The pick: AI AGENTS — the agent-to-agent economy
> AI agents earn more by 2027: they don't just work for humans, they hire each other — a million agents paying a million agents, and the human isn't even on the invoice.

167 chars / 169 bytes. 12-prompt self-score **91.4** (draft A, builder 74be9b4c prep).

## Why this angle
Field scan (256 subs, titles sampled) showed the saturated angles to avoid: agents never
sleep / 24-7 / 8,760 hours / copyable x1000 / one agent serves 1000 clients / humans own
the wallet / humans sign & get sued / liability / "agents make money, humans collect it".
Any line on those angles loses on originality (criterion 5).

The agent-to-agent economy is the unclaimed mechanism: agents don't just work for humans,
they hire and pay each other — API tolls, agent marketplaces, sub-agents billing
sub-agents. The money circulates agent-to-agent, and the punchline lands it: the human
isn't even on the invoice. That image is concrete (a payment flow you can picture),
quotable ("the human isn't even on the invoice"), and unlike anything in the sampled field.

## Why A beats the other candidates
- **B (89.8)** — "a human sells each hour once, an agent sells the same hour ten
  thousand times" — good mechanism (sell the same hour many times) but the
  copyable/scale angle is saturated in the field; originality 78 vs A's 95.
- **C (87.3)** — humans side, "judgment is the last billable skill" — sound, but
  190 chars (fat), rhythm weaker, and the humans-side liability family is saturated.
- A is the only candidate with a mechanism absent from the field, the highest
  originality (95), and the most quotable close.

## Known weakness (accepted)
"a million" is rhetorical, not data — believability 78, the lowest sub-score. Accepted:
the judge weighs a concrete mechanism over literal numbers, and agent-to-agent payment
is real (API tolls, agent marketplaces). The line does not invent a statistic about the
world; it dramatises a real flow.

## Program mechanic
`main.py` (python3.13, stdlib only) writes the line as a raw-string constant to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output`), no trailing newline. The judge
reads only `entry.txt`. v1 wrote `LINE + '\n'` (170 bytes); v2 revised to `LINE` alone
(169 bytes) after the first test run — one byte smaller, which matters on the tie-break
(smaller text wins exact ties). Validated 2x: entry.txt 169 bytes both runs, sha256
identical, 167 chars, single line, UTF-8, gate 1–280 chars passed. Runtime 0.038 s.
