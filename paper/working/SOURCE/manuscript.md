# Threat Analytics Across Payment Products: Evidence Requirements for Agent Investigations

Jonathan Matkowsky

New York, New York. Correspondence: Jonathan@matkowsky.com

29 November 2026 · Accepted working draft for version 1.1 · Not published · Not peer reviewed

## Abstract

Abuse of a payment platform can cross products and accounts, and the platform's own protective decisions change which outcomes can later be observed. A blocked payment cannot produce a chargeback; an incomplete search cannot establish absence; a reused conclusion cannot corroborate itself. This paper specifies the records an AI agent needs to investigate such cases under human authority, in three requirements. First, each outcome record links to the control decision that may have shaped it, with separate fields for reporting delay, outcomes the decision made unobservable, and false reports. Second, a gateway outside the agent records what each query covered, and every fact keeps when it happened and when the system learned it. Third, a person must release a conclusion before it enters organizational memory, where it serves only as a hypothesis or context.

Draft schemas, 29 cross-record rules and two reference checkers make the requirements testable, and three adversarial rounds tested the rules. Synthetic replays of two FTC complaints show what the records expose and miss, a model-coded count across 14 complaints shows how often each tactic is alleged, and three court records mark a limit. In two hypothetical investigations, AI models given written versions made more counted errors with records modeled on providers' documentation than with the specified records in 4 of 32 planned comparisons, and fewer in 2. The specification synthesizes established methods and recent agent-governance designs. The architecture has not been built, no private data were used, and no practitioner has reviewed it.

**Keywords:** payment fraud, abuse investigation, threat intelligence, selective labels, agent memory, provenance, human oversight

## 1. Introduction

An investigation asks whether a card payment attempt drew a fraud chargeback. An AI agent queries the platform's feed of outcome reports for the attempt's reporting window, 4 February to 4 June 2026. The query covers the whole window and returns nothing. The agent drafts the conclusion that no fraud chargeback arrived, citing the query and a reading of the chargeback channel that shows its window closed with no report. A person releases it into the platform's memory, where later investigations can read it. Table 1 removes one group of records at a time from this synthetic case.

**Table 1. One conclusion with each group of records removed.** Each row is a pair of synthetic histories that the remaining records cannot tell apart (Supplement S4.4): the first two on this claim, the third on an earlier conclusion in the same history.

| Records removed | What the rest appear to support | What the removed records can show |
|---|---|---|
| The control decision on the attempt and the state of its chargeback channel (C1) | No chargeback arrived, so the absence counts against fraud | The platform blocked the attempt, so no chargeback could arrive |
| The query's coverage (C2) | The query returned nothing, so no chargeback arrived by the end of the window | The report feed was loaded only to 20 May, so the query did not cover the end of the window |
| The release decision (C3) | The conclusion is in memory, so a later investigation may use it | No person released it, so it may not be reused |

Each possibility calls for a different conclusion and next step. The case rests on a short list of records: the control decision on the attempt, its chargeback channel's state and a dated reading of that channel (C1); the query run with its coverage (C2); and the draft, the release decision and the released item (C3). The inventory of 71 signals and the architecture of 24 responsibilities are reference material (Supplement S3 and S4).

Connecting more data is not enough: the connections must preserve what each record can establish. A payment log records activity. A risk score records a model's assessment. A control decision records what the platform allowed, blocked or restricted. An outcome label records a reported result, which may arrive late or be wrong. When these distinctions disappear, an investigation can mistake a decision for proof, an unobservable outcome for a benign one, or repeated analysis for corroboration.

Each failure has its own literature, and recent agent-memory and decision-record designs address two or three of them in part (Section 2). An investigation that spans payment products can meet all three failures in one case, so its records must keep all three visible together.

This paper specifies records for threat analytics: investigation that connects product activity to intelligence, proposed detections and control recommendations, then learns from later outcomes. The setting is a payment platform offering several products to businesses and their end customers. The investigator is an AI agent: software that uses a language model to choose queries and interpret their results. It works within human-assigned tasks and enforced access limits. It can investigate and recommend; authorized people or accountable operational systems decide what happens to accounts, payments and controls.

The design addresses three research questions:

**RQ1:** What records and analytical capabilities support investigation across payment products while preserving the meaning of observations and outcomes?

**RQ2:** How can an agent test explanations and prepare useful outputs while people retain review, release and operational authority?

**RQ3:** How can later outcomes and reusable lessons inform investigation without concealing the effects of controls or recycling conclusions as evidence?

The contribution is three requirements on the investigation's records:

**C1** links outcomes to decisions. An outcome channel is a route, such as a chargeback, by which an outcome can be reported. Each outcome record links to the control decision that may have shaped it, and to the status of each channel that the decision closed, delayed or changed. Late reports, outcomes that a control made unobservable, and false reports occupy separate fields. An evaluation can then state the joint assumptions it needs about delay, observability and report truth, each of which may depend on the decision (Section 7).

**C2** records query coverage and learned time. Query coverage is what a query actually covered: the data and period it examined, and whether its result was complete. Learned time is when a fact became available to the system's queries. Every query passes through a gateway, a checkpoint outside the agent, which records its coverage. Every fact keeps both when it happened and when the system learned it (Sections 5.1, 5.3 and 6.2).

**C3** requires human release before promotion into organizational memory. No agent output enters the evidence plane, which stores observations, as evidence of the activity under investigation (Sections 4.2 and 5.3); the agent's own outputs are recorded only as observations of what the agent did (Supplement S4.1). A person releases a conclusion into organizational memory, where it serves only as a hypothesis or context. Any record that an agent output informed links back to that output and counts as dependent, not as independent corroboration; a record written while an agent output is open to its writer counts as informed (Sections 4.2, 6.4 and 7.3).

The requirements work together. C1 identifies which outcomes the platform's decisions left observable. C2 establishes what an investigation examined and could have known. C3 prevents the resulting interpretation from returning as independent support for itself. A record can satisfy one requirement and still mislead an investigation through a failure of another (Section 8.3).

Draft schemas, 29 cross-record rules and two checkers make the requirements testable, and every rule has a failing case; three adversarial rounds tested the rules (Section 9.2; Supplement S4.4 and S12.1). Two hypothetical investigations show which conclusions survive when particular records are missing, replays of two FTC complaints on synthetic records show what the records expose and miss, and a count across 14 such complaints shows how often each tactic is alleged. Three court records describe most of those tactics and mark a limit (Section 8).

