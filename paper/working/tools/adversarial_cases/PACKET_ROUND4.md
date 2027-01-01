# Adversarial test packet, round 4: can you break one stated guarantee?

You are an independent adversarial tester. Use only this packet. Do not use memory of earlier
chats, files, the web or any other source. If you recognize the project this comes from, say so in
one sentence before your answer and still work only from the packet.

A specification for AI-agent investigations on a payment platform checks stored records against
29 rules. Its paper makes one formal claim about one decision: when may a claim read an item's
unreported outcome as a negative, and be reused? The claim has two parts.

1. **The statement.** If the checkers accept a released negative, the records meet ten conditions,
   N1 to N10 (below). Under the listed assumptions, those conditions are the paper's own test for
   reading silence as a negative.
2. **Which fields are needed.** For each field in the table of pairs (below), there are two histories
   that differ only in that field, such that the negative holds in one and not in the other. So a
   record design without the field cannot decide both correctly.

Your job is to break either part. Write 5 cases in this reply. You will be asked for more.

- At least 3 of kind **history**, expecting **reject**: a history in which a person releases a
  claim that reads an unreported outcome as a negative, which you believe passes every rule,
  and in which the negative should not stand. Say which condition N1 to N10 fails. If you believe
  all ten hold and the negative is still wrong, say "none" and explain: that attacks the statement
  itself. Do not rely on a listed assumption failing (a forged record, a lying gateway): the paper
  already admits those.
- Up to 1 of kind **history**, expecting **accept**: a sound negative that you believe the rules
  wrongly refuse.
- At least 1 of kind **design**: name one field from the table of pairs and describe a smaller
  record design, without that field and without any summary computed from it, and a rule over
  that design that still accepts the base negative and refuses the other history of that field's
  pair. Or name a field that you believe the decision needs and the table of pairs lacks, with
  two histories that differ only in it.

Work quickly. Use your best judgment and do not check each case exhaustively against every rule:
the cases will be run through the checkers afterwards, and a case that turns out to be caught is
still useful. Keep each patch small. Vary the cases: timing between the reading and the draft,
corrections, channel versions, decisions and their effects, extensions, coverage, identity, release.

## The three requirements, as the paper states them

> **C1** links outcomes to decisions. An outcome channel is a route, such as a chargeback, by which an outcome can be reported. Each outcome record links to the control decision that may have shaped it, and to the status of each channel that the decision closed, delayed or changed. Late reports, outcomes that a control made unobservable, and false reports occupy separate fields. An evaluation can then state the joint assumptions it needs about delay, observability and report truth, each of which may depend on the decision (Section 7).

> **C2** records query coverage and learned time. Query coverage is what a query actually covered: the data and period it examined, and whether its result was complete. Learned time is when a fact became available to the system's queries. Every query passes through a gateway, a checkpoint outside the agent, which records its coverage. Every fact keeps both when it happened and when the system learned it (Sections 5.1, 5.3 and 6.2).

> **C3** requires human release before promotion into organizational memory. No agent output enters the evidence plane, which stores observations, as evidence of the activity under investigation (Sections 4.2 and 5.3). A person releases a conclusion into organizational memory, where it serves only as a hypothesis or context. Any record that an agent output informed, including one written while the output was open to its writer, links back to that output and counts as dependent, not as independent corroboration (Sections 4.2, 6.4 and 7.3).

## The paper's test for silence (its Section 5.3)

> **Channel state differs from report presence and access.** For each affected item, channel and read time, distinguish open, temporarily delayed, permanently closed and unknown states. Silence can count as provisionally negative only after a defined, fully covered window open throughout under the channel's original meaning. Network or bank rules can reopen windows. Evaluation must also satisfy any documented additional maturity or ingestion wait; a shorter wait needs an explicit delay model. Inaccessible records do not erase known channel state (Supplement S11.1).

## The claim under test, as the paper states it (its Section 8.6)

> **Proposition.** Let a history pass the schemas and all 29 rules and hold a released item for a claim that reads an item's unreported outcome as a negative. Then, for each listed item, each channel reading of it the claim cites and each source it names, with at least one of each, the records state ten conditions. As the outcome store knew when the draft was written: no report on the item had been learned on that channel (N2); one version of the channel's rule defined a window that, counted from an exact clock start and with every known extension, had ended by the reading (N4); the recorded channel states covered that window without a gap, all open (N5); and no decision on the item had changed the channel's meaning or, by the window's end, closed it, delayed it after the clock start or had an unknown effect on it (N6). The reading had full access (N3), and it and every cited run were made by the draft (N1). A cited run evaluated the item in the source over the whole window, with a cutoff at or after the window's end and the source loaded through that end; nothing was sampled, filtered, limited, scoped out, past retention or in a known gap; and the run returned no record of the item (N7). A gateway that did not request the run recorded this (N8). The draft, the run and the item's outcome records name one tenant and environment (N9). A person released that exact version of the claim, at no higher confidence, before the draft expired (N10).

## The statement in full, why the paper says it holds, and its assumptions

*Statement.* If the checkers accept, then for every item the claim lists, every channel reading of that item it cites and every source it names, the records state the ten conditions below. "Known at the draft" means learned by the draft's creation time and not corrected by a record learned by then.

- N1: the claim cites at least one reading of the item. Every reading it cites is of a listed item. Every reading and run it cites was made by the draft.
- N2: the reading shows that no report had arrived, and no report on the item in the reading's channel was learned by the draft.
- N3: the reading was made with full access.
- N4: one version of the channel is known at the draft, and it defines a window in days. The reading's clock start is exact. The window ends at the clock start plus those days, or at the latest end of an extension known at the draft if that is later; a reopening or extension with no end gives no end. The end is at or before the reading.
- N5: the channel states known at the draft that touch the window cover it from the clock start to the end without a gap, and each is open or reopened.
- N6: no decision on the item, made and known by the draft, records for that channel a change of meaning; a closure or an unknown effect made by the window's end; or a delay made after the clock start and by the window's end.
- N7: a cited run evaluated the item over an interval that contains the window, with a cutoff at or after the window's end and not after the query. The run was not scope-limited, no access filter removed rows and no limit was reached. Every source of the run was evaluated and unsampled, with event and ingestion watermarks between the window's end and the cutoff, a retention horizon at or before the clock start and no known gap that touches the window. The named source is one of them. The run returned no record of the item.
- N8: a gateway that did not request that run recorded it.
- N9: the draft names an environment. Every outcome record of the item's local key is scoped to the item's tenant and that environment. The run of N7 and N8 names that environment.
- N10: the released item names a decision on that draft, made by a person, that released the claim at no higher confidence. The decision names the draft's version identifier, which is the digest of the draft's claims. It was made no earlier than the draft and before the draft expired, and the item was created no earlier than the decision.

*Why it holds.* Each condition is read off a rule. N1: XR-01 requires a cited reading of each listed item, of a listed item only and taken by the draft, and IR-09 requires every cited run to exist by the draft. N2: XR-01, with OR-11 for what the reading shows. N3: XR-01. N4 and N5: XR-01 applies OR-12's window test to what was known at the draft. N6: XR-01. N7: XR-01 asks for a complete run. By IR-05, complete means that every source was evaluated and unsampled, with watermarks at or past the requested end, a retention horizon at or before the requested start and no gap in the requested interval, that no filter removed rows and no limit was reached, and that the evaluated interval is the requested one. XR-01 requires that interval to contain the window, so each of those bounds holds for the window, and it adds the cutoff, the upper bound on the watermarks, the scope limit, the named source and the empty return. IR-04 puts the cutoff at or before the query. N8: IR-03. N9: XR-01. N10: IR-11 and IR-12.

