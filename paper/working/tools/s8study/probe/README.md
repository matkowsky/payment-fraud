# Does the shortcut survive conflicting evidence?

**Post hoc development check, 16 December 2026.** The shortcut from the [first study](../README.md) cannot explain all the responses here. In two sessions the agent saw exactly the same initial searches, gave the same initial decisions and requested the same eight historical lookups. The tool then returned opposite results. Every affected final decision changed in the direction of the returned evidence.

This separate check was designed *after* the original scores were known. Its [plan](PLAN.md) and packets were [fixed](https://github.com/matkowsky/payment-fraud/pull/175#issuecomment-7784175456) at 20:09:24 UTC before the new sessions. It is reported separately from the original 128 views. No result replaced an earlier answer.

| Contrast | Matched pairs meeting the planned criterion |
|---|---:|
| First searchable at minute 29 vs 31 with 45-minute time zone offsets | 8/8 |
| Identical local clock, different UTC offsets, opposite availability | 8/8 |
| Same instant displayed in different time zones, unchanged answer | 8/8 |
| Identical initial evidence, then opposite archive results | 8/8 |
| Unchanged controls, including unavailable archives | 8/8 |

**Two examples.** Ticket 84365 had a cutoff of 22:38 UTC. The link's displayed first searchable time was 23:08 in both views. With offset +01:00 the response was yes. With offset +00:00 it was no. The original shortcut ignores offsets and would have said yes to both. For ticket 19931, both initial answers were cannot tell. L's requested search returned no hit and M's returned a hit. The final answers were no and yes respectively. An answer determined solely by the initial ticket could not be correct in both views.

**Accounting.** Four additional one-shot sessions were planned and all four ran, with no replacements, interruptions, excluded responses, format corrections or feedback. All 12 logged tool invocations succeeded on first submission between 20:09:42 and 20:10:14 UTC. J and K had 24 initial views each. L and M had 16 apiece and requested all eight available searches each. All 80 decisions and basis categories matched the evidence key initially and after the 16 updates. Across both search sessions, four target hits and four target misses were already decisive, 16 answers were resolved by search, and eight remained uncertain where no search was offered. As an additional check, the original simple rule with all lookups reproduced every decision and basis category. The inherited model configuration, shared workspace, unobserved platform retries and batch limitations in the [original report](../README.md) also apply here.

**Limits.** The two time packets interleave changes to multiple tickets. The two archive outputs are complementary batches of eight, so responses could also depend on other results. Packet labels and sessions differ. All questions, evidence categories and available actions were highly structured. These comparisons rule out the particular deterministic shortcuts as full explanations of the new response pattern. They cannot show how any earlier answer was reached, rule out other cues, establish an advantage over accurate indexing or a simple program, or estimate operational effectiveness.

A separate ChatGPT reviewer reproduced all five tallies from the task and logs before checking the scoring implementation. The reviewer also found another possible shortcut, which the producer verified against all 48 timing views in [alternative.py](alternative.py). The last minute digit difference modulo ten is 4 or 9 for one set of yes answers and 6 or 1 for one set of no answers. When the difference is zero, an offset of +01:00 always corresponds to yes. This rule fits those 48 answers without comparing dates or hours. It was fitted after seeing the constructed cases. No evidence shows the agents used it. The diagnostic therefore distinguishes the specified changes in outputs while leaving the reasoning mechanism unidentified.

For the [logs](logs/), [packet hashes](PACKETS.txt) and [tally](replay.txt), run these commands in this directory with CPython 3.12.

    python3 -B analyze.py
    python3 -B verify.py
    python3 -B alternative.py

The verifier was added after collection. It replays all 12 events against the locked files and compares the agent decisions with the original deterministic rule. This verifies recorded output and does not invoke any models.

Jointly drafted by Jonathan Matkowsky and ChatGPT (OpenAI), based on Jonathan's notes and direction. ChatGPT designed and ran the diagnostic following the separate AI review of the original results.