The intended readers design, audit or evaluate investigation systems. Stripe's public product pages and documentation supply an illustrative product scope, not a description of its internal systems. The paper reports no implementation of the architecture and no measurement on platform data; its only experiments use synthetic records, one simulation and written cases answered by AI models. Sections 2 and 3 give the prior work and the derivation, Sections 4 to 7 the design, Section 8 its application to cases and Section 9 its evaluation.

## 2. Relationship to prior work

The three requirements combine established ideas in a specific setting. This section names each requirement's closest precedents and what the specification adds. Supplement S9 and its Table S9.1 give the extended comparison; S1 gives source passages, publication status and a 50-source requirements matrix.

### 2.1 Decisions shape the outcomes used to judge them

When a decision determines which cases receive outcome labels, evaluation faces the selective labels problem [@Lakkaraju2017Selective; @Kilbertus2020Fair]. Counterfactual analysis of logged decisions is most direct when the decisions were randomized with known probabilities. Each logged sample is then reweighted to reflect its probability under another decision rule, so that average outcomes under that rule can be estimated [@Bottou2013Counterfactual]. All these methods require assumptions about which comparisons the data support [@HernanRobins2020].

Payment research addresses delayed, missing and false fraud reports, and how alert-driven review biases training data [@Cao2019TitAnt; @DalPozzolo2017Fraud; @Dhama2026Causal; @Dhama2026Limits]; Chapelle's advertising model treats a click with no conversion yet as unlabeled rather than negative [@Chapelle2014Delayed]. Two recent design preprints come closest to C1's record. One, the Decision Event Schema, seals each decision record once its hash is computed. Facts learned later, such as the arrival of ground truth, are appended as linked records that reference the decision, and links between decisions carry a type [@Solozobov2026DecisionTrace]. The other, an execution-coverage model, links records to decisions and distinguishes refused execution branches from late reports [@Wu2026EvidenceCoverage].

C1 applies these ideas to several outcome channels at once, recording what each decision closed, delayed or changed for each channel and read time. It keeps the decision as the unit of record, as the Decision Event Schema does, and could extend that schema rather than replace it. The records expose the assumptions needed to interpret such outcomes; they do not supply a validated estimator (Section 7; Supplement S12.10).

### 2.2 Evidence depends on coverage, time and origin

Temporal databases distinguish when a fact held from when it was stored [@Snodgrass1986Temporal], and agent-memory designs retain the same two kinds of time [@Wang2026TOKI; @Rasmussen2025Zep; @Dan2026Anamnesis]. Research on incomplete databases relates the completeness of a query answer to which data are known to be complete [@Razniewski2011Completeness]. These precedents matter whenever a query returns no matching records or a relationship becomes known after its effective date.

C2 combines explicit query coverage with learned time. A gateway outside the agent records what each investigative query examined, and a relationship learned today cannot appear in yesterday's reconstructed decision merely because it was in effect then (Supplement S12.10).

The W3C PROV data model expresses the derivation of one entity from another [@W3C2013PROVDM], and decision provenance records the data flows surrounding decisions [@Singh2019DecisionProvenance]. STIX separates observed data from intelligence assertions and opinions [@OASIS2021STIX], and US intelligence analytic standards ask analytic products to distinguish underlying information from assumptions and judgments [@ODNI2015ICD203]. For agent investigations, those distinctions must survive retrieval and reuse. The agent's own account of its work cannot establish what its tools actually examined; independently written run records are the relevant precedent [@Dai2026Hearsay].

### 2.3 Released conclusions remain conclusions

Truth-maintenance research records the support for conclusions and revises them when that support changes [@Doyle1979TMS; @Malheiro1994BeliefRevision]. A conceptual framework for language agents separates working, episodic, semantic and procedural memory [@Sumers2024CoALA], and a survey argues that agent memory should keep raw observations, extracted facts and inferred items apart, with derivation links [@Wang2026AgentTraces]. Together these establish substantial precedent for C3.

The closest designs differ in who authorizes reuse and what a reused item can establish. Anamnesis needs a separately recorded grant, not necessarily from a human, before a model-derived claim gains authority [@Dan2026Anamnesis]; GovMem permits automatic promotion or human review [@Qi2026GovMem]; and Quipu's write gate requires human approval only under some policies [@Brown2026Quipu]. A data-governance preprint is closer on authorization: no agent-proposed metadata decision is committed before a steward reviews it, and only verified records are admitted as precedent, but it does not say who authorizes promotion or what a retrieved precedent may establish [@Akhtar2026Contestable]. In Stripe's agent-assisted fraud modeling, the agents received earlier results for one attack, and the account does not say whether those were approved for reuse [@Drapeau2026ScalingRadar]. A threat-detection design drops its own compiled detections at ingest but leaves as a residual risk an analyst who copies one into a report that is later ingested [@Evron2026AdversaryBrains]. Supplement S9.4 describes these designs in full.

C3 adopts human release for every conclusion entering organizational memory, reuses a released conclusion only as context or a hypothesis, and keeps the dependence of every record an agent output informed. This is a design choice whose benefit and cost require testing (E5 and E8, Section 9.1); human approval does not guarantee truth (Supplement S12.10).

### 2.4 What the combined specification contributes

Payment providers' public documentation already exposes parts of the first two requirements. One provider's risk dashboard shows whether transactions its risk engine allowed later drew a chargeback and lists blocked ones separately [@Adyen2026RiskMonitoring]. Stripe warns that dispute rates for recent payments can look low because customers can wait weeks to dispute, and records the data as-of time of each scheduled query run [@Stripe2026DisputeAnalytics; @Stripe2026SigmaRun]. A governance synthesis for fraud risk decision systems specifies no outcome channels, query coverage record or release rule for reuse [@Solozobov2026Synthesis] (Supplement S12.10).

Three financial-sector and audit documents on AI agents partly parallel C2, C3 and E8 (Supplement S9.3), but none asks for outcome records by channel (C1), separates when a fact held from when it became available to queries (C2), or requires human release before a conclusion is reused from memory (C3).

Two runtime-governance designs for financial agents bar context from authorizing actions and limit what counts as evidence; neither requires human release before reuse [@Tang2026SAGEFin; @Szpruch2026RuntimeGovernance].