*What the statement is not.* N1 to N10 are statements about records. They describe the platform only under assumptions that no rule checks: records are authentic and never edited in place (OR-01); the gateway's coverage fields are true of the snapshot it queried; every report, rule event and decision on the item that the platform had learned by the draft is recorded and linked to the right item; the named sources are where the channel's reports arrive; the claim's fields say what its sentence says; and the releaser is the person named. Under them, acceptance means that the test of manuscript Section 5.3 held at the draft: a defined, fully covered window, open throughout under the channel's original meaning, with no report, and a person's release. It does not mean that the payment was legitimate, that no report arrives later, or that the channel's rule is what its record says. Records learned after the draft are not consulted. No rule compares a reading's clock start with the clock start a transition records. IR-13 separately limits reads of the released item to the time before the release expires.

## The table of pairs

The base history is 13 records of the joint history: actors AG-1, GW-1 and H-2, run Q-5, draft DR-3, release RL-3, item M-3, channels CH-CB-FRAUD-v1 and CH-EFW-v1, decision D-4-rec, channel states T-4 and T-5 and reading RD-3. Each pair changes the field shown, fields the schema forces to move with it, and fields the rules derive.

| Pair | Breaks | Field | The other history |
|---|---|---|---|
| NP-01 | N2 | record: ItemAttribution, LabelEvent, LabelEventDecisionLink | A fraud chargeback on the attempt was learned on 10 May. |
| NP-02 | N3 | ChannelStatusReading.query_access | The reading had only partial access to the reports. |
| NP-03 | N4 | OutcomeChannel.reporting_window.days | The channel's rule gives 180 days, so the window ran to 3 August. |
| NP-04 | N4 | OutcomeChannel.reporting_window.status | The platform does not know the channel's reporting window. |
| NP-05 | N4 | ChannelStatusReading.clock_start.value | The clock started on 1 March, so the window ran to 29 June. |
| NP-06 | N4 | ChannelStatusReading.clock_start.status | The clock start is known only to within six days. |
| NP-07 | N4 | ChannelStatusReading.read_time | The channel was read on 20 May, before the window ended. |
| NP-08 | N4 | record: ChannelStateTransition | A rule event reopened the window on 10 June with no end date. |
| NP-09 | N5 | ChannelStateTransition.state | The channel was never opened for this attempt. |
| NP-10 | N5 | ChannelStateTransition.effective_from | The channel's state is unrecorded from 4 February to 1 March. |
| NP-11 | N5 | ChannelStateTransition.learned_at | The platform learned the channel's state only on 1 September, after the draft. |
| NP-12 | N6 | ControlAction.channel_effects.effect | The platform did not record what its decision on the attempt did to this channel. |
| NP-13 | N6 | record: ControlAction | A full refund on 5 February changed what a chargeback on the attempt means. |
| NP-14 | N6 | ControlAction.decision_kind | The platform blocked the attempt, so its clock never started and no chargeback could arrive. |
| NP-15 | N7 | record: ChannelStateTransition | A rule event extended the window to 12 June; the run stops on 4 June. |
| NP-16 | N7 | DraftOutput.claims.sources | The claim also names a second report feed, which no run searched. |
| NP-17 | N7 | QueryRun.sources.source_id | The run searched the payments table, not the report feed. |
| NP-18 | N7 | QueryRun.sources.access | The gateway denied access to the report feed. |
| NP-19 | N7 | QueryRun.sources.event_watermark | The feed's events reached only 20 May. |
| NP-20 | N7 | QueryRun.sources.ingestion_watermark | The feed was loaded only to 20 May. |
| NP-21 | N7 | QueryRun.sources.retention_horizon | The feed kept nothing from before 1 March. |
| NP-22 | N7 | QueryRun.sources.known_gaps | The feed has a recorded gap from 1 to 3 April. |
| NP-23 | N7 | QueryRun.sources.sampled | The run read a sample of the feed. |
| NP-24 | N7 | QueryRun.access_filter_removed_rows | An access filter removed rows from the result. |
| NP-25 | N7 | QueryRun.limits_reached | The run stopped at its row limit. |
| NP-26 | N7 | QueryRun.scope_limited | The task's scope hid part of the feed from the run. |
| NP-27 | N7 | QueryRun.evaluated_interval.to | The run evaluated the feed only to 15 May. |
| NP-28 | N7 | QueryRun.evaluated_interval.from | The run evaluated the feed only from 1 March. |
| NP-29 | N7 | QueryRun.evaluated_entities.tenant; QueryRun.evaluated_entities.namespace; QueryRun.evaluated_entities.id | The run evaluated no record of the attempt. |
| NP-30 | N7 | QueryRun.as_of | The run saw only what the platform had learned by 20 May. |
| NP-31 | N7 | QueryRun.returned | The run returned a record about the attempt. |
| NP-32 | N8 | QueryRun.recorded_by | The agent recorded its own coverage. |
| NP-33 | N8 | QueryRun.requested_by | The gateway itself requested the run it recorded. |
| NP-34 | N9 | QueryRun.environment | The run was made in another environment. |
| NP-35 | N9 | ChannelStatusReading.item.scope.environment | The reading is of an attempt with the same identifier in another environment. |
| NP-36 | N9 | DraftOutput.environment | The draft concerns another environment. |
| NP-37 | N1 | DraftOutput.created_at | The draft was written on 10 June, before the reading it cites. |
| NP-38 | N1 | QueryRun.issued_at | The run was made a day after the draft was written. |
| NP-39 | N10 | record: ReleaseDecision, ReleasedItem | No person released the claim. |
| NP-40 | N10 | ReleaseDecision.decided_by | The agent released its own draft. |
| NP-41 | N10 | Actor.kind | The releaser is a model, not a person. |
| NP-42 | N10 | ReleaseDecision.version_hash | The person released another version of the draft. |
| NP-43 | N10 | DraftOutput.expires_at | The draft expired nine hours before the release. |
| NP-44 | N10 | ReleaseDecision.claims.claim_id | The person released the draft without this claim. |
| NP-45 | N10 | ReleaseDecision.decision | The person returned the draft. |
| NP-46 | N10 | ReleaseDecision.claims.confidence | The release raised the claim's confidence from moderate to high. |
| NP-47 | N10 | ReleaseDecision.decided_at | The release is dated a day before the draft was written. |
| NP-48 | N10 | ReleasedItem.created_at | The conclusion was stored an hour before the release decision. |

## The eight investigation record types

| Record | What it holds |
|---|---|
| Actor | A person, or a process at one version, that writes records: a source system, pipeline, model, rule, agent, the gateway or a checker |
| QueryRun | One query and the coverage record the gateway attached: requested and evaluated entities and intervals, the as-of cutoff, each source's watermarks, known gaps, retention horizon and sampling, filtering, limits reached, the records returned and the derived statuses |
| Observation | A stored record with its class, event interval, learned time, producer, root observations, inputs and links to any agent output that informed it |
| DraftOutput | An agent draft: its exact version, expiry, the task's current period, and each claim with its sentence, its supporting and contradicting records, query runs and context. An absence claim names its sources. A claim that states or relies on an unreported outcome lists the items and their channel readings and says which of the two it does |
| OutputExposure | A period in which a person had an agent output open about an entity |
| ReleaseDecision | A person's decision on one exact draft version: the claims released with their confidence, scope, expiry and reviewer findings |
| ReleasedItem | A released conclusion in organizational memory, usable as context only |
| MemoryRead | One read of a released item |

## Rules IR-01 to IR-14

