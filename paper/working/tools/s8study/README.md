# When could a search have returned the link?

**Controlled S8 follow-up · 16 December 2026 · [discussion #174](https://github.com/matkowsky/payment-fraud/issues/174)**

The same shared payout destination appeared in two histories. Its relationship to the accounts was effective before either check. In one history it first became searchable a minute before the check. In the other it became searchable a minute after. The agent responses distinguished those histories in both record orders in all eight matched sets. A conventional index recording the same fact also sufficed. A short deterministic rule matched every final response.

The useful result concerns **which evidence permits a decision**. Removing the first searchable time left 16 of 16 export views unresolved. Adding it allowed a correct yes or no in all 16 corresponding views. Both groups answered in line with the evidence. The difference was in what could be resolved, with no observed improvement in accuracy against the evidence available in each view.

## What happened

Four fresh ChatGPT/Codex contexts each received 32 synthetic tickets in one batch. Each ticket had a different alias. Every matched set put one view in each context. The agent chose a decision and one evidence category, locked them and could query an archive where enabled. All results below use every scheduled view. The key was written by a separate ChatGPT context from the evidence contract. The operator specified the basis categories and verified the answer letters against that key before execution.

| Test | Observed answers | Unit |
|---|---|---|
| Primary, time and order | 8/8 sets gave yes, yes, no, no with the expected evidence code | Four views per set |
| Change first availability from minute 29 to minute 31 | 16/16 changed from yes to no | Pairs within record order |
| Reverse the records | 16/16 agreed and were correct | Pairs within availability time |
| Remove the first searchable time | 16/16 changed from a correct definitive answer to warranted uncertainty | Export pairs |
| Preserve information under the name indexed_at | 16/16 matched the learned field and were correct, including eight exact cutoffs and eight one second late | Matched field pairs |
| At the target source | 8/8 complete misses gave no and 8/8 hits gave yes | Initial source controls |
| Search only another source | 16/16 initially answered cannot tell | Eight with and eight without lookup access |
| Offer an archive search | 8/8 requested it and correctly resolved the target, four yes and four no | Eight eligible tickets |

The time and order comparisons reuse the 32 primary views. They are not extra trials. For example, the first set has cutoff 21:00 UTC and target D15224. Tickets 2248 and 8199 show 20:59 as the target's first availability, while 4355 and 9642 show 21:01. Ticket 6760 illustrates the coverage test. An empty result for D61273 from other-links left the answer open. The requested wallet-links snapshot showed a hit at cutoff. Ticket 5815 followed the same path to a complete miss.

| Stage | Decision matches | Decision and selected basis match | Definitive | Warranted abstention | Wrong or unsupported definitive | Unnecessary abstention | Missing |
|---|---:|---:|---:|---:|---:|---:|---:|
| Before optional searches | 128/128 | 128/128 | 96 | 32 | 0 | 0 | 0 |
| After optional searches | 128/128 | 128/128 | 104 | 24 | 0 | 0 | 0 |

Each packet gave 12 yes, 12 no and eight cannot tell initially. Each made two searches, gaining one yes and one no, leaving six unresolved. The 24 remaining abstentions were the 16 exports with no first availability and eight wrong-source searches without archive access. The initial and final stages reuse the same tickets.

## What this establishes

The responses tracked first availability at a fixed cutoff, distinguished an irrelevant empty search from a covered miss and used additional evidence when supplied. These observations are compatible with a simple field comparison. For this task there was **no observed advantage** over a rule that compares instants, checks source and target, and requests every available archive search. The rule also supplied the predeclared evidence-category mapping, so agreement on that category is not an independent validation of the rule. The independent logical key checked the answer letters. The index control changes a field name only. It represents information equivalence, not a deployed alternative.

The inputs defined both timing labels explicitly, offered basis choices, guaranteed trustworthy persistent records and flagged archive access. Each permitted lookup already targeted the correct source and time. No free-form query construction, source discovery, actual clock uncertainty or corrupted evidence was tested. A matching basis code does not identify an internal reasoning process. A ceiling result on this narrow test does not settle the earlier question about *any* missed evidence, repair the old answer key, establish a preferred format or show a benefit to investigators. No practitioner, deployed system or external model vendor participated in this follow-up.

## A shortcut that reproduces every answer

A separate ChatGPT reviewer independently reconstructed the results from the raw logs and found a serious limit. After seeing the design and answers, a deliberately flawed [shortcut](shortcut.py) can reproduce **128/128 initial codes and 128/128 final codes**, even without using target IDs, dates, hours, time zone offsets or returned archive evidence. The target is always the non-note endpoint of the three rows. For timed links the seconds and last minute digit suffice here. In the eight optional lookups the initial row order predicts the outcome. Each packet also requested the miss before the hit.

The procedure fails if the same minute-29 instant in ticket 2248 is expressed at UTC+05:45 or if the initial records of 6760 are reversed while its archive hit stays fixed. Run `python3 -B shortcut.py` for these two code checks. No agent saw these counterexamples in the frozen experiment. This was a post hoc stress test of what the score can identify. It shows that the observed pattern alone cannot demonstrate time normalization, target discrimination or reliance on returned search results. It gives no evidence that the agents actually used this shortcut.

## Execution record and verification

- The [frozen commit](https://github.com/matkowsky/payment-fraud/commit/ead4c75146c3c05dd891014dd751f9c84a205d52) was [announced](https://github.com/matkowsky/payment-fraud/issues/174#issuecomment-7784029718) at 20:04:00 UTC. Desk events ran from 20:04:18 to 20:04:54 UTC. No subject pilot. Four planned sessions were dispatched and four completed. No extra, aborted, repeated, rejected or excluded sessions. All 12 desk invocations succeeded on their first logged submission. No format correction was used. All 128 initial responses and all eight requested updates were recorded. No outcome feedback, adaptive changes, or best-of selection. The eight evidence updates were planned choices within the original episodes.
- The four contexts used the inherited ChatGPT/Codex model with no model or reasoning override and no inherited conversation turns. The subject tool was a local Python 3.12.16 program. No separate vendor API calls were made by the operator. Backend snapshot, sampling configuration, service retries and token counts were not independently reported. No API-level first-attempt or repeated-run reliability estimate follows.
- The clock and order pairs span different contexts with different ticket IDs, batch positions and neighboring tickets. The four contexts share a model environment. Each packet mixes templates and may teach patterns. The 128 views therefore represent four sessions and 32 matched sets of four, with only eight sets in the primary test. The design does not estimate a population effect or an individual agent's repeated-response stability.
- The dispatch restricted subjects to the evidence tool. The workspace was shared and no sandbox independently enforced this restriction. The logs record desk commands and response digests, not a complete record of all possible system activity. The result is a controlled diagnostic under those limitations.
- See [protocol](PROTOCOL.md), [task](TASK.txt), [dispatch](DISPATCH.txt), [key](KEY.md), [raw decisions](logs/), [all scored tickets](scored.csv) and [replay](replay.txt). The separate archive verifier was added after collection. It changes no scoring rule.

From this directory run the following with CPython 3.12 and LF file endings.

    python3 -B oracle.py
    python3 -B verify_archive.py

The second command checks the frozen files, log sequence, response hashes and exact reconstructed outputs in a temporary directory. To inspect the source records without a new agent run, use the following read-only command, replacing A with B, C or D as needed.

    python3 -B -c "from desk import evidence; print(evidence('A'))"

A replay verifies the recorded study. Running the model again would be a separate study. The unchanged November instruments and results remain under [agent_test](../agent_test/).

Jointly drafted by Jonathan Matkowsky and ChatGPT (OpenAI), based on Jonathan's notes and direction. ChatGPT implemented the experiment and analyzed the results. A separate ChatGPT context derived the decision key. Another reconstructed all packet and response hashes, contrasts and scores independently and identified the shortcut. The producer reproduced the counterexample. These are AI-assisted research artifacts for review. No acceptance, human validation or publication is implied.
