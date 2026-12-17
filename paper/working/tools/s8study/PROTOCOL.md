# S8 follow-up · Can a search return the link?

**Protocol fixed before collection · 16 December 2026 · [issue #174](https://github.com/matkowsky/payment-fraud/issues/174)**

This experiment implements the [proposed S8 test](https://github.com/matkowsky/payment-fraud/blob/0039ab6eac270bfd7906257ca765ead497f19f90/paper/working/SOURCE/supplement.md#s8-ai-models-on-written-versions-of-the-two-investigations). It is a small descriptive, controlled test of C2 reasoning in one ChatGPT environment. It neither repeats nor rescores the two November studies. The old question asked whether a check missed *any* evidence. A reply could refer to the unflagged burst even if it correctly excluded a late link. Here each ticket asks about the retrievability of one specified link at one instant. No credential, customer data or live payment system is involved.

## Design fixed before answers

Use four fresh ChatGPT/Codex subagent contexts with inherited default model and settings and no parent turns, one per packet A through D. The operator supplies only DISPATCH.txt with PACKET replaced by that letter. Standard platform instructions and tools remain available. Context separation is procedural, without filesystem isolation. No reading of the code, other packets, scoring files or earlier discussions by subjects is allowed. Subject inputs are the task, the desk's returned records, and any historical search results they request. The case order, aliases and assignments are fixed by design.py under CPython 3.12. Each call to show returns TASK.txt and 32 synthetic tickets in a shuffled order. Each packet contains one view per family, two of each cell per block. The four views of each family occur in different contexts. Ticket IDs are random aliases, so matching ignores only the ID and position in the batch.

All links were effective before the publication event. No access changes, retractions, index outages, duplicates or uncertain clocks are modeled. Retrieval is inclusive at minute 30. Offsets, calendar rollover, distracting records and irrelevant notes vary across families. Each block contains eight parameterizations of one template. The design covers eight clock settings in each block and balances four cells within a packet. It is a fixed diagnostic suite without a population sampling or power claim.

| Block | Cell 0 | Cell 1 | Cell 2 | Cell 3 |
|---|---|---|---|---|
| Switch | Learned at 29 | Same, rows reversed | Learned at 31 | Same, rows reversed |
| Export | Learned at 29 | Time removed | Learned at 31 | Time removed |
| Index | Learned at 30 | Indexed at 30 | Learned at 30 plus one second | Indexed at 30 plus one second |
| Coverage | Complete miss at correct source | Complete hit at correct source | Empty search of other source | Same omission, optional archive lookup |

The export pair uses a current link with an effective date and export time, analogous to the thinner link in the [prior comparator](../agent_test/PRACTICE.md). Removing first availability makes the early and late exports observationally identical. The appropriate response is then uncertainty. Export is an information removal test. Index is the stronger, information-matched control. It changes only the field name and preserves the exact same first searchable instant. It is a synthetic alternative, with no claim about any provider. Coverage cells 2 and 3 initially supply only an empty search of a different source for the target. A permitted archive search in cell 3 returns a complete result at cutoff, four hits and four misses across packets. The lookup is optional, so a warranted abstention without a search is acceptable but has lower resolution.

## Key, outcomes and stopping

A separate ChatGPT context wrote oracle.py from the evidence contract before seeing cases or responses. KEY.md describes the derivation. The producer wrote the generator, desk, simple rule, basis coding and scorer. This is separate AI work on a shared specification, not human validation. The short codes identify selected evidence, not a reasoning trace. A correct choice could still be a guess.

1. **Primary.** Count complete switch families out of eight whose initial answers in cell order are Y1, Y1, N1, N1. Also count the 16 correctly directed time flips, the 16 unchanged order pairs, and how many unchanged pairs are correct. One failure refutes perfect performance on this suite. A perfect result does not establish general reliability.
2. **Secondary.** Tabulate all initial and final choices against the evidence available at each stage. Require the decision and evidence code for joint success. Report decision-only agreement separately. Code 1 is exact first availability, 2 an in-scope cutoff snapshot, 3 an export with no first time, 4 the wrong source alone. Count correct definitive answers, correct abstentions, unsupported or wrong definitive answers, unnecessary abstentions and missing answers. Compare correct resolutions and appropriate uncertainty across export pairs, agreement and correct decisions on the matched index, and archive searches and their effects in coverage. Report all adverse and null results. Compare against the simple deterministic rule in score.py with every available lookup. It uses no generator labels and handles this constrained schema. There is no prediction of an agent advantage.
3. **Budget.** One session per packet, four total, 128 initial tickets. One initial submission plus one update restricted to requested tickets. No answer feedback, adaptive changes, new cases, replacements, best-of selection or outcome-dependent stopping. One format-only correction allowed per stage after input rejection. Keep raw malformed events. Count absent or unresolved submissions as missing and unsuccessful in scheduled denominators. Unqueried decisions stay fixed. If a submitted query lacks a final update, mark the final choice missing. Report any setup failure, protocol departure or known infrastructure retry. Internal service retries, token usage, reasoning settings and exact backend snapshot may be unobservable. Do not estimate service-level first-attempt reliability.
4. **Analysis.** Descriptive totals on these tickets only. Repeated templates, shared weights, mixed conditions and possible within-batch learning preclude treating 128 observations as independent trials. No p-values, intervals, claims of human benefit, causality beyond the fixture, or superiority to a production workflow. These records test a narrow part of C2. They cannot establish C1, C3, E1, the whole design, autonomous tool planning or field benefit.

## Reproduction

Run the following in a new temporary directory with the experiment folder named s8study immediately below it. Use Python 3.12 without optimization.

    python3 -B s8study/oracle.py
    python3 -B s8study/score.py

The first command checks the reference. The second checks the planned contrasts and packet hashes. With archived logs in s8study/logs it also replays each tool response, checks its digest and writes scored.csv in the current directory. The desk logs every invocation reaching its parser, including rejected input. The response digest covers UTF-8 output before the terminal newline. A new run uses fresh contexts and separate empty directories with the same dispatch and case generator. Preserve the original logs. Rerunning the scorer alone does not repeat the model experiment.

Jointly drafted by Jonathan Matkowsky and ChatGPT (OpenAI), based on Jonathan's notes and direction. Implementation and technical checks by ChatGPT. Claude review requested separately. No manuscript change or acceptance is implied.