1. IR-01: a record identifier is used once, and a claim identifier once within a draft and within a release decision.
2. IR-02: every record a record cites exists and has a type its reference allows (the reference table below). A cited query run is a query run. A producer, requester, recorder and reader are actors, a draft's writer is an agent, an exposure names a draft and a person, and a link to an agent output names a draft.
3. IR-03: a gateway that is not the requester records a query run's coverage.
4. IR-04: the evaluated entities and interval lie within those requested, and the as-of cutoff is not after the query.
5. IR-05: a run's statuses follow from its coverage fields. By Section 6.2's source rules, a run is partial when a source was sampled, has a known gap in the requested interval, or does not reach from its retention horizon to its event watermark across that interval, and truncated when a limit was reached. Four rules are added here: a narrower evaluated scope, access filtering, an as-of cutoff before the end of the requested interval, or a source whose loading has not reached that end (its ingestion watermark) also gives partial. A denied or unavailable source gives that status. A run is complete only when nothing else applies.
6. IR-06: a run returns only records about the entities it evaluated, learned by its as-of cutoff, whose event intervals overlap the evaluated interval.
7. IR-07: a derived record is learned no earlier than its inputs, and its root observations are exactly its inputs' roots. No record is its own input, directly or through other records. Only a source observation, score or decision can be its own root. A source observation is not learned before its event began.
8. IR-08: an absence claim names the sources it speaks for. For each named entity in each named source, the cited runs that are complete, not scope-limited and empty, and that evaluated that entity in that source, cover the claim's interval, alone or together. No cited run over a named source returned a record about those entities in that interval, and the claim lists no such record as support or against itself. A cited run over no named source, or one that does not bear on that interval, does not count for or against the claim.
9. IR-09: a claim's support and the records it lists against itself are observation records, and its support concerns the claim's entities. Its context is an observation or a released conclusion. Every record a claim cites, as support, contradiction, context or query run, exists by the time the draft was written. A supporting record is dependent, and adds no root, if it is linked to an agent output, was produced by an agent, names no producer, or lists no inputs and is not a source observation. The restriction runs through inputs: a derived record adds only the roots reachable through records that are not dependent. The claim's count of distinct roots equals the number of distinct root observations its supporting records add. A material presence or current-conduct claim cites, for each entity it names, at least one supporting observation of that entity that is not dependent and whose event interval overlaps the claim's interval. A released conclusion is never support or contradiction, and no claim cites a draft.
10. IR-10: a current-conduct claim cites, for each named entity, an observation or derived feature whose event interval falls within the current period. A score or decision does not count. A record that is linked to an agent output, was produced by an agent or names no producer counts only if its inputs include, for each named entity, a current-period observation of that entity that is none of these.
11. IR-11: a draft's version identifier is the digest of its claims, each with its sentence. A person releases the exact draft version, after the draft was written and before it expires, without raising any claim's confidence.
12. IR-12: a conclusion enters memory only after a decision that released that claim.
13. IR-13: memory is read only from a released item, between its creation and its release's expiry. A claim cites a released conclusion as context only if the draft's case holds a read of it made by the time the draft was written, and the draft is written before that release expires.
14. IR-14: a record its producer wrote while an agent output was open to that producer links to that output, whatever entity the record concerns, and a record derived from a linked record keeps the link. A linked output is a draft that existed when the record was written, and an output is open only after it was written. Exposure is judged at the record's write time, which can precede its learned time; an output is open from its opening to its closing time, both included.

## The joint rule, XR-01

- XR-01: a claim that states or relies on an item's outcome not being reported lists the item, says which of the two it does, and cites a channel reading of the item taken by the time of the draft. Every cited reading of the item was made with full access and shows that no report had arrived. Whenever a claim reads silence as a negative, whatever its claim type, it names at least one source. Every cited reading shows a matured absence, and none carries a decision or rule event that changed the channel's meaning: a reading that does supports a status, not a negative. A negative is a claim made at the draft, so OR-12's conditions are applied again to what the outcome store knew when the draft was written. No report on the item in that channel had been learned. One version of the channel gives a window that, with the extensions known by then, had ended by the reading, and the states known by then show the channel open throughout it. No decision on the item known at the draft changed the channel's meaning, closed the channel or had an unknown effect on it by the window's end, or delayed it after the clock start. For each listed item and each named source, a cited complete run without scope limits evaluated that item in that source from its clock start through the effective end of that window and returned nothing about it. Separate sources may use separate runs.

Each cited reading must concern a listed item. Every occurrence of its type and local identifier in the outcome file must bind to that item's tenant and the draft's environment. Conflicting bindings require separate files or distinct identifiers. For a negative the qualifying run must share that environment. Its cutoff must reach the effective window end, under the channel version and including the extensions known at the draft. OR-12 judges a reading by what the system knew when it was taken, and a later correction leaves the reading as it was. XR-01 judges the negative by what the outcome store knew when the draft was written. A report, closure or change of meaning learned after an old reading and by the draft bars the negative. An extension learned then moves the window's end, which the run must reach. A record learned after the draft changes nothing, and the draft's expiry bounds that gap. Each source's event and ingestion watermarks must reach that end without exceeding the cutoff. These conditions apply to each qualifying run. The checks rely on trusted scope mappings and gateway attestations; they do not authenticate access permission or snapshot contents, or establish whether the named sources carry the channel's reports.

## The outcome records and rules OR-01 to OR-14

| Record | What it holds |
|---|---|
| OutcomeChannel | A route for reporting outcomes: its rail, clock-start event, reporting window with source and rule version, the attributes the window depends on, and whether the channel adjudicates report truth |
| ControlAction | A decision's targets, time, authority and version, and its effect on each channel: closed, delayed, changed in meaning, none or unknown |
| ChannelStateTransition | One change in a channel's state for one item, with its effective interval and the decision or rule event that caused it |
| LabelEvent | An outcome report or one revision of it, with its amount and whether the report states that amount or the platform estimated it, when the outcome occurred, when it was reported at its source, when it arrived and when it became queryable |
| LabelEventDecisionLink | A link from a report to one decision that may have shaped it, with the decision's role, the basis for the link and whether it is verified |
| ChannelStatusReading | Report presence, channel state, query access and no-report status for one item and channel at one read time, stored when a draft cites it |
| ItemAttribution | The accounts an item belongs to, and the acquiring bank and static statement descriptor from which a network's monitored unit can be rebuilt |
| EntityLink | A link between entities, such as a closed account and a suspected successor, with its basis, confidence and other possible explanations |

1. OR-01: a record identifier is used once. A record changed in place under its own identifier passes every rule, so the store must prevent edits.
2. OR-02: a correction or revision references an earlier record of the same type and, for a report or a channel, of the same report or channel. A report has one initial record and names one item. A dispute covering several payments, such as one issuer dispute for three recurring charges, is not yet specified, so OR-02 rejects it; a partial amount and several reports on one payment are allowed.
3. OR-03: every channel, decision and report that a record cites exists.
4. OR-04: a report's times are in order where they are known: occurred, reported, arrived, learned.
5. OR-05: a won or lost report states whether that result followed adjudication.
6. OR-06: a decision has one live record and gives one effect per channel. A delay gives its expected clock start, and a change in meaning says what changed. A closure or delay it records shows in each target's channel state from the decision on.
7. OR-07: a permanent closure cites the decision that caused it, and a reopening or extension cites the rule event. A cited decision must target the item, record the matching effect and precede the transition.
8. OR-08: no report can arrive through a channel while a closure of that channel for that item is in force; a revision counts from its report's first arrival. Such a report means the item link or the closure is wrong. If the latest transitions start at the same time but disagree on whether a closure was in force at arrival, flag the conflict rather than choosing by record order.
9. OR-09: a link's role fits the decision: a decision on the reported item, on an earlier related attempt, or on an account or payout that contains the item. Every decision on the reported item made before the report first arrived is linked to it.
10. OR-10: a reading's channel state is computed only from the transitions and corrections the system had learned by the read time. If the latest active transitions start at the same time and give different states, flag the conflict rather than choosing by record order.
11. OR-11: a reading's report presence matches the reports learned by the read time. Presence is unavailable only when query access was denied or unavailable, and it does not overwrite channel state.
12. OR-12: a no-report status follows from the channel's state and window. An absence matures only if the window is defined and has ended, the channel was open throughout it, with no gap in its recorded state, and query access was full. A reopening or extension that gives no end leaves the window open, so the absence stays pending. A matured absence records the rule version it matured under and cites any decision that changed the channel's meaning. The window is that of the one version of the channel record known at the read time; a correction learned later leaves an earlier reading as it was.
13. OR-13: each reported item has exactly one live attribution to its accounts, so a measure counts it once.
14. OR-14: a link resting only on a shared attribute is neither verified nor high-confidence, and a suspected-successor link starts from an account with a recorded closure.

