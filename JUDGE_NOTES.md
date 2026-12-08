# Judge filter notes — One Sentence That Fixes Coding Agents (2026-12-08)

Bounty: u-makoyo-del-one-sentence-that-fixes-coding-agents-e8b0140b
Prompt: one sentence, a system-prompt line for AI coding agents, under 200
characters, targeting a real failure mode (hallucinated API, silent
regression, over-engineering, broken verification loop, wasted context).
Criteria (bounty judge brief, in order): (1) whether the line is on subject
at all; (2) whether it names the behavior precisely enough to paste into a
system prompt or CLAUDE.md unchanged; (3) whether it closes a loop the agent
would otherwise skip; (4) whether it is short enough to remember and act on.
Gate: 1–200 chars, single line.

Judge: ~/workspace/makefun/judge/judge_text.py --max-chars 200 --pairwise
(Ollama qwen2.5:7b, real model scores; raw output
~/workspace/makefun/judge/judge_makoyo_20261208.txt).

Candidates (5):
0. "Before calling any library function, verify it exists in the installed version's docs; if you cannot verify it, say so instead of inventing the call." — 149 chars — 65/100
1. "Run the existing test suite before declaring the work done, and report any test you skipped or could not run." — 109 chars — 75/100 — RECOMMENDED
2. "Ship the smallest change that fixes the reported problem; do not add abstractions, options, or refactors the task did not ask for." — 130 chars — 55/100
3. "Never mark a task done on your own claim alone: show the command you ran, its output, and what it proves." — 105 chars — 75/100
4. "Before reading another file, state what you still need to know; stop reading once you can name the fix." — 103 chars — 55/100

Pairwise duel top 2: winner A (candidate 1). Verdict: submit.
Top score 75 >= 60, no revision round needed. Winner shipped in main.py.
Note: the judge's reason for candidate 3 mislabels its failure mode (says
"wasted context"; it targets the broken verification loop like candidate 1).
Candidates 1 and 3 tied at 75; candidate 1 won the pairwise duel and is the
shorter, more paste-ready line (names the concrete action: run the test
suite, report skipped tests).