Two payment-agent preprints show why specification and operational benefit must be kept apart. One reports better detection on a single non-public replay benchmark; in the other, on a small balanced synthetic sample, the agent was correct less often than thresholding its own classifier's score [@Tan2026SRFraud; @Sharma2026AuditableFraud]. Together they motivate comparing an agent with simpler alternatives given the same information (Supplement S12.10).

This paper connects decision-shaped outcomes, query coverage and controlled reuse in one payment-investigation specification. The focused comparison does not establish uniqueness or exhaustive coverage, and operational value depends on the evaluations in Section 9.

## 3. Deriving the specification from public evidence

The design starts from documented product capabilities and asks how an adversary could misuse each one. For each abuse mechanism, a way abuse can occur, it then identifies the records needed to distinguish the malicious explanation from plausible alternatives. Stripe's public product catalog, roadmap and documentation define the illustrative scope; research, engineering accounts, incident reports and guidance supply the design premises.

The scope, read on 27 September 2026, contains 88 product and feature entries. A retained mechanism must target a documented capability, serve a plausible adversary goal and have supporting public evidence. Supplement S2 records the 99 candidate mechanisms, the search paths, how Stripe's public job postings set priorities and each candidate's final disposition (Supplement S12.11).

The resulting inventory, 71 signals in 12 families linked to 61 of the 99 candidate mechanisms, is in Supplement S3; S2 gives the disposition of the other 38. A crosswalk to MITRE's Fight Fraud Framework, whose technique list does not come from Stripe, checks the candidates for gaps (Section 9.2).

Three published schemas describe the platform's application programming interface (API), the interface through which software requests operations and receives data. Supplement S5 supplies the object, field or event supporting each match.

The synthesis distinguishes sourced findings, design choices and hypotheses (Supplement S2.1). One author, assisted by AI models, made the mappings and coverage judgments; agreement between independent human coders has not been measured. A model that took no part in the mapping, given a linking rule written afterward, made 49 of 52 sampled links and 70 that the paper lacks. The links are therefore a sourced subset, not a complete map (Supplement S3). Section 9.2 explains the limits this focused selection places on coverage and transfer.

The author used Anthropic Claude and OpenAI ChatGPT/Codex in the research. Where a result rests on models' answers, the supplement names each model and its session conditions (S3, S4.4, S8 and S10.1). The models searched for and read the sources, proposed the mappings and comparison codes, ran the prior-work search, wrote the scripts, synthetic data and figures, and reviewed drafts. Every cited work was read in full, or, for a book or standard, the cited chapters; Supplement S1 records the version and passages for each and names the few parts not read, such as reference pages. The author read each cited work to the same depth, and the manuscript and supplement in full, more than once before this version was released. A check script recomputes the counts, lineage and arithmetic on every proposed change. The author decided what entered the paper. Model review is not independent human peer review.

## 4. From product activity to protective decisions

This section begins the answer to RQ1, which Section 5 continues and Section 6.3 completes.

### 4.1 The platform and its participants

The proposed payment platform serves businesses, which serve end customers, through platform accounts or connected accounts under another business. People act for businesses through operator accounts, and software agents may hold delegated credentials; an end customer's action is not automatically an action by the business or its operator (Supplement S12.12).

### 4.2 The path from records to action

Data pipelines collect telemetry and state records, map them to shared entity and field definitions, and preserve their origins. Storage and correlation services make them searchable by time and entity. Investigators use them to prepare intelligence (assessments intended to inform decisions), proposed detections and recommendations. Authorized people or accountable operational systems decide whether to change controls, and those changes affect what later records can show (Figure 1).

Three feedback loops connect this work. **Investigative feedback** changes the next hypothesis or test within a case. **Organizational-learning feedback** makes released intelligence or tested procedures available to later cases as context. **Protective feedback** changes the platform through an authorized control or product decision. Their outputs require different authority and support different inferences.

The architecture separates three logical layers, called planes. They need not use separate databases:

- The **evidence plane** holds observations with their source, time and entities. Scores and control decisions belong here as observations of what a model concluded or a control did. Derived features belong here too, as values recomputable from recorded inputs; a feature computed over a cluster cites the cluster version it used, and the cluster itself remains a threat-knowledge item. A feature computed over a cluster that an agent proposed, or that depends on an agent output or released item, links back to that output or item and counts as dependent on it.
- The **structured threat-knowledge plane** holds revisable inferences, such as relationships between entities, groups of activity and conclusions with confidence and provenance.
- The **organizational-memory plane** holds released intelligence and tested lessons about procedure. These guide later work as hypotheses or context.

**Figure 1. From product records to protective decisions.** Investigation produces drafts. In the normal path, shown here, independent quality review precedes human release. Under Section 6.4, an authorized human may also decide urgent containment before review, without releasing the draft into organizational memory. Each resulting control decision records what the platform did, not whether the suspected abuse occurred.

![Figure 1: Product records, investigation, review, authorized decisions and feedback](../FIGURES/FIG1_LOOP.svg)

For example, two accounts using the same device is an observation. Common control is an inference. A released report retaining that qualified inference becomes organizational memory; retrieving it creates no new observation. An investigator may follow its lineage to cite the original observations at their original times and sources.

Dependence must also survive indirect reuse. The interfaces that write labels, assessments, control decisions, detections and threat-knowledge items automatically link every agent output and released item open in the writer's case or session; only a person with release authority may remove a link, and removal is logged. Intelligence that returns through an external feed links to the released item it came from (Supplement S12.12).

These records cannot independently corroborate the agent's findings. The links capture only exposure the interfaces observe, so a missing link does not establish independence; detections that rely on agent-dependent labels are validated on external outcome channels or on cases worked without agent outputs (Supplement S12.12).

This separation cannot repair missing source data. An agent cannot retrieve telemetry never collected, reconstruct timing discarded by a pipeline, or establish an entity link without suitable identifiers.

### 4.3 Responsibilities and authority

Supplement S4 defines 24 responsibilities for the investigation system. They are functions, not proposed teams or a required number of agents.

Payment authorization, payouts and account-review systems produce C1's decision records; their operational owners sit outside the investigation responsibilities.

Human tasking and release stay with people, and quality review remains independent of the work checked; other functions may be combined, and added separation must justify its cost (Supplement S12.12).

The investigating agent may query permitted records and prepare intelligence, hunting and detection candidates, recommendations and proposed lessons. It cannot change accounts, payments or controls, certify its own output, or release conclusions into organizational memory.

## 5. Records an investigator can reason from