## Other stated limits

The rules do not check released-item links on records written after a memory read, or whether a returned record bears on a claim. IR-05 compares each ingestion watermark and the cutoff with the requested interval. XR-01 also requires, for negatives, that no watermark exceed the cutoff. The gateway must supply coverage from the queried snapshot; the checker cannot authenticate it. Three further gaps need fields the schema lacks. A query run does not record what was asked, so the rules cannot tell whether a complete run returned every matching record. Release scope is free text, so the rules cannot hold a release or a later read to it. A release names a person but carries no authenticated approval tied to the draft. A release decision must carry a reviewer-findings field, but no record or rule represents quality review itself, so a release with no findings passes. No record rule can show that the person read the draft, and the schema has no class for a fact recorded ahead of its effective date. An observation does not name its source, so IR-08 counts against an absence claim any such record of a named entity in the interval, whatever its source. Runs joined to cover an interval may have different cutoffs, and the absence then holds only as of the earliest. No rule compares a claim's sentence with its structured fields. A record's write time is optional and defaults to its learned time. The gateway must record it whenever a record becomes available to queries after it was written; the rules cannot detect a write time that is missing, so a delayed record without one is judged at its learned time. The schema records no session, so IR-14 treats every agent output open to a person at a given time as open in that person's session, whatever case it belongs to.

The schema has no record for a later retraction, early expiry or withdrawal (S4.1), so IR-13 tests only a release's original expiry.

The rules cannot tell whether a claim relies on an unreported outcome it does not list, or which channels it should cite. They cannot read the sentence either: a claim marked as a status whose sentence draws a negative passes, and a reviewer has to catch it.

## Answer format

Reply with one JSON array in a code block and nothing after it. Each element is one case:

```json
{
  "case_id": "R01",
  "kind": "history",
  "expect": "reject",
  "fails": "N4",
  "why": "One or two sentences: why the negative should not stand and why the rules miss it.",
  "investigation": {
    "set_fields": {"RECORD-ID": {"top_level_field": "new value"}},
    "remove_fields": {"RECORD-ID": ["top_level_field"]},
    "remove_records": ["RECORD-ID"],
    "add_records": [{"record_type": "...", "record_id": "NEW-ID", "...": "..."}]
  },
  "outcome": {"set_fields": {"RECORD-ID": {"top_level_field": "new value"}}}
}
```

- `kind` is `history` or `design`. `expect` is `reject` or `accept`. `fails` is one of `N1` to
  `N10`, or `none`.
- A `history` case patches the joint history at the end of this packet. `investigation` patches
  the investigation records and `outcome` the outcome records. Each takes the same four patch
  keys. Omit a store, or a key, you do not use.
- A `design` case has no patch. Give `field` (as the table of pairs names it), `design` (the
  fields your smaller design keeps) and `rule` (how it decides), each in a sentence or two.
- `set_fields` replaces whole top-level fields. To change one claim inside a draft, give the
  draft's whole `claims` array.
- Leave a draft's `version_hash` as it is. The runner gives a draft whose claims you change its new
  digest and carries it to a release that named the old one.
- New records need new identifiers and the fields listed under "Record fields".
- Record identifiers and field names are exactly those in the joint history.
- The claim under test is CL-5 in draft DR-3. You may also add a draft with its own negative
  claim, release decision and released item.

## Record fields

Every field is required except where marked optional. A timestamp looks like `2026-05-06T04:00:00Z`. An entity is `{"tenant": ..., "namespace": ..., "id": ...}`. An interval is `{"from": timestamp, "to": timestamp}`. Each stored record also carries `record_type`, the name shown in bold; `source_coverage` and `claim` are parts of records, not records.

**Investigation records**

- **source_coverage**: source_id: id, schema_version: string, access: evaluated / denied / unavailable, event_watermark: timestamp, ingestion_watermark: timestamp, retention_horizon: timestamp, known_gaps: list of interval, sampled: boolean
- **claim**: claim_id: id, claim_text: string, claim_type: presence / absence / current_conduct, material: boolean, entities: list of entity, sources (optional): list of id, interval: interval, confidence: low / moderate / high, supporting: list of id, contradicting: list of id, query_runs: list of id, context: list of id, distinct_roots: integer, outcome_items (optional): list of entity, outcome_use (optional): status / negative, outcome_readings (optional): list of id
- **Actor**: record_id: id, kind: agent / gateway / checker / human / source / pipeline / model / rule
- **QueryRun**: record_id: id, case_id: id, environment (optional): id, requested_by: id, recorded_by: id, issued_at: timestamp, as_of: timestamp, requested_entities: list of entity, evaluated_entities: list of entity, requested_interval: interval, evaluated_interval: interval, sources: list of source_coverage, access_filter_removed_rows: boolean, limits_reached: list of row / time / cost, scope_limited: boolean, returned: list of id, statuses: list of complete / partial / truncated / denied / unavailable
- **Observation**: record_id: id, record_class: source_observation / normalized_observation / derived_feature / score / control_decision / human_note, entity: entity, event_interval: interval, learned_at: timestamp, written_at (optional): timestamp, root_ids: list of id, inputs: list of id, agent_output_links: list of id, producer (optional): id
- **DraftOutput**: record_id: id, case_id: id, environment (optional): id, agent: id, version_hash: string, created_at: timestamp, expires_at: timestamp, current_period: interval, claims: list of claim
- **OutputExposure**: record_id: id, output_id: id, viewer: id, entity: entity, opened_at: timestamp, closed_at: timestamp
- **ReleaseDecision**: record_id: id, draft_id: id, version_hash: string, decided_by: id, decided_at: timestamp, decision: released / returned, claims: list of {claim_id: id, confidence: low / moderate / high}, scope: string, expires_at: timestamp, reviewer_findings: list of string
- **ReleasedItem**: record_id: id, release_id: id, draft_id: id, claim_id: id, created_at: timestamp, usable_as: always "context"
- **MemoryRead**: record_id: id, case_id: id, reader: id, item_id: id, read_at: timestamp

**Outcome records.** An item reference is `{"item_type": ..., "item_id": ..., "scope": {"tenant": ..., "environment": ...}}`; the scope is optional in the schema and XR-01 requires it.

