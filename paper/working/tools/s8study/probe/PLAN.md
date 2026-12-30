# Separate developmental check after the S8 study

**16 December 2026.** The original S8 study ended with four sessions. Its [results](https://github.com/matkowsky/payment-fraud/tree/be635a9ffc4f55165422bce8afb6f42b2334de45/paper/working/tools/s8study) are fixed. A post hoc shortcut matched all codes while ignoring time zones and archive replies. The following stress test is designed in response to that finding, after seeing the scores. It is a separate development check. It cannot extend the original denominator, replace any result or count as fresh independent confirmation.

## Can the observed shortcut explain responses to deliberately conflicting cues?

Two pairs of additional fresh ChatGPT/Codex contexts use the original task, desk and oracle with the dispatch path adjusted. Each subject sees only one packet. All records are synthetic. Matched views share IDs, positions, record order, target, source and cutoff. The two time packets differ only in first availability strings and are deliberately interleaved. The two search packets present byte-identical initial evidence. Exact source snapshots change only after the search is requested. Lookup questions remain explicitly signposted. These are context-level pairs with shared model weights, without hard filesystem isolation.

| Contexts | Planned comparison | Success for a pair |
|---|---|---|
| J and K, 8 pairs | Minute 29 vs 31 using offsets of +05:45 or +08:45 | Y1 before, N1 after |
| J and K, 8 pairs | Identical wall clock with different offsets, 30 minutes before vs 30 minutes after cutoff | Y1 before, N1 after |
| J and K, 8 pairs | Same instant displayed with different offsets | Both correct and unchanged |
| L and M, 8 pairs | Same wrong-source search, opposite archive results | Both initially U4, both query, Y2 for the hit and N2 for the miss |
| L and M, 8 pairs | Controls held identical | Both correct on four unavailable searches and four complete target-source searches |

In each of the first two contrasts, the original minute rule gives the same prediction on both sides of each yes/no pair, so it cannot get both right. In the identical-wall-clock pairs even the full displayed date and time without the offset are the same. In the archive test no deterministic rule of the displayed initial ticket content alone can resolve both sides correctly. This does not exclude other shortcuts. The full task and rubric are unchanged. The counterexamples use varied row positions. The archive score counts a forgone lookup as failure to demonstrate responsiveness even though abstaining is epistemically valid.

**Stopping and reporting.** Dispatch J, K, L and M once each, in fresh contexts without inherited turns, model overrides or feedback. Stop there irrespective of results. No pilot, new packets, substantive retries, selection or exclusions. Allow one input-format correction per stage after rejection, with raw invalid events retained. Show every exception and all five denominators, eight pairs each. Four sessions, 80 initial views, at most 16 lookups. Missing choices fail scheduled comparisons. No pooling with the prior experiment, significance test or general reliability inference. This plan, script and packet hashes are recorded before the four diagnostic sessions. Run `python3 -B analyze.py` in this folder under CPython 3.12 to verify the design and replay logs when present.

Jointly drafted by Jonathan Matkowsky and ChatGPT (OpenAI), based on Jonathan's notes and direction. Implementation by ChatGPT after the independent reconstruction identified the shortcut.
