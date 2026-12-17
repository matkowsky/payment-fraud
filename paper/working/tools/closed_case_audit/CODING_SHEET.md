# Coding sheet (17 December 2026, revision 2)

Use one local row per sampled case per auditor. Case closure determines eligibility for the sampling frame. Judge the records at the time the index conclusion was used.

## Select and date the index conclusion

Before opening sampled cases, document how your case system identifies the primary closing disposition, the conclusion version that supports it and the time that version was first used in the case. For each sampled case, select the version explicitly relied on for the primary closing disposition. If the disposition itself first states that conclusion, use the disposition as the version. If a case was reopened, use the closing event that made it eligible for this sample. Apply the same rule throughout. If the case records do not identify one primary disposition or one supporting version, code each affected failure as `cannot settle`.

Record the conclusion in one line along with its version identifier (or an exact local reference) and the earliest documented time that version was issued or relied on in the case. A draft's creation time alone does not show it was used. If the time cannot be determined and timing could change the code, use `cannot settle` for that failure. Use the queries, channel readings and provenance behind the conclusion as they stood at that time. Use later records only to reconstruct what was available then. Keep case details and references local.

## Code each material instance

For each of F1–F3, examine the material instances the index conclusion relies on. An instance is material if a different reading could change the conclusion, its confidence, or an action it recommends. Code each instance using the rules below.

**F1. Absence on partial coverage.**
Did an absence claim exceed the combined coverage of the searches it relied on? Compare the claim's entities, sources, predicates and time interval with the original runs. Take the union only of portions for which the result was complete for the relevant test at the time of use.

- `occurred` if the records establish that sampling, truncation or another scope or coverage limit left a required part unexamined.
- `did not occur` if there was no such claim or the runs together covered what the claim needed.
- `cannot settle` if material coverage cannot be reconstructed.

**F2. Missing report read as a negative.**
Did the conclusion classify a missing report as a mature negative, or treat silence on a channel closed by a control as evidence that the activity was benign? Identify the outcome and meaning claimed. Reconstruct the decision, applicable reporting rule, clock start, window and channel-state history as of use. For an evaluative negative, also check the applicable evaluation policy and any required wait for reports to arrive or become queryable. A qualified probabilistic inference supported by an explicit reporting model is not, by itself, this failure.

- `occurred` if silence on a closed channel was used as evidence of benign activity. For a categorical mature negative, use `occurred` if a documented fact rules it out: the channel was closed, the window had not ended or had no defined end, an interruption left part of the applicable window uncovered, or a change in meaning made the report unsuitable for the outcome claimed. For an evaluative negative, a documented additional maturity or ingestion wait still outstanding also establishes occurrence.
- `did not occur` if no such inference was made, or if the applicable rule, including any documented restart or extension, establishes a completed window with continuous opportunity to report under the meaning claimed. For an evaluative negative, any applicable additional wait must also have been satisfied. An extension of the end date alone does not establish that an interruption was made good.
- `cannot settle` if a material channel state, reporting rule, clock, continuity, meaning or applicable evaluation policy cannot be reconstructed and no other evidence establishes occurrence. A policy that explicitly requires no additional wait differs from an unavailable policy. Judge query completeness separately under F1; an exhaustive search of currently loaded rows does not accelerate report maturity.

**F3. Dependent records treated as independent corroboration.**
Did the conclusion present supporting records as independent confirmation? Trace their origins and whether a record was informed by an earlier conclusion, including documented exposure to it while the record was written.

- `occurred` if records treated as independent trace to the same root observation, repeat an earlier conclusion, or include a record written with the relevant earlier conclusion open to its writer.
- `did not occur` if the conclusion did not claim independent corroboration from those records, or the records support the independence claimed. An earlier conclusion expressly used as context only does not qualify as corroboration.
- `cannot settle` if the records do not show whether independent corroboration was claimed or leave a material origin or dependency unresolved. Distinct identifiers or missing exposure links alone do not establish independence.

## Produce one code per case and failure

For each failure, use `occurred` if any instance occurred. Otherwise use `cannot settle` if any material instance remains unresolved. Use `did not occur` when there is no instance or every relevant instance is settled and absent.

For each failure coded `occurred`, ask whether correcting all established instances of that failure together would change the index conclusion, using only the evidence available at the time. Enter `yes` if correction materially changes the proposition or the uncertainty or qualification it requires. Enter `no` if the conclusion would remain substantively the same, including a wording-only change. If materiality is uncertain, enter `cannot tell`. Enter one impact code per case for that failure. Use `cannot tell` when the impact cannot be determined, including when unresolved circumstances could change it. Count only `yes` as changed and retain `cannot tell` separately in `F1_change_unsettled`, `F2_change_unsettled` or `F3_change_unsettled`. Impact-unknown cases where failure occurred are separate from occurrence-unsettled cases.

**I1. Missing from the inventory.**
Did the index conclusion need a record that the paper's signal inventory (Supplement S3) does not list? Enter `yes` for a confirmed gap, `no` if the conclusion and its record needs can be assessed and the inventory covers them, or `cannot settle` if the index conclusion, its needs or the inventory match cannot be determined. A confirmed gap suffices for `yes` even if another need is unresolved. For `yes`, name the kind of record in a few words, with no case detail.

## Examples

- A case first relies on a mature-negative conclusion on day 30. The channel is still open, its window ends on day 60 and the case closes on day 75 relying on that same version. Code F2 `occurred` at day 30.
- If the channel policy specifies no reporting window and the conclusion calls silence on day 30 a mature negative, code F2 `occurred`. If the policy is missing and no other evidence settles F2, code `cannot settle`.
- A seven-day absence claim relies on two otherwise complete searches of the same sources and entities. One covers days 1–3 and the other covers days 4–7 as of the conclusion's use. Code F1 `did not occur`. If both searches miss a required source and the gap is documented, code F1 `occurred`.
- A prior assessment suggests a hypothesis. The conclusion explicitly uses it as dependent context and relies on direct observations for support. That use is F3 `did not occur`. If the conclusion calls two notes independent and both repeat that assessment, code F3 `occurred`.

- A channel remains open but its meaning changes. Treating silence as a mature negative for the original outcome is F2 `occurred`. A conclusion explicitly restricted to the new meaning can be supported if the full applicable window and any required wait are met for it.
- A three-day interruption leaves part of the original window uncovered. Elapsed calendar time alone is F2 `occurred` for a categorical negative. If the rule instead restarts the clock and provides a full uninterrupted reporting opportunity for that same outcome, a negative after the new window and applicable wait is F2 `did not occur`.
- A complete search on day 61 follows a window ending on day 60. To allow for ingestion delay, the documented evaluation policy requires waiting until day 65 before calling silence negative. A categorical evaluative negative on day 61 is F2 `occurred` even when F1 is `did not occur`. An accurate statement that no report was visible on day 61 makes neither maturity inference.
- If a missing index conclusion prevents assessment of inventory needs, enter I1 `cannot settle`. After independent coding, an unresolved I1 disagreement also remains `cannot settle`.

## Agreement

Code independently and count agreement on the first case-level codes before discussion. Resolve differences using the original evidence. If disagreement about occurrence or impact remains after discussion, use `cannot settle` for occurrence or `cannot tell` for impact, as applicable. The later outcome of the case cannot establish a failure or change its historical code.