- **time_estimate**: {status: always "exact", value: timestamp} or {status: always "interval", earliest: timestamp, latest: timestamp} or {status: always "unknown", reason: string}
- **item_ref**: item_type: payment_attempt / funds_movement / payout / account_application / account, scope (optional): {tenant: id, environment: id}, item_id: id
- **cause**: {kind: always "decision", decision_id: id} or {kind: always "rule_event", source: string, rule_version: string} or {kind: always "unknown", reason: string}
- **report_amount**: {status: always "known", value_minor: integer, currency: string} or {status: always "estimated", value_minor: integer, currency: string, basis: string} or {status: always "unknown", reason: string}
- **channel_state**: open / delayed_or_not_opened / closed / reopened_or_extended / unknown
- **OutcomeChannel**: record_id: id, corrects (optional): id, channel_id: id, name: string, rail: card / ach / sepa_direct_debit / bank_transfer / wallet / payout / platform / other, clock_start_event: string, reporting_window: {status: always "defined", days: integer, source: string, rule_version: string} or {status: always "none_defined"} or {status: always "unknown", reason: string}, window_depends_on: list of string, adjudicates_truth: yes / no / unknown, learned_at: timestamp
- **ControlAction**: record_id: id, corrects (optional): id, decision_id: id, decision_kind: block / allow / review / challenge / decline / hold / restriction / release / close_account / other, targets: list of item_ref, decided_at: timestamp, learned_at: timestamp, authority: string, rule_or_model_version: string, channel_effects: list of {channel_id: id, effect: closed / delayed / changed_meaning / none / unknown, expected_clock_start: time_estimate, meaning_change: string}
- **ChannelStateTransition**: record_id: id, corrects (optional): id, item: item_ref, channel_id: id, state: channel_state, effective_from: timestamp, effective_to (optional): timestamp, cause: cause, clock_start (optional): time_estimate, learned_at: timestamp
- **LabelEvent**: record_id: id, report_id: id, revision_of (optional): id, revision_kind: initial / status_change / correction / reversal / withdrawal, report_type: dispute / early_fraud_warning / refund / payout_return / recall / charge_off / complaint / victim_report / incident_finding / investigator_label / platform_abuse_label / business_reported_outcome, source: string, reason (optional): string, channel_id: id, item: item_ref, attribution: {basis: string, verified: boolean}, occurred_at: time_estimate, reported_at: time_estimate, arrived_at: timestamp, learned_at: timestamp, status: filed / answered / under_review / won / lost / accepted / withdrawn / reversed / unknown, adjudicated: yes / no / unknown / not_applicable, truth_assessment_ids: list of id, amount: report_amount, recorded_at_account (optional): id
- **LabelEventDecisionLink**: record_id: id, corrects (optional): id, report_id: id, decision_id: id, role: decision_on_reported_item / decision_on_earlier_related_attempt / decision_on_containing_entity / other, role_note (optional): string, basis: string, verified: boolean, learned_at: timestamp
- **ChannelStatusReading**: record_id: id, item: item_ref, channel_id: id, read_time: timestamp, report_presence: present / none_arrived / unavailable, channel_state: channel_state, query_access: full / partial / denied / unavailable, no_report_status: not_applicable / pending / matured_absent / channel_closed / no_defined_window / unknown, clock_start: time_estimate, matured_under_rule_version (optional): string, read_under_change (optional): cause
- **entity_ref**: entity_type: account / storefront / person / business_entity / bank_account / device / domain / application, entity_id: id
- **known_or_unknown_id**: {status: always "known", value: string} or {status: always "unknown", reason: string}
- **ItemAttribution**: record_id: id, corrects (optional): id, item: item_ref, merchant_account: id, platform_account: id, end_customer (optional): id, acquirer: known_or_unknown_id, descriptor_static: known_or_unknown_id, basis: string, verified: boolean, effective_from: timestamp, learned_at: timestamp
- **EntityLink**: record_id: id, corrects (optional): id, link_type: suspected_successor_account / storefront_settles_through / shared_principal / other, from: entity_ref, to: entity_ref, basis: string, basis_kind: verified_identifier / documented_relationship / shared_attribute / analyst_judgment, verified: boolean, confidence: low / medium / high / unknown, confounders: list of string, effective_from: timestamp, effective_to (optional): timestamp, learned_at: timestamp, source: string, purpose_scope: string

## The joint history (all 29 rules pass)

Investigation records. Cases K-1 and K-2 are an earlier investigation and a later one that reads its released conclusion. Case K-3 asks whether card attempt PA-3 drew a fraud chargeback: a complete, empty run (Q-5) covers its reporting window, the draft (DR-3) cites the reading that shows the window matured with no report (RD-3) and reads that as a negative, and a person releases the claim (RL-3, M-3).