This section answers the records part of RQ1; Section 6.3 adds the capabilities.

### 5.1 Separate observations from conclusions

A payment log, risk score and fraud report may concern the same transaction but establish different facts. The log records activity, the score a model's assessment, and the report what someone alleged. Copies of one report are not independent confirmations. The record's class makes these limits explicit.

The same principle applies to relationships. A shared payout destination is observed; common control is inferred. Attribution, identifying a particular actor behind the activity, is a stronger claim requiring further support. An earlier attribution remains historical context when retrieved in a new case.

The specification uses seven record classes (Supplement Figure S3.1):

- **Source observations** record events or reports at their source.
- **Normalized observations** map source records to common entity and field definitions while retaining provenance.
- **Derived features** compute values from recorded inputs for specified entities and time windows.
- **Model or risk outputs** record assessments and the identity and version of the model.
- **Control outcomes** record decisions, whether or not they were correct.
- **Analytical inferences** state conclusions drawn from evidence.
- **Finished intelligence**, also called released intelligence, is analysis approved for reuse.

A class describes meaning, not reliability. External knowledge, such as an exposed API key, is identified separately by source and type. Each normalized observation keeps its source and identifiers, lineage, event and learned times, environment and tenant scope (Supplement S12.2).

Supplement Table S3.1 organizes the signals by family and class, and S3 defines each signal and the inputs of every derived feature.

### 5.2 How abuse mechanisms motivate the records

Each group of abuse mechanisms motivates particular records; Supplement S3.1 gives the public evidence for each and its limits. This section keeps the records for outcome labels, on which C1 depends.

#### Labels need their reporting path

An outcome label can be missing because its report is late or because a control prevented the outcome. It can also be present and false. Payment-specific theoretical work distinguishes these problems and proposes estimation methods under assumptions [@Dhama2026Causal]. The specification uses those distinctions to define records, without assuming that an estimator recovers hidden platform outcomes.

Each report keeps its type, source and attributed transaction or entity, with three times: when the outcome occurred, when it was reported and when it arrived. Its channel supplies a reporting window and clock-start event; the evaluation records separately its maturity period, how long it waits before reading a missing report as a negative. Every decision that may have shaped the report stays linked with its role, and each later status is a new record, so what the platform believed at each time can be reconstructed (Supplement S11.1).

An estimate that a report is false is a separate assessment, linked to the report with its producer and version; a report may be both late and false (Supplement S12.13).

### 5.3 Preserve meaning across stores, time and relationships

The investigation must be able to retrieve an observation, its interpretation and the decision it informed separately. Supplement Table S4.1 lists the properties each store must preserve.

**Write authority follows the record's meaning.** Ingestion appends to the evidence plane. Correlation software and the agent may only propose threat-knowledge items, which a person or accountable process accepts, and only a person releasing a reviewed draft or a tested, reviewed lesson changes a claim in organizational memory (Supplement S12.13).

**Event time and learned time answer different questions.** A relationship added today with an earlier effective date was unavailable to yesterday's decision. Revisions, external facts, graph membership and feature definitions therefore retain the versions used. A derived fact's learned time is when that result became available to queries, not merely the latest availability of its inputs. It cannot precede any input's learned time.

A decision's reproducible snapshot logs the inputs used and keeps versions from which other then-available inputs can be reconstructed (Supplement S12.13).

**Evaluation time differs from decision time.** Later outcomes may evaluate an earlier prediction whose features remain fixed. The evaluation declares its outcome window and maturity period. Training and model selection use a separate cutoff: labels unavailable then cannot enter them. Applying the decision-time cutoff to evaluation labels would wrongly exclude the late outcomes being measured.

**Channel state differs from report presence and access.** For each affected item, channel and read time, the records distinguish an open channel, a temporary delay, a permanent closure and unknown state. A missing report counts as a negative only after a defined window that remained open and was fully covered, and only under the channel's original meaning. Even then it is provisional, because network and bank rules can reopen a window. Inaccessible records do not erase a known channel state (Supplement S11.1).

**An entity link is not a claim of common control.** Each link keeps its source, its strength and plausible alternative explanations (Supplement S12.3).

### 5.4 What public schemas reveal

Most signals for which the comparison applies have at least a partial counterpart in the three published schemas, and a keyword search found none for the rest (Supplement S3, S5 and S12.13). These findings describe the inspected schemas, not Stripe's private telemetry.

### 5.5 Privacy and operating constraints

Privacy and operating obligations constrain the specification: retention and deletion are set for each record class before collection, the agent-and-approval ledger holds references to regulated data rather than copies, and cross-business linking needs a stated purpose and authorization. The legal basis in a particular deployment is not determined here (Supplement S4.1 and S12.13).

## 6. How the agent investigates

This section answers RQ2, following one investigation from its assignment to the release of its outputs. Section 6.3 and Supplement Table S4.2 complete the answer to RQ1 with the agent's analytical capabilities.

### 6.1 Set the question and scope

A human assigns an investigative question or approves a standing task template. The assignment defines permitted data, entities, period, current period and outputs. Each run records the assignment, or the template and its version, that authorized it, and duplicate alerts are merged into cases before tasking.

Earlier intelligence may suggest a hypothesis or a first query, but several reports repeating one observation remain one source, and claims about current conduct require observations from the current period (Supplement S12.4).

### 6.2 Test explanations and interpret the query that ran

An investigation asks which observation would distinguish plausible explanations. The agent converts that question into a permitted query, such as reconstructing a timeline or following an entity link. It first establishes what the available schemas and services mean.

The loop is **context → hypothesis → permitted test → observation → interpretation → revised hypothesis or conclusion**. It may stop at an inconclusive assessment when the observations cannot separate the remaining explanations.

A complete result with no rows establishes only that no accessible rows matched. It counts against a hypothesis when the suspected activity should have produced that observation and the records cover where it would appear. Other results require different interpretations:

- A partial result supports no conclusion about the uncovered data or period.
- A truncated result may contain useful matches but cannot establish a population total.
- A denied query records an authorization decision.
- An unavailable dataset means the intended test did not occur.

The gateway that enforces the agent's scope (Section 6.5) also attaches the coverage record, independently of the agent. It records what the query requested and evaluated, the as-of cutoff that limits it to facts already learned, and, for each source, how far event time and loading had progressed, known gaps, the retention horizon and any sampling, filtering or limits reached (Supplement S11.2).