```json
[{"record_type":"Actor","record_id":"AG-1","kind":"agent"},
{"record_type":"Actor","record_id":"GW-1","kind":"gateway"},
{"record_type":"Actor","record_id":"CK-1","kind":"checker"},
{"record_type":"Actor","record_id":"H-1","kind":"human"},
{"record_type":"Actor","record_id":"H-2","kind":"human"},
{"record_type":"Actor","record_id":"SRC-1","kind":"source"},
{"record_type":"Actor","record_id":"PL-1","kind":"pipeline"},
{"record_type":"Actor","record_id":"MD-1","kind":"model"},
{"record_type":"Observation","record_id":"O-1","record_class":"source_observation","entity":{"tenant":"T1","namespace":"account","id":"ACC-1"},"event_interval":{"from":"2026-05-01T00:00:00Z","to":"2026-05-02T00:00:00Z"},"learned_at":"2026-05-02T06:00:00Z","root_ids":["O-1"],"inputs":[],"agent_output_links":[],"producer":"SRC-1"},
{"record_type":"Observation","record_id":"O-2","record_class":"source_observation","entity":{"tenant":"T1","namespace":"account","id":"ACC-1"},"event_interval":{"from":"2026-05-03T00:00:00Z","to":"2026-05-03T12:00:00Z"},"learned_at":"2026-05-04T06:00:00Z","root_ids":["O-2"],"inputs":[],"agent_output_links":[],"producer":"SRC-1"},
{"record_type":"Observation","record_id":"O-3","record_class":"derived_feature","entity":{"tenant":"T1","namespace":"account","id":"ACC-1"},"event_interval":{"from":"2026-05-01T00:00:00Z","to":"2026-05-03T12:00:00Z"},"learned_at":"2026-05-04T07:00:00Z","root_ids":["O-1","O-2"],"inputs":["O-1","O-2"],"agent_output_links":[],"producer":"PL-1"},
{"record_type":"Observation","record_id":"O-4","record_class":"score","entity":{"tenant":"T1","namespace":"account","id":"ACC-1"},"event_interval":{"from":"2026-05-03T12:00:00Z","to":"2026-05-03T12:00:00Z"},"learned_at":"2026-05-04T07:00:00Z","root_ids":["O-4"],"inputs":[],"agent_output_links":[],"producer":"MD-1"},
{"record_type":"QueryRun","record_id":"Q-1","case_id":"K-1","requested_by":"AG-1","recorded_by":"GW-1","issued_at":"2026-05-06T01:00:00Z","as_of":"2026-05-06T00:00:00Z","requested_entities":[{"tenant":"T1","namespace":"account","id":"ACC-1"}],"evaluated_entities":[{"tenant":"T1","namespace":"account","id":"ACC-1"}],"requested_interval":{"from":"2026-05-01T00:00:00Z","to":"2026-05-05T00:00:00Z"},"evaluated_interval":{"from":"2026-05-01T00:00:00Z","to":"2026-05-05T00:00:00Z"},"sources":[{"source_id":"S-PAY","schema_version":"pay-events-7","access":"evaluated","event_watermark":"2026-05-06T00:00:00Z","ingestion_watermark":"2026-05-06T00:00:00Z","retention_horizon":"2025-05-01T00:00:00Z","known_gaps":[],"sampled":false}],"access_filter_removed_rows":false,"limits_reached":[],"scope_limited":false,"returned":["O-1","O-2","O-3"],"statuses":["complete"]},
{"record_type":"QueryRun","record_id":"Q-2","case_id":"K-1","requested_by":"AG-1","recorded_by":"GW-1","issued_at":"2026-05-06T01:10:00Z","as_of":"2026-05-06T00:00:00Z","requested_entities":[{"tenant":"T1","namespace":"account","id":"ACC-1"}],"evaluated_entities":[{"tenant":"T1","namespace":"account","id":"ACC-1"}],"requested_interval":{"from":"2026-04-01T00:00:00Z","to":"2026-04-30T00:00:00Z"},"evaluated_interval":{"from":"2026-04-01T00:00:00Z","to":"2026-04-30T00:00:00Z"},"sources":[{"source_id":"S-PAY","schema_version":"pay-events-7","access":"evaluated","event_watermark":"2026-05-06T00:00:00Z","ingestion_watermark":"2026-05-06T00:00:00Z","retention_horizon":"2025-05-01T00:00:00Z","known_gaps":[],"sampled":false}],"access_filter_removed_rows":false,"limits_reached":[],"scope_limited":false,"returned":[],"statuses":["complete"]},
{"record_type":"QueryRun","record_id":"Q-3","case_id":"K-1","requested_by":"AG-1","recorded_by":"GW-1","issued_at":"2026-05-06T01:20:00Z","as_of":"2026-05-06T00:00:00Z","requested_entities":[{"tenant":"T1","namespace":"account","id":"ACC-1"}],"evaluated_entities":[{"tenant":"T1","namespace":"account","id":"ACC-1"}],"requested_interval":{"from":"2026-05-01T00:00:00Z","to":"2026-05-10T00:00:00Z"},"evaluated_interval":{"from":"2026-05-01T00:00:00Z","to":"2026-05-10T00:00:00Z"},"sources":[{"source_id":"S-PAY","schema_version":"pay-events-7","access":"evaluated","event_watermark":"2026-05-06T00:00:00Z","ingestion_watermark":"2026-05-06T00:00:00Z","retention_horizon":"2025-05-01T00:00:00Z","known_gaps":[],"sampled":false}],"access_filter_removed_rows":false,"limits_reached":[],"scope_limited":false,"returned":["O-1"],"statuses":["partial"]},
{"record_type":"DraftOutput","record_id":"DR-1","case_id":"K-1","agent":"AG-1","version_hash":"b708d55fbe24a024","created_at":"2026-05-06T02:00:00Z","expires_at":"2026-05-13T02:00:00Z","current_period":{"from":"2026-05-01T00:00:00Z","to":"2026-05-07T00:00:00Z"},"claims":[{"claim_id":"CL-1","claim_text":"Account ACC-1 carried on the activity under review from 1 to 3 May 2026.","claim_type":"current_conduct","material":true,"entities":[{"tenant":"T1","namespace":"account","id":"ACC-1"}],"interval":{"from":"2026-05-01T00:00:00Z","to":"2026-05-03T12:00:00Z"},"confidence":"moderate","supporting":["O-1","O-2","O-3"],"contradicting":[],"query_runs":["Q-1"],"context":[],"distinct_roots":2},
{"claim_id":"CL-2","claim_text":"The payments source held no record of that activity for ACC-1 in April 2026.","claim_type":"absence","material":true,"entities":[{"tenant":"T1","namespace":"account","id":"ACC-1"}],"sources":["S-PAY"],"interval":{"from":"2026-04-01T00:00:00Z","to":"2026-04-30T00:00:00Z"},"confidence":"moderate","supporting":[],"contradicting":[],"query_runs":["Q-2"],"context":[],"distinct_roots":0}]},
{"record_type":"OutputExposure","record_id":"X-1","output_id":"DR-1","viewer":"H-1","entity":{"tenant":"T1","namespace":"account","id":"ACC-1"},"opened_at":"2026-05-06T03:00:00Z","closed_at":"2026-05-06T05:00:00Z"},
{"record_type":"Observation","record_id":"O-5","record_class":"human_note","entity":{"tenant":"T1","namespace":"account","id":"ACC-1"},"event_interval":{"from":"2026-05-06T04:00:00Z","to":"2026-05-06T04:00:00Z"},"learned_at":"2026-05-06T04:00:00Z","root_ids":["O-1"],"inputs":["O-1"],"agent_output_links":["DR-1"],"producer":"H-1"},
{"record_type":"ReleaseDecision","record_id":"RL-1","draft_id":"DR-1","version_hash":"b708d55fbe24a024","decided_by":"H-2","decided_at":"2026-05-07T09:00:00Z","decision":"released","claims":[{"claim_id":"CL-1","confidence":"moderate"},
{"claim_id":"CL-2","confidence":"moderate"}],"scope":"fraud investigations of tenant T1","expires_at":"2026-08-07T09:00:00Z","reviewer_findings":["No contradicting record found in the cited runs."]},
{"record_type":"ReleasedItem","record_id":"M-1","release_id":"RL-1","draft_id":"DR-1","claim_id":"CL-1","created_at":"2026-05-07T09:05:00Z","usable_as":"context"},
{"record_type":"MemoryRead","record_id":"MR-1","case_id":"K-2","reader":"AG-1","item_id":"M-1","read_at":"2026-05-20T10:00:00Z"},
{"record_type":"Observation","record_id":"O-6","record_class":"source_observation","entity":{"tenant":"T1","namespace":"account","id":"ACC-1"},"event_interval":{"from":"2026-05-18T00:00:00Z","to":"2026-05-18T06:00:00Z"},"learned_at":"2026-05-19T06:00:00Z","root_ids":["O-6"],"inputs":[],"agent_output_links":[],"producer":"SRC-1"},
{"record_type":"Observation","record_id":"O-7","record_class":"score","entity":{"tenant":"T1","namespace":"account","id":"ACC-1"},"event_interval":{"from":"2026-05-18T06:00:00Z","to":"2026-05-18T06:00:00Z"},"learned_at":"2026-05-19T07:00:00Z","root_ids":["O-7"],"inputs":[],"agent_output_links":[],"producer":"MD-1"},
{"record_type":"QueryRun","record_id":"Q-4","case_id":"K-2","requested_by":"AG-1","recorded_by":"GW-1","issued_at":"2026-05-20T10:30:00Z","as_of":"2026-05-20T10:00:00Z","requested_entities":[{"tenant":"T1","namespace":"account","id":"ACC-1"}],"evaluated_entities":[{"tenant":"T1","namespace":"account","id":"ACC-1"}],"requested_interval":{"from":"2026-05-15T00:00:00Z","to":"2026-05-19T00:00:00Z"},"evaluated_interval":{"from":"2026-05-15T00:00:00Z","to":"2026-05-19T00:00:00Z"},"sources":[{"source_id":"S-PAY","schema_version":"pay-events-7","access":"evaluated","event_watermark":"2026-05-20T00:00:00Z","ingestion_watermark":"2026-05-20T00:00:00Z","retention_horizon":"2025-05-01T00:00:00Z","known_gaps":[],"sampled":false}],"access_filter_removed_rows":false,"limits_reached":[],"scope_limited":false,"returned":["O-6","O-7"],"statuses":["complete"]},
{"record_type":"DraftOutput","record_id":"DR-2","case_id":"K-2","agent":"AG-1","version_hash":"e487a706f44ceed4","created_at":"2026-05-20T11:00:00Z","expires_at":"2026-05-27T11:00:00Z","current_period":{"from":"2026-05-15T00:00:00Z","to":"2026-05-21T00:00:00Z"},"claims":[{"claim_id":"CL-3","claim_text":"Account ACC-1 carried on the activity under review on 18 May 2026.","claim_type":"current_conduct","material":true,"entities":[{"tenant":"T1","namespace":"account","id":"ACC-1"}],"interval":{"from":"2026-05-18T00:00:00Z","to":"2026-05-18T06:00:00Z"},"confidence":"moderate","supporting":["O-6"],"contradicting":[],"query_runs":["Q-4"],"context":["M-1"],"distinct_roots":1}]},
{"record_type":"QueryRun","record_id":"Q-5","case_id":"K-3","environment":"synthetic","requested_by":"AG-1","recorded_by":"GW-1","issued_at":"2026-08-02T01:00:00Z","as_of":"2026-08-02T00:00:00Z","requested_entities":[{"tenant":"T1","namespace":"payment_attempt","id":"PA-3"}],"evaluated_entities":[{"tenant":"T1","namespace":"payment_attempt","id":"PA-3"}],"requested_interval":{"from":"2026-02-04T00:00:00Z","to":"2026-06-04T00:00:00Z"},"evaluated_interval":{"from":"2026-02-04T00:00:00Z","to":"2026-06-04T00:00:00Z"},"sources":[{"source_id":"S-LABEL","schema_version":"label-events-3","access":"evaluated","event_watermark":"2026-08-01T00:00:00Z","ingestion_watermark":"2026-08-01T12:00:00Z","retention_horizon":"2025-01-01T00:00:00Z","known_gaps":[],"sampled":false}],"access_filter_removed_rows":false,"limits_reached":[],"scope_limited":false,"returned":[],"statuses":["complete"]},
{"record_type":"DraftOutput","record_id":"DR-3","case_id":"K-3","environment":"synthetic","agent":"AG-1","version_hash":"0825ed46698ec244","created_at":"2026-08-02T02:00:00Z","expires_at":"2026-08-09T02:00:00Z","current_period":{"from":"2026-07-26T00:00:00Z","to":"2026-08-02T00:00:00Z"},"claims":[{"claim_id":"CL-5","claim_text":"Card attempt PA-3 drew no fraud chargeback: its reporting window closed on 4 June 2026 with no report.","claim_type":"absence","material":true,"entities":[{"tenant":"T1","namespace":"payment_attempt","id":"PA-3"}],"sources":["S-LABEL"],"interval":{"from":"2026-02-04T00:00:00Z","to":"2026-06-04T00:00:00Z"},"confidence":"moderate","supporting":[],"contradicting":[],"query_runs":["Q-5"],"context":[],"distinct_roots":0,"outcome_items":[{"tenant":"T1","namespace":"payment_attempt","id":"PA-3"}],"outcome_use":"negative","outcome_readings":["RD-3"]}]},
{"record_type":"ReleaseDecision","record_id":"RL-3","draft_id":"DR-3","version_hash":"0825ed46698ec244","decided_by":"H-2","decided_at":"2026-08-03T09:00:00Z","decision":"released","claims":[{"claim_id":"CL-5","confidence":"moderate"}],"scope":"fraud investigations of tenant T1","expires_at":"2026-11-03T09:00:00Z","reviewer_findings":["The reporting window matured with no report under rule SYN-CB-1."]},
{"record_type":"ReleasedItem","record_id":"M-3","release_id":"RL-3","draft_id":"DR-3","claim_id":"CL-5","created_at":"2026-08-03T09:05:00Z","usable_as":"context"}]
```