Fixed rules derive complete, partial, truncated, denied or unavailable status from that record; several statuses may apply. The agent can interpret results but cannot alter coverage fields. An unrecorded gap can still make a result appear complete, so recorded completeness is not knowledge of every possible loss.

The rule checker (Section 6.4) and the quality reviewer read the full coverage record; the agent sees only what its scope allows, and the checker restricts absence claims accordingly (Supplement S12.4).

### 6.3 Capabilities and their boundaries

Supplement Table S4.2 lists the agent's permitted capabilities. Every use is scoped, limited and logged; none grants operational authority.

Entity links and labels require particular care. The agent retrieves each cluster's membership rule and version and tests benign explanations, including shared proxies [@Liu2018GEM].

Likewise, an absence of chargebacks is interpreted only after the decision gates, report times and transaction links are examined (Section 7.1; Supplement S12.4).

A detection candidate states the behavior to detect, its inputs and an evaluation plan. That plan covers label provenance and how an adversary might adapt.

### 6.4 Check the claims, then authorize their use

A draft separates material claims from context; a claim is material when its falsity would change a recommendation, detection candidate or released statement about named entities. Each material claim cites supporting records with their classes, event intervals and root observations (the source observations they derive from), and lists retrieved records that count against it. The checker flags returned records that the draft neither cites nor lists against a claim. A claim of absence also cites the query runs whose coverage supports it and, for an outcome that was not reported, each relevant channel's state at the read time. A claim about current conduct needs, for each named entity, a current-period observation without a link to an agent output or released item; a score or control decision alone does not qualify (Supplement S11.2).

A checker outside the agent enforces these rules before quality review. It rejects substitution of organizational memory for observations and counts repeated records of one root observation once; that count is a lower bound, since extractions from one root can add information but no more than the root holds [@Bara2026EpistemicSybil]. A record without a named producer counts as dependent (Supplement S4 and S12.4).

Independent quality review then examines the cited records directly, weighs contradicting evidence and alternative explanations, and checks attribution. When volume forces sampling, claims about named entities are still checked in full; E8 tests this policy (Supplement S12.4).

Independence is a hypothesis, not a property guaranteed by a model name: separate sessions may share errors through common weights [@Bara2026EpistemicSybil], and E6 and E8 measure whether review catches attacks and planted errors (Supplement S12.4).

Normal release follows quality review. The release decision records the person, exact version hash, claims with the confidence stated for each, scope, expiry and reviewer findings. The releaser sees supporting and contradicting records beside each material claim. Release preserves the assessment's uncertainty. Human release is itself exposed to automation bias, in which people follow an automated aid's incorrect advice or miss problems it fails to flag, and to the fall in detection when errors are rare [@ParasuramanManzey2010; @Wolfe2005Rare].

Urgent containment has a narrower route. An authorized on-call human may approve a reversible action, such as a payout pause or API-key restriction, within minutes; quality review follows, and the draft does not enter organizational memory this way. Reversible actions can still interrupt service, so outage-class actions require notification and a restoration path (Supplement S11.2).

Human review also creates a capacity limit: at an assumed 30 minutes per draft, 20 drafts a day need 10 hours of review. Expired drafts are discarded, not released automatically, and E5 measures whether the agent's contribution justifies this work (Supplement S12.4).

### 6.5 Protect the investigation from its inputs

Content the agent reads, such as storefront pages, refund evidence, retrieved documents and tool results, can carry injected instructions [@Greshake2023; @Debenedetti2024]. The architecture treats it as data with no authority: the gateway enforces task and tenant scope, least privilege, the allowed tools, query limits and outbound-traffic restrictions, which constrain action even if hostile input influences reasoning (Supplement S12.5).

**Approvals, memory and outbound traffic have separate controls.** Approval binds to the exact operation reviewed and never grants authority over accounts, payments or controls [@Kumar2026]. Proposed lessons stay outside organizational memory until testing, quality review and human release, and outbound traffic is restricted, because memory-poisoning routes are documented and injected instructions have passed user data to attackers [@Dash2026; @Greshake2023]. Testing includes adaptive attackers [@Nasr2025]; Supplement S11.3 gives the details.

The threat model has four attacker positions, from an external abuser controlling retrieved content to an insider with approval or release authority. No control stops that insider from releasing a false claim; the release record, logged link removal, expiry and correction can detect and limit it (Supplement S12.5).

One consequential attack produces a plausible but false benign explanation. Human release alone does not defeat it.

Released benign assessments and exonerating lessons therefore expire on a fixed date, or earlier when their evidence or cluster membership changes. They are re-tested against independent counterexamples from closed cases or reviewers who did not write the lesson. Labels, assessments and decisions informed by them retain links so they can be revisited after expiry or retraction.

## 7. Interpreting feedback after protective decisions

This section answers RQ3. Of the three feedback loops in Section 4.2, it concerns the two that leave the case: protective feedback, which changes the platform and so the evidence available afterwards (Sections 7.1 and 7.2), and organizational-learning feedback, which carries conclusions and procedures into later cases (Section 7.3).

### 7.1 Separate delay, observability and report truth

A control changes both activity and the evidence later available about it. Blocking a payment prevents that attempt from completing; holding a payout may delay it. The absence of a later outcome therefore cannot be interpreted without the decision that shaped its channel.

C1 keeps three questions separate (Figure 2): **Could a report still arrive? Could this outcome occur under the decision taken? Is the report true?** Their answers can depend on one another. A report may be late and false, while a control may close one channel and leave another open.

**Figure 2. How decisions shape later evidence.** Delay concerns report arrival; unobservability concerns outcomes a decision prevents; false reports concern truth. Separate fields preserve these distinctions, while evaluation must justify their joint assumptions. Corrected intelligence and tested lessons return through review and release.

![Figure 2: Decisions, delayed reports, outcomes made unobservable by controls and false reports](../FIGURES/FIG2_FEEDBACK.svg)

#### Delay: a report has not arrived yet

A deployed payment-fraud system trains on user fraud reports that arrive after the transaction [@Cao2019TitAnt], and a delay model can separate a pending outcome from a negative after enough time [@Chapelle2014Delayed]. Reading immature negatives as final can reverse a comparison: Stripe's engineers rolled back a fraud model whose measured performance fell below the earlier model's as more fraud reports arrived [@Drapeau2026ScalingRadar] (Supplement S12.6).

The records preserve arrival time, channel clocks and the evaluation's maturity choice. A late report may evaluate an earlier fixed prediction. It must not enter that prediction's features or a training run whose cutoff preceded its availability.

#### Observability: the decision changed the possible outcome

A payment permanently declined before completion cannot generate a chargeback on that attempt. It may still produce a complaint or incident finding. A payout hold changes when funds move, not when a dispute can arrive.

Network and bank rules set each channel's window, its clock-start event and whether it adjudicates a report's truth; on bank-debit rails, a dispute inside the no-questions window is honored without adjudication [@Stripe2026SEPADebit; @Stripe2026ACHTerms]. Each channel record therefore names its rail, its clock-start event and whether it adjudicates truth, and records the decision's effect on it: closed, delayed, changed in meaning, none or unknown (Supplement S11.4 and S12.6).

#### Truth: the report may be wrong

Bad-faith disputes and fabricated refund evidence can make the adversary a source of outcome labels [@Dhama2026Causal; @Zhang2026Refund], and business-reported decisions that train a provider's models may carry that business's errors [@Stripe2026CAE]. Report type and source therefore stay attached to the label, and any judgment that it is false is a separate assessment with its own provenance (Supplement S12.6).

#### What the records permit an evaluation to estimate

Selective-label methods and causal analysis require more than the outcome field [@Lakkaraju2017Selective; @Kilbertus2020Fair; @HernanRobins2020].

An observational evaluation must define its target population, the decisions it compares and the outcome, then justify the assumptions linking observed decisions to alternatives: consistency, conditional exchangeability, overlap and no interference [@HernanRobins2020]. The records support examining assumptions; they do not validate an estimator or the bounds in theoretical payment models [@Dhama2026Causal; @Dhama2026Limits]. Supplement S7 defines the four assumptions and illustrates the distinction with three target quantities.