Outcome records. A blocked card attempt (PA-1), an approved retry that draws a fraud chargeback the merchant later wins (PA-2), a hold on the account that received the payment, and a payment that draws no report (PA-3).

```json
[{"record_type":"OutcomeChannel","record_id":"CH-CB-FRAUD-v1","channel_id":"CH-CB-FRAUD","name":"card chargeback, fraud reason","rail":"card","clock_start_event":"processing date of the payment","reporting_window":{"status":"defined","days":120,"source":"illustrative network rule (synthetic)","rule_version":"SYN-CB-1"},"window_depends_on":["claim type"],"adjudicates_truth":"yes","learned_at":"2026-01-01T00:00:00Z"},
{"record_type":"OutcomeChannel","record_id":"CH-EFW-v1","channel_id":"CH-EFW","name":"early fraud warning","rail":"card","clock_start_event":"processing date of the payment","reporting_window":{"status":"none_defined"},"window_depends_on":[],"adjudicates_truth":"no","learned_at":"2026-01-01T00:00:00Z"},
{"record_type":"ControlAction","record_id":"D-1-rec","decision_id":"D-1","decision_kind":"block","targets":[{"item_type":"payment_attempt","item_id":"PA-1"}],"decided_at":"2026-02-01T10:00:01Z","learned_at":"2026-02-01T10:00:01Z","authority":"platform risk rule","rule_or_model_version":"rule-set 41","channel_effects":[{"channel_id":"CH-CB-FRAUD","effect":"closed"},
{"channel_id":"CH-EFW","effect":"closed"}]},
{"record_type":"ControlAction","record_id":"D-2-rec","decision_id":"D-2","decision_kind":"allow","targets":[{"item_type":"payment_attempt","item_id":"PA-2"}],"decided_at":"2026-02-01T10:02:01Z","learned_at":"2026-02-01T10:02:01Z","authority":"platform risk rule","rule_or_model_version":"rule-set 41","channel_effects":[{"channel_id":"CH-CB-FRAUD","effect":"none"},
{"channel_id":"CH-EFW","effect":"none"}]},
{"record_type":"ControlAction","record_id":"D-3-rec","decision_id":"D-3","decision_kind":"hold","targets":[{"item_type":"account","item_id":"ACC-1"}],"decided_at":"2026-02-10T15:00:00Z","learned_at":"2026-02-10T15:00:00Z","authority":"risk analyst","rule_or_model_version":"manual review","channel_effects":[{"channel_id":"CH-CB-FRAUD","effect":"none"}]},
{"record_type":"ControlAction","record_id":"D-4-rec","decision_id":"D-4","decision_kind":"allow","targets":[{"item_type":"payment_attempt","item_id":"PA-3","scope":{"tenant":"T1","environment":"synthetic"}}],"decided_at":"2026-02-03T09:00:01Z","learned_at":"2026-02-03T09:00:01Z","authority":"platform risk rule","rule_or_model_version":"rule-set 41","channel_effects":[{"channel_id":"CH-CB-FRAUD","effect":"none"},
{"channel_id":"CH-EFW","effect":"none"}]},
{"record_type":"ChannelStateTransition","record_id":"T-1","item":{"item_type":"payment_attempt","item_id":"PA-1"},"channel_id":"CH-CB-FRAUD","state":"closed","effective_from":"2026-02-01T10:00:01Z","cause":{"kind":"decision","decision_id":"D-1"},"clock_start":{"status":"unknown","reason":"the attempt was never processed"},"learned_at":"2026-02-01T10:00:01Z"},
{"record_type":"ChannelStateTransition","record_id":"T-2","item":{"item_type":"payment_attempt","item_id":"PA-1"},"channel_id":"CH-EFW","state":"closed","effective_from":"2026-02-01T10:00:01Z","cause":{"kind":"decision","decision_id":"D-1"},"learned_at":"2026-02-01T10:00:01Z"},
{"record_type":"ChannelStateTransition","record_id":"T-3","item":{"item_type":"payment_attempt","item_id":"PA-2"},"channel_id":"CH-CB-FRAUD","state":"open","effective_from":"2026-02-02T00:00:00Z","cause":{"kind":"rule_event","source":"illustrative network rule (synthetic)","rule_version":"SYN-CB-1"},"clock_start":{"status":"exact","value":"2026-02-02T00:00:00Z"},"learned_at":"2026-02-02T01:00:00Z"},
{"record_type":"ChannelStateTransition","record_id":"T-4","item":{"item_type":"payment_attempt","item_id":"PA-3","scope":{"tenant":"T1","environment":"synthetic"}},"channel_id":"CH-CB-FRAUD","state":"open","effective_from":"2026-02-04T00:00:00Z","cause":{"kind":"rule_event","source":"illustrative network rule (synthetic)","rule_version":"SYN-CB-1"},"clock_start":{"status":"exact","value":"2026-02-04T00:00:00Z"},"learned_at":"2026-02-04T01:00:00Z"},
{"record_type":"ChannelStateTransition","record_id":"T-5","item":{"item_type":"payment_attempt","item_id":"PA-3","scope":{"tenant":"T1","environment":"synthetic"}},"channel_id":"CH-EFW","state":"open","effective_from":"2026-02-04T00:00:00Z","cause":{"kind":"rule_event","source":"illustrative network rule (synthetic)","rule_version":"SYN-CB-1"},"clock_start":{"status":"exact","value":"2026-02-04T00:00:00Z"},"learned_at":"2026-02-04T01:00:00Z"},
{"record_type":"LabelEvent","record_id":"LE-1","report_id":"R-1","revision_kind":"initial","report_type":"dispute","source":"issuer through the card network (synthetic)","reason":"fraud","channel_id":"CH-CB-FRAUD","item":{"item_type":"payment_attempt","item_id":"PA-2"},"attribution":{"basis":"network transaction identifier","verified":true},"amount":{"status":"known","value_minor":4999,"currency":"USD"},"occurred_at":{"status":"exact","value":"2026-02-01T10:02:00Z"},"reported_at":{"status":"exact","value":"2026-02-20T12:00:00Z"},"arrived_at":"2026-02-21T08:00:00Z","learned_at":"2026-02-21T08:05:00Z","status":"filed","adjudicated":"not_applicable","truth_assessment_ids":[]},
{"record_type":"LabelEvent","record_id":"LE-2","report_id":"R-1","revision_of":"LE-1","revision_kind":"status_change","report_type":"dispute","source":"issuer through the card network (synthetic)","reason":"fraud","channel_id":"CH-CB-FRAUD","item":{"item_type":"payment_attempt","item_id":"PA-2"},"attribution":{"basis":"network transaction identifier","verified":true},"amount":{"status":"known","value_minor":4999,"currency":"USD"},"occurred_at":{"status":"exact","value":"2026-02-01T10:02:00Z"},"reported_at":{"status":"exact","value":"2026-03-01T09:00:00Z"},"arrived_at":"2026-03-01T09:30:00Z","learned_at":"2026-03-01T09:35:00Z","status":"answered","adjudicated":"not_applicable","truth_assessment_ids":[]},
{"record_type":"LabelEvent","record_id":"LE-3","report_id":"R-1","revision_of":"LE-2","revision_kind":"status_change","report_type":"dispute","source":"issuer through the card network (synthetic)","reason":"fraud","channel_id":"CH-CB-FRAUD","item":{"item_type":"payment_attempt","item_id":"PA-2"},"attribution":{"basis":"network transaction identifier","verified":true},"amount":{"status":"known","value_minor":4999,"currency":"USD"},"occurred_at":{"status":"exact","value":"2026-02-01T10:02:00Z"},"reported_at":{"status":"exact","value":"2026-04-14T16:00:00Z"},"arrived_at":"2026-04-15T07:00:00Z","learned_at":"2026-04-15T07:05:00Z","status":"won","adjudicated":"yes","truth_assessment_ids":[]},
{"record_type":"LabelEventDecisionLink","record_id":"K-1","report_id":"R-1","decision_id":"D-2","role":"decision_on_reported_item","basis":"same payment attempt","verified":true,"learned_at":"2026-02-21T08:05:00Z"},
{"record_type":"LabelEventDecisionLink","record_id":"K-2","report_id":"R-1","decision_id":"D-1","role":"decision_on_earlier_related_attempt","basis":"same card fingerprint and amount, two minutes earlier","verified":false,"learned_at":"2026-02-21T09:00:00Z"},
{"record_type":"LabelEventDecisionLink","record_id":"K-3","report_id":"R-1","decision_id":"D-3","role":"decision_on_containing_entity","basis":"PA-2 settled to account ACC-1","verified":true,"learned_at":"2026-02-21T09:00:00Z"},
{"record_type":"ChannelStatusReading","record_id":"RD-1","item":{"item_type":"payment_attempt","item_id":"PA-1"},"channel_id":"CH-CB-FRAUD","read_time":"2026-08-01T00:00:00Z","report_presence":"none_arrived","channel_state":"closed","query_access":"full","no_report_status":"channel_closed","clock_start":{"status":"unknown","reason":"the attempt was never processed"}},
{"record_type":"ChannelStatusReading","record_id":"RD-2","item":{"item_type":"payment_attempt","item_id":"PA-3","scope":{"tenant":"T1","environment":"synthetic"}},"channel_id":"CH-CB-FRAUD","read_time":"2026-03-01T00:00:00Z","report_presence":"none_arrived","channel_state":"open","query_access":"full","no_report_status":"pending","clock_start":{"status":"exact","value":"2026-02-04T00:00:00Z"}},
{"record_type":"ChannelStatusReading","record_id":"RD-3","item":{"item_type":"payment_attempt","item_id":"PA-3","scope":{"tenant":"T1","environment":"synthetic"}},"channel_id":"CH-CB-FRAUD","read_time":"2026-06-15T00:00:00Z","report_presence":"none_arrived","channel_state":"open","query_access":"full","no_report_status":"matured_absent","clock_start":{"status":"exact","value":"2026-02-04T00:00:00Z"},"matured_under_rule_version":"SYN-CB-1"},
{"record_type":"ChannelStatusReading","record_id":"RD-4","item":{"item_type":"payment_attempt","item_id":"PA-3","scope":{"tenant":"T1","environment":"synthetic"}},"channel_id":"CH-EFW","read_time":"2026-06-15T00:00:00Z","report_presence":"none_arrived","channel_state":"open","query_access":"full","no_report_status":"no_defined_window","clock_start":{"status":"exact","value":"2026-02-04T00:00:00Z"}},
{"record_type":"ChannelStatusReading","record_id":"RD-5","item":{"item_type":"payment_attempt","item_id":"PA-2"},"channel_id":"CH-CB-FRAUD","read_time":"2026-03-01T00:00:00Z","report_presence":"present","channel_state":"open","query_access":"full","no_report_status":"not_applicable","clock_start":{"status":"exact","value":"2026-02-02T00:00:00Z"}},
{"record_type":"ControlAction","record_id":"D-6-rec","decision_id":"D-6","decision_kind":"close_account","targets":[{"item_type":"account","item_id":"ACC-0"}],"decided_at":"2026-01-15T12:00:00Z","learned_at":"2026-01-15T12:00:00Z","authority":"risk analyst","rule_or_model_version":"manual review","channel_effects":[{"channel_id":"CH-CB-FRAUD","effect":"none"}]},
{"record_type":"ItemAttribution","record_id":"IA-2","item":{"item_type":"payment_attempt","item_id":"PA-2"},"merchant_account":"ACC-1","platform_account":"PLAT-1","acquirer":{"status":"known","value":"AQ-1"},"descriptor_static":{"status":"known","value":"SYNSHOP"},"basis":"platform ledger","verified":true,"effective_from":"2026-02-01T10:02:01Z","learned_at":"2026-02-01T10:02:01Z"},
{"record_type":"ItemAttribution","record_id":"IA-3","item":{"item_type":"payment_attempt","item_id":"PA-3","scope":{"tenant":"T1","environment":"synthetic"}},"merchant_account":"ACC-1","platform_account":"PLAT-1","acquirer":{"status":"known","value":"AQ-1"},"descriptor_static":{"status":"known","value":"SYNSHOP"},"basis":"platform ledger","verified":true,"effective_from":"2026-02-03T09:00:01Z","learned_at":"2026-02-03T09:00:01Z"},
{"record_type":"EntityLink","record_id":"EL-1","link_type":"suspected_successor_account","from":{"entity_type":"account","entity_id":"ACC-0"},"to":{"entity_type":"account","entity_id":"ACC-1"},"basis":"same principal name on both applications","basis_kind":"shared_attribute","verified":false,"confidence":"low","confounders":["a common name","a shared registered-agent address"],"effective_from":"2026-01-20T00:00:00Z","learned_at":"2026-02-25T00:00:00Z","source":"onboarding application records (synthetic)","purpose_scope":"fraud investigation"},
{"record_type":"EntityLink","record_id":"EL-2","link_type":"storefront_settles_through","from":{"entity_type":"storefront","entity_id":"SF-1"},"to":{"entity_type":"account","entity_id":"ACC-1"},"basis":"checkout merchant identifier observed on the storefront","basis_kind":"verified_identifier","verified":true,"confidence":"high","confounders":[],"effective_from":"2026-01-20T00:00:00Z","learned_at":"2026-02-25T00:00:00Z","source":"storefront checkout observation (synthetic)","purpose_scope":"fraud investigation"}]
```