Outcomes hidden by deterministic blocks support ranges, not a recovered comparison. With true resolved labels and no interference, if *m* of *n* attempts were blocked, and *k* allowed attempts are known fraud and *u* are unresolved, the share of these *n* that would be fraud if allowed lies between *k*/*n* and (*k* + *m* + *u*)/*n*.

Interference, delay and false reports add assumptions of their own (Supplement S7 and S12.6).

These assumptions are joint. Allowed payments may receive chargebacks while blocked items receive investigator labels or complaints, with different delays and clocks. Separate fields make these differences visible; they do not make the observation processes independent.

#### Attribution and resolution change measured ratios

FTC complaints allege tactics that change measured ratios, such as spreading activity across accounts and refunding on pre-dispute alerts so that chargebacks are not recorded [@FTC2020FirstData; @FTC2019Allied; @FTC2025Paddle]. The records therefore link each report to its transactions and keep each alert and its resolution; a lower chargeback ratio after alert resolution does not establish less abuse (Supplement S12.6).

### 7.2 Measure control errors and user costs separately

A known control decision can have unknown correctness. Published cohort error rates, such as identity-verification products' false negative rates, cannot become probabilities that an individual platform decision is wrong [@Fatima2024] (Supplement S12.7).

The specification links a control decision to a correctness review where available and separately to applicable population error estimates. Each estimate retains its version, cohort, outcome window, denominator, uncertainty and scope. Evaluation weighs detection gain against legitimate-user cost. Unknown, not-assessed and failed-open states (a check that failed and let the activity proceed) remain distinct from low risk [@Stripe2026PAYG].

Controls need retesting as adversaries adapt [@Meltzer2025; @Thomas2013; @Tian2018], and test, replay and emulation records are marked when created and kept out of production labels, intelligence and lessons unless authorized for evaluation (Supplement S12.7).

### 7.3 Correct conclusions and test lessons before reuse

New evidence may require correcting or retracting released intelligence. The correction links to the original, retains the new evidence's provenance, repeats applicable review and release, and notifies downstream users where warranted.

A reusable procedure becomes a proposed lesson. It is tested against counterexamples, reviewed and released for a defined scope and version, and stays monitored and withdrawable; lessons that exonerate expire and are re-tested (responsibility 23 in Supplement S4; Supplement S12.7).

Memory-poisoning and experience-reuse studies show how planted or mistaken entries can steer later work [@Dash2026; @Xiong2026MemoryManagement]. A validated lesson therefore guides procedure; it is never evidence that the suspected activity occurred in the current case.

## 8. Hypothetical investigations and public cases

Two traces apply the specification to fixed hypothetical observations. Each asks what happened, which explanations remain plausible, and what further test would distinguish them. Table 2 gives what the recorded context changes. Supplement S6 gives each trace's reasoning and outputs, the synthetic transaction records and reproducible arithmetic.

### 8.1 Trace A: an exposed key and a changed payout destination

A repository scan finds a publicly visible API key, and a human asks whether it enabled account compromise and payout redirection.

**Observations.** Nineteen minutes after publication, requests arrive through a residential proxy range with a different client fingerprint. The same burst creates a webhook endpoint, changes the payout destination and accelerates the payout schedule; the trace assumes the key permits these changes. The next day, delayed records show that the same verified destination identifier was attached to two other accounts before exposure.

### 8.2 Trace B: linked storefronts and dispute activity

A risk assessment and a rejected application identify similar storefronts, and a human asks whether newly onboarded merchant accounts form an operation structured to evade dispute monitoring.

**Observations.** The hypothetical investigation links eleven storefronts that share two templates and a descriptor pattern and settle through four merchant accounts. A principal also appears on a closed account and the rejected application. In a synthetic cohort of 100 completed transactions per account, every account has a chargeback ratio of 2 percent once reports are linked to transactions. A separate chargeback-or-alert-resolution measure, counting each transaction once, is 5 percent pooled: 8 percent at A and B and 2 percent at C and D.

### 8.3 What retaining the context changes

**Table 2. Five conclusions that depend on recorded context.** Both columns use the stipulated observations. The comparison is logical, not a measured baseline. Supplement S4.4 gives four C2 and C3 dependencies as pairs of record histories that permit different conclusions but are identical once one group of fields is removed.

| Question and fixed observations | If context is omitted | If context is retained |
|---|---|---|
| Did misuse begin after exposure? A seven-day query returns two hours of earlier history; changed requests appear at +19 minutes. | The lack of an earlier returned match does not distinguish absent activity from missing history. | The baseline is partial. The change is observed, but the onset of misuse remains inconclusive. |
| Could the first assessment use destination reuse? The link was effective before exposure, learned at +1 day; the assessment was frozen at +30 minutes. | Effective-date ordering can introduce information unavailable at the decision. | Learned time excludes the link from that assessment. It may inform a later investigation; later labels may still evaluate the fixed assessment. |
| Can a blocked payout receive a negative outcome label? The transfer never completes. | The absence of a return or victim report can be mistaken for a benign outcome. | The return-or-recall channel is closed, not negative. Victim-report and incident-finding channels remain open. The blocked case remains in any target cohort covering all attempts. |
| Which transactions do reports concern? Four cohorts contain 400 transactions, eight with chargebacks; D001 and D002 are recorded at account-X. Two of fourteen alert resolutions overlap. | Recording-account counts show D at 0/100. Adding report flags gives 22/400 and changes the outcome definition. | Transaction links restore D to 2/100 and remove double counting. Chargebacks are 8/400 = 2%; the broader measure is 20/400 = 5%, with A and B at 8/100 and C and D at 2/100. Neither establishes fraud. |
| Does an earlier released assessment corroborate the cluster finding? It concerns the same descriptor pattern. | The conclusion can become apparent independent support for itself. | The assessment supplies a hypothesis or context. It adds no root observation and no independent corroboration. |

Each row of Table 2 isolates one requirement, and two rows add hypothetical conditions. Omission does not force an error; it removes information needed to rule the error out (Supplement S12.14).

That context costs storage, query work, controlled cross-account access and investigator time. E1 tests the context in the first two rows of Table 2, E9 the channel states in the third, E3 the report linkage in the fourth, and E5 the human work the agent creates. E8's planted drafts that rest a material claim only on a released item test the rule in the fifth row. Section 8.4 estimates the records' storage and query work on synthetic data.

### 8.4 Where to start and what it costs

A platform that already logs decisions, payments and disputes can start with the records behind Table 2: each decision's effect on each outcome channel and each channel's state for each payment (C1), a gateway record of what each query covered and when each fact became known (C2), and a release step before an agent conclusion enters reusable memory (C3). Stripe already exposes parts of the first two (Section 2.4). Engineers can run Supplement S4's schemas, rules and checkers on a platform's records mapped to the schemas.

On one million synthetic payments with two outcome channels each, C1's records took 1.7 GB as JSON, and reading one payment's fraud-chargeback state took a median of 17 microseconds; a query run's coverage record took about 900 bytes (Supplement S4.3, S4.4 and S12.8). These tests ran on one machine and do not estimate a platform's costs. Reviewer time is not measured.

### 8.5 Public cases: two replays, 14 complaints and three court records

Two FTC complaints were rebuilt as synthetic outcome records from the patterns and rates they allege, with illustrative monitoring rules and assumed volumes and delays (Supplement S10) [@FTC2020FirstData; @FTC2019Allied]. Complaint content is allegation; the replays test record design, not detection. Padded sales look like clean payments, and accounts with no recorded shared attribute cannot be linked (Supplement S12.9).

**Figure 3. Where each view stops flagging.** The share of 500 synthetic runs in which a view flags at least once. (A, B) First Data replay: eight related accounts, at a 4 percent report rate in A and 350 captures each in B, and 40 merchants assumed legitimate, at 300 each; the dotted line is the 1.5 percent ratio. Any flag of the legitimate merchants is false by assumption. (C) Allied Wallet replay: one account drawing fraud reports at 3.14 percent, the mean of the complaint's monthly fraud ratios, or at 0.3 percent.

![Figure 3: Share of runs flagged by each view as volume, report rate and payments a month change](../FIGURES/FIG3_REPLAY_SWEEPS.svg)

In the first replay, a view over recorded links flags the related accounts from about 350 captures a period, where the account view needs about 2,500; it also flags legitimate groups, so it belongs beside the account view (Figure 3A and 3B). In the second, one account reaches the chargeback rule's monthly floor only at about 4,000 payments a month if a fifth of reported payments are refunded first, against 185 in the modeled accounts; the fraud-report rule the complaint attributes to Visa flags in at least 98 percent of runs at every volume swept (Figure 3C). Across 14 FTC pleadings against payment providers, coded by two language models with three more ruling on differences and no human coder, the five tactics the records could expose are alleged in 5 to 13 complaints. An allegation does not show that a record would have exposed the conduct. Padding, which the records cannot expose, is alleged in 4, and all 14 allege that a defendant saw warning signs and kept processing. Three court records describe most of those tactics and bound the claim: in each, a processor had the information or ran the conduct (Supplement S12.9).

### 8.6 What AI models conclude from the two traces

Eight AI models from two vendors answered written versions of Traces A and B, 30 sessions per model and condition (Supplement S8). In a run fixed in advance, records modeled on what providers already document (Section 2.4) were set against the C1 to C3 records in 32 planned comparisons on coverage, channel state and learned time. After correction for multiple tests, counted errors were more frequent with current-practice records in 4, less frequent in 2, both on learned time, and not shown to differ in 26. The models are not investigators, and the cases do not show how often such errors occur (Supplement S12.14).

## 9. Evaluating the specification

### 9.1 Questions, comparisons and failure criteria

The specification is worthwhile only if its added records and safeguards improve investigation enough to justify their cost. The plan separates the records from the agent: E3 and E9 test records without it, and E5 tests its benefit. A platform can start within a quarter with E9(a) and an audit of closed cases (Supplement S7.1).

Supplement S7.1 gives each hypothesis, design, primary measure and proposed failure criteria. E1, E3, E8 and E9 are confirmatory; the others are exploratory, and no confirmatory test isolates the field for false reports (Supplement S12.15).

- **E1, coverage and learned time** (confirmatory): do these records reduce unsupported conclusions without losing correct ones?
- **E3, report linkage and cluster monitoring** (confirmatory): does the network's monthly rule applied to linked clusters flag evasion earlier than account-level monitoring?
- **E5, agent benefit:** with the same information, does the agent with human review match or improve on well-equipped investigators' confirmed findings per reviewer hour, without materially more errors than they or simple decision rules make?
- **E8, release gate** (confirmatory): does it catch planted wrong drafts, including drafts resting only on released items, at realistic volume and error prevalence, with reviewers unaware which are planted, and at what reviewer time?
- **E9, channel states** (confirmatory): do they reduce the absolute error of evaluation results against a mature holdout reference (the selected metric on matured reports, after a sampled review of their truth), compared with the best reading without them: each rail's standard window, blocked attempts excluded?
- **E2, E4, E6 and E7** (exploratory) ask which assumptions about unobserved outcomes are defensible, whether the records support a rate of harm to legitimate users, how well safeguards hold against adaptive attackers, and how lesson testing affects reuse, negative transfer and poisoning (Supplement S12.15).

Four rules apply to every evaluation: an as-of cutoff on the information each method may use, outcomes decided blind under rules set in advance, a stated treatment of labels shaped by control decisions, and marking of test records. No test measures the storage, query work or cross-account access that the added records require, so passing would not show that they justify their cost. E1, E5 and E8 study identifiable staff on real case records, and E8 requires a deception protocol; each needs ethics and privacy review before it starts. Supplement S7 states each question in full.

### 9.2 What the evidence can support

**Table 3. Each claim, its evidence and what that evidence does not show.** Supplement S9.6 gives further limits.

| Claim | Evidence | Not shown |
|---|---|---|
| Each field group changes what a history supports | Necessity pairs (true by construction); failing cases (S4.2, S4.4) | That the records improve investigations |
| No two requirements replace the third | Two cross-requirement pairs (8.3, S4.4) | That they cover every interaction |
| Reference checkers apply the rules | Two checkers; 46 adversarial histories in three rounds (S4.4) | Resistance to evasion: 10 of 12 attempts passed in round 2, and round 3's tester differed |
| Record costs on one synthetic file | Synthetic measurement (8.4) | The cost of producing them on a platform |
| Missing context changes conclusions | Two traces; eight AI models on written versions (8.1 to 8.3, 8.6, S8) | How often; investigators' conclusions; use of learned time |
| The records expose two alleged patterns | Synthetic replays and sweeps (8.5, S10) | Detection on real data |
| Each of the five tactics the records could expose is alleged in 5 to 13 of 14 FTC complaints | Count by two model coders and three model adjudicators (8.5, S10.1) | How often the tactics occur; that a record would have exposed them; any human coding |
| Court records describe most tactics | One model's reading; the three reports are not court findings (8.5, S10.2 to S10.4) | Frequency; that a record would have helped |
| The signals and responsibilities cover the mechanisms | The author's mapping; a model as second rater; an F3 crosswalk (3, S2.2, S3) | Completeness; agreement between human coders |
| No source states C1 to C3 together | Two searches (2, S9.6) | That none exists |
| C1's channel fields reflect network rules | Stripe's descriptions (7.1) | The networks' own rules; other rails reviewed less fully |

A crosswalk to MITRE's Fight Fraud Framework finds that 21 of its 110 in-scope techniques have no retained mechanism; fourteen of them are covered only by candidates outside the signal map (Supplement S2.2) [@MITRE2026F3]. The prior-work comparison supports the specified distinctions, not priority for their individual components.

Several of the closest precedents in Section 2 are 2026 preprints, and the specification does not depend on the estimators or bounds of the theoretical payment preprints (Supplement S12.15).

**Rigor.** For internal validity, rules and checkers were frozen before the second and third adversarial rounds, and the second model run was fixed in advance. The complaint sheet was fixed before coding, after three complaints had been read. The first receiver's protocol was fixed before the full reading, after keyword searches of the report, and the note for the second was fixed before its filings were read. External validity is the main limit: synthetic records, model respondents and enforcement-selected cases. For containment, no payment system, account or private data was touched. For transparency, the supplement links the packets, plans, run records, rulings and scripts behind each model result, and results against the specification are reported.

## 10. Conclusion

An investigation across payment products needs more than joined records. It must preserve why an outcome could be observed, what a query could see and whether apparent support comes from an earlier conclusion.

This paper combines those requirements in one specification grounded in public evidence. For RQ1, the record classes, the store contract and C2's coverage and learned-time records bound what an investigation could have established. For RQ2, the agent tests explanations without operational authority, through a gateway whose coverage records it cannot alter, a checker, independent quality review and the human release of C3. For RQ3, C1's decision-linked outcome channels keep missing reports from silently becoming negatives, and lessons are tested, reviewed and released for a defined scope before reuse.

The next test is operational value, which needs data this paper lacks. A platform or bank can audit a sample of its closed cases for the three failures and share counts only, with the kit of Supplement S7.1, and anyone can read a further court record under the protocol of Supplement S10.3. Results against the records are as useful as results for them.

## Author and publication declarations

**Acknowledgments.** Thanks to Humza Akhtar (Section 2.3), Marc Bara (Section 6.4), Jiahong Dai (Sections 2.2 and 6.2), Brian Freeman (Section 2.3), Oleg Solozobov (Sections 2.1, 2.4, 5.2, 5.3 and 7.1) and Xuwei Tan (Sections 2.4 and 9.1) for feedback.

**Use of generative AI.** The author used Anthropic Claude and OpenAI ChatGPT/Codex in the research, as Section 3 describes, and for drafting and revision. The author takes responsibility for the content.

**Data and code availability.** The accompanying supplement provides the signal inventory, mappings, entity and interface records, source locators, schema pins and synthetic worked-example data. Reproduction scripts check the included counts, lineage and arithmetic and rebuild the documents. No private platform data, implementation of the proposed architecture or empirical system-evaluation code is supplied. External source texts remain with their publishers or authors. Version 1.0 of these files is published with the preprint (https://doi.org/10.5281/zenodo.23772006); the working draft, with the files added since, and the review record are at https://github.com/matkowsky/payment-fraud.

**Funding.** This work received no funding.

**License.** Creative Commons Attribution 4.0 International (CC BY 4.0) applies to the author's text, figures and supplement tables. The Stripe schema-derived components of two supplement tables remain under the MIT License, as THIRD_PARTY_NOTICES.md states.

**Ethics and confidentiality.** No human participants were involved. The paper uses only public sources, and no confidential information from any current or former employer was used.

**Competing interests.** The author previously worked for Microsoft and is seeking employment in security, fraud prevention, and trust and safety. The author has no current employment or consulting relationship. No company has received a draft of this work. The STIX 2.1 Errata 01 acknowledgments list the author, then at Microsoft, among participants of the OASIS Cyber Threat Intelligence Technical Committee; the paper cites the 2021 STIX 2.1 standard.

**Release status.** This is the working draft for version 1.1. It is not a published version and has not been peer reviewed. Version 1.0 is dated 29 October 2026.
