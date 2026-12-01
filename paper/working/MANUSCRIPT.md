# Threat Analytics Across Payment Products: Evidence Requirements for Agent Investigations

Jonathan Matkowsky

New York, New York. Correspondence: Jonathan@matkowsky.com

1 December 2026 · Accepted working draft for version 1.1 · Not published · Not peer reviewed

## Abstract

Abuse of a payment platform can cross products and accounts, and the platform’s own protective decisions change which outcomes can later be observed. A blocked payment cannot produce a chargeback; an incomplete search cannot establish absence; a reused conclusion cannot corroborate itself. This paper specifies the records an AI agent needs to investigate such cases under human authority, in three requirements. First, each outcome record links to the control decision that may have shaped it, with separate fields for reporting delay, outcomes the decision made unobservable, and false reports. Second, a gateway outside the agent records what each query covered, and every fact keeps when it happened and when the system learned it. Third, a person must release a conclusion before it enters organizational memory, where it serves only as a hypothesis or context.

Draft schemas, 29 cross-record rules and two reference checkers make the requirements testable, and three adversarial rounds tested the rules. Synthetic replays of two FTC complaints show what the records expose and miss, a model-coded count across 14 complaints shows how often each tactic is alleged, and three court records mark a limit. In two hypothetical investigations, AI models given written versions made more answer-key errors with records modeled on providers’ documentation than with the specified records in 4 of 32 planned comparisons, and fewer in 2. The specification synthesizes established methods and recent agent-governance designs. The architecture has not been built, no private data were used, and no practitioner has reviewed it.

**Keywords:** payment fraud, abuse investigation, threat intelligence, selective labels, agent memory, provenance, human oversight

## 1. Introduction

An investigation asks whether a card payment attempt drew a fraud chargeback. An AI agent queries the platform’s feed of outcome reports for the attempt’s reporting window, 4 February to 4 June 2026. The query covers the whole window and returns nothing. The agent drafts the conclusion that no fraud chargeback arrived, citing the query and a reading of the chargeback channel that shows its window closed with no report. A person releases it into the platform’s memory, where later investigations can read it. Remove one group of records at a time, and the rest can no longer tell this history from another that calls for a different conclusion (Supplement S4.4 gives each pair). Without the control decision and the chargeback channel’s state (C1), the absence seems to count against fraud; in the other history the platform blocked the attempt, so no chargeback could arrive. Without the query’s coverage (C2), the empty result seems to cover the whole window; in the other history the report feed was loaded only to 20 May. Without the release decision (C3), an earlier conclusion in memory seems reusable; in the other history no person released it.

Each possibility calls for a different conclusion and next step. The case rests on a short list of records: the control decision on the attempt, its chargeback channel’s state and a dated reading of that channel (C1); the query run with its coverage (C2); and the draft, the release decision and the released item (C3). The inventory of 71 signals and the architecture of 24 responsibilities are reference material (Supplement S3 and S4).

Connecting more data is not enough: the connections must preserve what each record can establish. A payment log records activity, a risk score a model’s assessment, a control decision what the platform allowed, blocked or restricted, and an outcome label a reported result that may arrive late or be wrong. When these distinctions disappear, an investigation can mistake a decision for proof, an unobservable outcome for a benign one, or repeated analysis for corroboration. Recent agent-memory and decision-record designs address two or three of these failures in part (Section 2), but one investigation across payment products can meet all three, so its records must keep all three visible together.

This paper specifies records for threat analytics: investigation that connects product activity to intelligence, proposed detections and control recommendations, then learns from later outcomes. The setting is a payment platform offering several products to businesses and their end customers. The investigator is an AI agent: software that uses a language model to choose queries and interpret their results. It works within human-assigned tasks and enforced access limits. It can investigate and recommend; authorized people or accountable operational systems decide what happens to accounts, payments and controls.

The design addresses three research questions. **RQ1:** What records and analytical capabilities support investigation across payment products while preserving the meaning of observations and outcomes? **RQ2:** How can an agent test explanations and prepare useful outputs while people retain review, release and operational authority? **RQ3:** How can later outcomes and reusable lessons inform investigation without concealing the effects of controls or recycling conclusions as evidence?

The contribution is three requirements on the investigation’s records:

**C1** links outcomes to decisions. An outcome channel is a route, such as a chargeback, by which an outcome can be reported. Each outcome record links to the control decision that may have shaped it, and to the status of each channel that the decision closed, delayed or changed. Late reports, outcomes that a control made unobservable, and false reports occupy separate fields. An evaluation can then state the joint assumptions it needs about delay, observability and report truth, each of which may depend on the decision (Section 7).

**C2** records query coverage and learned time. Query coverage is what a query actually covered: the data and period it examined, and whether its result was complete. Learned time is when a fact became available to the system’s queries. Every query passes through a gateway, a checkpoint outside the agent, which records its coverage. Every fact keeps both when it happened and when the system learned it (Sections 5.1, 5.3 and 6.2).

**C3** requires human release before promotion into organizational memory. No agent output enters the evidence plane, which stores observations, as evidence of the activity under investigation (Sections 4.2 and 5.3). A person releases a conclusion into organizational memory, where it serves only as a hypothesis or context. Any record that an agent output informed, including one written while the output was open to its writer, links back to that output and counts as dependent, not as independent corroboration (Sections 4.2, 6.4 and 7.3).

The requirements work together. C1 identifies which outcomes the platform’s decisions left observable. C2 establishes what an investigation examined and could have known. C3 prevents the resulting interpretation from returning as independent support for itself. A record can satisfy one requirement and still mislead an investigation through a failure of another (Section 8.3).

Draft schemas, 29 cross-record rules and two checkers make the requirements’ structure and timing testable, and three adversarial rounds tested the rules. Against frozen rules, 10 of 12 histories from a second model meant to break a requirement passed in the second round; revised and frozen again, the rules rejected 11 of 13 from a third model, but the testers differ, so the gain cannot be credited to the revision alone (Supplement S4.4 and S12.1). Two hypothetical investigations, replays of two FTC complaints and a count of the tactics alleged in 14 complaints apply the records. Three court records describe most of those tactics and mark a limit (Section 8).

## 2. Relationship to prior work

The three requirements combine established ideas in a specific setting. This section names each requirement’s closest precedents and what the specification adds. Supplement S9 and its Table S9.1 give the extended comparison; S1 gives source passages, publication status and a 50-source requirements matrix.

### 2.1 Decisions shape the outcomes used to judge them

When a decision determines which cases receive outcome labels, evaluation faces the selective labels problem \[[1](#ref-Lakkaraju2017Selective), [2](#ref-Kilbertus2020Fair)\]. Counterfactual analysis is most direct when logged decisions were randomized with known probabilities, so that each sample can be reweighted to estimate average outcomes under another decision rule \[[3](#ref-Bottou2013Counterfactual)\]. All these methods require assumptions about which comparisons the data support \[[4](#ref-HernanRobins2020)\].

Payment research addresses delayed, missing and false fraud reports, and how alert-driven review biases training data \[[5](#ref-Cao2019TitAnt)–[8](#ref-Dhama2026Limits)\]; Chapelle’s advertising model treats a click with no conversion yet as unlabeled rather than negative \[[9](#ref-Chapelle2014Delayed)\]. Two recent design preprints come closest to C1’s record. The Decision Event Schema seals each decision record and appends facts learned later, such as ground truth, as linked records \[[10](#ref-Solozobov2026DecisionTrace)\]. An execution-coverage model links records to decisions and distinguishes refused execution branches from late reports \[[11](#ref-Wu2026EvidenceCoverage)\].

C1 applies these ideas to several outcome channels at once, recording what each decision closed, delayed or changed for each channel and read time. It keeps the decision as the unit of record, as the Decision Event Schema does, and could extend that schema rather than replace it. The records expose the assumptions needed to interpret such outcomes; they do not supply a validated estimator (Section 7; Supplement S12.10).

### 2.2 Evidence depends on coverage, time and origin

Temporal databases distinguish when a fact held from when it was stored \[[12](#ref-Snodgrass1986Temporal)\], and agent-memory designs retain the same two kinds of time \[[13](#ref-Wang2026TOKI), [14](#ref-Dan2026Anamnesis)\]. Research on incomplete databases relates the completeness of a query answer to which data are known to be complete \[[15](#ref-Razniewski2011Completeness)\]. These precedents matter whenever a query returns no matching records or a relationship becomes known after its effective date.

C2 combines explicit query coverage with learned time, recorded by a gateway outside the agent (Supplement S12.10).

The W3C PROV data model expresses the derivation of one entity from another \[[16](#ref-W3C2013PROVDM)\]. STIX separates observed data from intelligence assertions and opinions \[[17](#ref-OASIS2021STIX)\], and US intelligence analytic standards ask analytic products to distinguish underlying information from assumptions and judgments \[[18](#ref-ODNI2015ICD203)\]. For agent investigations, those distinctions must survive retrieval and reuse. The agent’s own account of its work cannot establish what its tools actually examined; independently written run records are the relevant precedent \[[19](#ref-Dai2026Hearsay)\].

### 2.3 Released conclusions remain conclusions

Truth-maintenance research records the support for conclusions and revises them when that support changes \[[20](#ref-Doyle1979TMS)\]. A conceptual framework for language agents separates working, episodic, semantic and procedural memory \[[21](#ref-Sumers2024CoALA)\], and a survey argues that agent memory should keep raw observations, extracted facts and inferred items apart, with derivation links \[[22](#ref-Wang2026AgentTraces)\]. Together these establish substantial precedent for C3.

The closest designs differ in who authorizes reuse and what a reused item can establish. Anamnesis needs a separately recorded grant, not necessarily from a human, before a model-derived claim gains authority \[[14](#ref-Dan2026Anamnesis)\]; GovMem permits automatic promotion or human review \[[23](#ref-Qi2026GovMem)\]; and Quipu’s write gate requires human approval only under some policies \[[24](#ref-Brown2026Quipu)\]. A data-governance preprint commits no agent-proposed metadata decision before a steward reviews it and admits only verified records as precedent, but does not say who authorizes promotion or what a retrieved precedent may establish \[[25](#ref-Akhtar2026Contestable)\]. A threat-detection design leaves as a residual risk an analyst who copies one of its detections into a report that is later ingested \[[26](#ref-Evron2026AdversaryBrains)\] (Supplement S9.4 and S12.10).

C3 adds human release before reuse, limits a released conclusion to context or a hypothesis, and keeps dependence links. This design choice requires testing (E5 and E8, Section 9.1), and human approval does not guarantee truth (Supplement S12.10).

### 2.4 What the combined specification contributes

Payment providers’ public documentation already exposes parts of the first two requirements: one provider’s dashboard shows whether allowed transactions later drew a chargeback and lists blocked ones separately \[[27](#ref-Adyen2026RiskMonitoring)\], and Stripe warns that recent dispute rates can look low and records each scheduled query run’s data as-of time \[[28](#ref-Stripe2026DisputeAnalytics), [29](#ref-Stripe2026SigmaRun)\]. A governance synthesis for fraud risk decision systems specifies no outcome channels, query coverage record or release rule for reuse \[[30](#ref-Solozobov2026Synthesis)\] (Supplement S12.10).

Financial-sector audit documents and runtime-governance designs for financial agents partly parallel C2 and C3, but none requires human release before a conclusion is reused from memory (Supplement S9.3 and S12.10).

Two payment-agent preprints show why specification and operational benefit must be kept apart. One reports better detection than its scoring agent alone on a single non-public replay benchmark; in the other, on a small balanced synthetic sample, the agent was correct less often than thresholding its own classifier’s score \[[31](#ref-Tan2026SRFraud), [32](#ref-Sharma2026AuditableFraud)\]. Together they motivate comparing an agent with simpler alternatives given the same information (Supplement S12.10).

The focused comparison does not establish uniqueness or exhaustive coverage, and operational value depends on the evaluations in Section 9.

## 3. Deriving the specification from public evidence

The design starts from documented product capabilities and asks how an adversary could misuse each one. For each abuse mechanism, a way abuse can occur, it then identifies the records needed to distinguish the malicious explanation from plausible alternatives. Stripe’s public product catalog, roadmap and documentation define the illustrative scope; research, engineering accounts, incident reports and guidance supply the design premises.

The scope, read on 27 September 2026, contains 88 product and feature entries. A retained mechanism must target a documented capability, serve a plausible adversary goal and have supporting public evidence. The resulting inventory links 71 signals in 12 families to 61 of the 99 candidate mechanisms; Supplement S2 records every candidate’s disposition and how Stripe’s public job postings set priorities, and S3 the signals (Supplement S12.11). A crosswalk to MITRE’s Fight Fraud Framework checks the candidates for gaps (Section 9.2), and the signals are compared with three published schemas of the platform’s application programming interface (API) (Supplement S5).

The synthesis distinguishes sourced findings, design choices and hypotheses (Supplement S2.1). One author, assisted by AI models, made the mappings and coverage judgments, and agreement between independent human coders has not been measured. A model that took no part in the mapping, given a linking rule written afterward, made 49 of 52 sampled links and 70 that the paper lacks, so the links are a sourced subset, not a complete map (Supplement S3; Section 9.2).

The author used Anthropic Claude and OpenAI ChatGPT/Codex in the research. Where a result rests on models’ answers, the supplement names each model and its session conditions (S3, S4.4, S8 and S10.1). The models searched for and read the sources, proposed the mappings and comparison codes, ran the prior-work search, wrote the scripts, synthetic data and figures, and reviewed drafts. Every cited work was read in full, or, for a book or standard, the cited chapters; Supplement S1 records the version and passages for each and names the few parts not read, such as reference pages. The author read each cited work to the same depth, and the manuscript and supplement in full, more than once before this version was released. A check script recomputes the counts, lineage and arithmetic on every proposed change. The author decided what entered the paper. Model review is not independent human peer review.

## 4. From product activity to protective decisions

### 4.1 The platform and its participants

The proposed payment platform serves businesses, which serve end customers, through platform accounts or connected accounts under another business. People act for businesses through operator accounts, and software agents may hold delegated credentials; an end customer’s action is not automatically an action by the business or its operator (Supplement S12.12).

### 4.2 The path from records to action

Data pipelines collect telemetry and state records, map them to shared entity and field definitions and preserve their origins; storage and correlation services make them searchable by time and entity. Investigators use them to prepare intelligence (assessments intended to inform decisions), proposed detections and recommendations. Authorized people or accountable operational systems decide whether to change controls, which changes what later records can show (Figure 1).

Three feedback loops connect this work. **Investigative feedback** changes the next hypothesis or test within a case. **Organizational-learning feedback** makes released intelligence or tested procedures available to later cases as context. **Protective feedback** changes the platform through an authorized control or product decision. Their outputs require different authority and support different inferences.

The architecture separates three logical layers, called planes. They need not use separate databases. The **evidence plane** holds observations with their source, time and entities. Scores and control decisions belong here as observations of what a model concluded or a control did. Derived features belong here too, as values recomputable from recorded inputs; a feature computed over a cluster cites the cluster version it used, and the cluster itself remains a threat-knowledge item. A feature computed over a cluster that an agent proposed, or that depends on an agent output or released item, links back to that output or item and counts as dependent on it. The **structured threat-knowledge plane** holds revisable inferences, such as relationships between entities, groups of activity and conclusions with confidence and provenance. The **organizational-memory plane** holds released intelligence and tested lessons about procedure. These guide later work as hypotheses or context.

**Figure 1. From product records to protective decisions.** Investigation produces drafts. In the normal path, shown here, independent quality review precedes human release. Under Section 6.4, an authorized human may also decide urgent containment before review, without releasing the draft into organizational memory. Each resulting control decision records what the platform did, not whether the suspected abuse occurred.

![Figure 1: Product records, investigation, review, authorized decisions and feedback](FIGURES/FIG1_LOOP.svg)

Dependence must also survive indirect reuse. The interfaces that write labels, assessments, control decisions, detections and threat-knowledge items automatically link every agent output and released item open in the writer’s case or session; only a person with release authority may remove a link, and removal is logged. Intelligence that returns through an external feed links to the released item it came from (Supplement S12.12).

These records cannot independently corroborate the agent’s findings. The links capture only exposure the interfaces observe, so a missing link does not establish independence; detections that rely on agent-dependent labels are validated on external outcome channels or on cases worked without agent outputs (Supplement S12.12).

This separation cannot repair missing source data. An agent cannot retrieve telemetry never collected, reconstruct timing discarded by a pipeline, or establish an entity link without suitable identifiers.

### 4.3 Responsibilities and authority

Supplement S4 defines 24 responsibilities, which are functions, not teams. The systems that produce C1’s decision records sit outside them, and people keep tasking and release. The investigating agent may query permitted records and prepare intelligence, detection candidates, recommendations and proposed lessons, but cannot change accounts, payments or controls, certify its own output or release conclusions into organizational memory (Supplement S12.12).

## 5. Records an investigator can reason from

### 5.1 Separate observations from conclusions

The same principle applies to relationships. A shared payout destination is observed; common control is inferred. Attribution, identifying a particular actor behind the activity, is a stronger claim requiring further support. An earlier attribution remains historical context when retrieved in a new case.

The specification uses seven record classes (Supplement Figure S3.1). **Source observations** record events or reports at their source. **Normalized observations** map source records to common entity and field definitions while retaining provenance. **Derived features** compute values from recorded inputs for specified entities and time windows. **Model or risk outputs** record assessments and the identity and version of the model. **Control outcomes** record decisions, whether or not they were correct. **Analytical inferences** state conclusions drawn from evidence. **Finished intelligence**, also called released intelligence, is analysis approved for reuse.

A class describes meaning, not reliability. External knowledge, such as an exposed API key, is identified separately by source and type. Each normalized observation keeps its source and identifiers, lineage, event and learned times, environment and tenant scope (Supplement S12.2).

Supplement Table S3.1 organizes the signals by family and class, and S3 defines each signal and the inputs of every derived feature.

### 5.2 How abuse mechanisms motivate the records

Each group of abuse mechanisms motivates particular records; Supplement S3.1 gives the public evidence for each and its limits. This section keeps the records for outcome labels, on which C1 depends.

#### Labels need their reporting path

An outcome label can be missing because its report is late or because a control prevented the outcome. It can also be present and false. Payment-specific theoretical work distinguishes these problems and proposes estimation methods under assumptions \[[7](#ref-Dhama2026Causal)\]. The specification uses those distinctions to define records, without assuming that an estimator recovers hidden platform outcomes.

Each report keeps its type, source and attributed transaction or entity, with three times: when the outcome occurred, when it was reported and when it arrived. Its channel supplies a reporting window and clock-start event; the evaluation records separately its maturity period, how long it waits before reading a missing report as a negative. Every decision that may have shaped the report stays linked with its role, and each later status is a new record, so what the platform believed at each time can be reconstructed (Supplement S11.1).

An estimate that a report is false is a separate assessment, linked to the report with its producer and version; a report may be both late and false (Supplement S12.13).

### 5.3 Preserve meaning across stores, time and relationships

The investigation must be able to retrieve an observation, its interpretation and the decision it informed separately. Supplement Table S4.1 lists the properties each store must preserve.

**Write authority follows the record’s meaning.** Ingestion appends to the evidence plane. Correlation software and the agent may only propose threat-knowledge items, which a person or accountable process accepts, and only a person releasing a reviewed draft or a tested, reviewed lesson changes a claim in organizational memory (Supplement S12.13).

**Event time and learned time answer different questions.** A relationship added today with an earlier effective date was unavailable to yesterday’s decision. Revisions, external facts, graph membership and feature definitions therefore retain the versions used. A derived fact’s learned time is when that result became available to queries, not merely the latest availability of its inputs. It cannot precede any input’s learned time.

A decision’s reproducible snapshot logs the inputs used and keeps versions from which other then-available inputs can be reconstructed (Supplement S12.13).

**Evaluation time differs from decision time.** Later outcomes may evaluate an earlier prediction whose features remain fixed. The evaluation declares its outcome window and maturity period. Training and model selection use a separate cutoff: labels unavailable then cannot enter them. Applying the decision-time cutoff to evaluation labels would wrongly exclude the late outcomes being measured.

**Channel state differs from report presence and access.** For each affected item, channel and read time, the records distinguish an open channel, a temporary delay, a permanent closure and unknown state. A missing report counts as a negative only after a defined window that remained open and was fully covered, and only under the channel’s original meaning. Even then it is provisional, because network and bank rules can reopen a window. Inaccessible records do not erase a known channel state (Supplement S11.1).

**An entity link is not a claim of common control.** Each link keeps its source, its strength and plausible alternative explanations (Supplement S12.3).

### 5.4 What public schemas reveal

Most signals for which the comparison applies have at least a partial counterpart in the three published schemas, and a keyword search found none for the rest (Supplement S3, S5 and S12.13). These findings describe the inspected schemas, not Stripe’s private telemetry.

### 5.5 Privacy and operating constraints

Privacy and operating obligations constrain the specification: retention and deletion are set for each record class before collection, the agent-and-approval ledger holds references to regulated data rather than copies, and cross-business linking needs a stated purpose and authorization; the legal basis in a deployment is not determined here (Supplement S4.1 and S12.13).

## 6. How the agent investigates

This section answers RQ2, following one investigation from assignment to release; Section 6.3 also completes RQ1 with the agent’s analytical capabilities (Supplement Table S4.2).

### 6.1 Set the question and scope

A human assigns an investigative question or approves a standing task template that defines permitted data, entities, period, current period and outputs. Each run records the assignment, or the template and its version, that authorized it, and duplicate alerts are merged into cases before tasking.

Earlier intelligence may suggest a hypothesis or a first query, but several reports repeating one observation remain one source, and claims about current conduct require observations from the current period (Supplement S12.4).

### 6.2 Test explanations and interpret the query that ran

An investigation asks which observation would distinguish plausible explanations. The agent converts that question into a permitted query, such as reconstructing a timeline or following an entity link, after establishing what the available schemas and services mean.

The loop is **context → hypothesis → permitted test → observation → interpretation → revised hypothesis or conclusion**. It may stop at an inconclusive assessment when the observations cannot separate the remaining explanations.

A complete result with no rows establishes only that no accessible rows matched. It counts against a hypothesis when the suspected activity should have produced that observation and the records cover where it would appear. Other results require different interpretations. A partial result supports no conclusion about the uncovered data or period. A truncated result may contain useful matches but cannot establish a population total. A denied query records an authorization decision. An unavailable dataset means the intended test did not occur.

The gateway that enforces the agent’s scope (Section 6.5) attaches the coverage record, independently of the agent: what the query requested and evaluated, the as-of cutoff that limits it to facts already learned, and, for each source, how far event time and loading had progressed, known gaps, the retention horizon and any sampling, filtering or limits reached (Supplement S11.2).

Fixed rules derive complete, partial, truncated, denied or unavailable status from that record; several statuses may apply. The agent can interpret results but cannot alter coverage fields. An unrecorded gap can still make a result appear complete, so recorded completeness is not knowledge of every possible loss.

The rule checker (Section 6.4) and the quality reviewer read the full coverage record; the agent sees only what its scope allows, and the checker restricts absence claims accordingly (Supplement S12.4).

### 6.3 Capabilities and their boundaries

Supplement Table S4.2 lists the agent’s permitted capabilities. Every use is scoped, limited and logged; none grants operational authority. Entity links and labels require particular care. The agent retrieves each cluster’s membership rule and version and tests benign explanations, including shared proxies \[[33](#ref-Liu2018GEM)\]. Likewise, an absence of chargebacks is interpreted only after the decision gates, report times and transaction links are examined (Section 7.1; Supplement S12.4). A detection candidate states the behavior to detect, its inputs and an evaluation plan. That plan covers label provenance and how an adversary might adapt.

### 6.4 Check the claims, then authorize their use

A draft separates material claims from context; a claim is material when its falsity would change a recommendation, detection candidate or released statement about named entities. Each material claim cites supporting records with their classes, event intervals and root observations (the source observations they derive from), and lists retrieved records that count against it; the checker flags returned records the draft neither cites nor lists. A claim of absence also cites the query runs whose coverage supports it and, for an unreported outcome, each relevant channel’s state at the read time. A claim about current conduct needs, for each named entity, a current-period observation without a link to an agent output or released item; a score or control decision alone does not qualify (Supplement S11.2).

A checker outside the agent enforces these rules before quality review. It rejects substitution of organizational memory for observations and counts repeated records of one root observation once; that count is a lower bound, since extractions from one root can add information but no more than the root holds \[[34](#ref-Bara2026EpistemicSybil)\]. Distinct roots need not be independent: shared sources, producers and causes still need review. A record without a named producer counts as dependent (Supplement S4 and S12.4).

Independent quality review then examines the cited records directly, weighs contradicting evidence and alternative explanations, and checks attribution; when volume forces sampling, claims about named entities are still checked in full. Independence is a hypothesis, not a property of a model name: separate sessions may share errors through common weights \[[34](#ref-Bara2026EpistemicSybil)\], and E6 and E8 measure whether review catches attacks and planted errors (Supplement S12.4).

Normal release follows quality review. The release decision records the person, the exact version, the claims with the confidence stated for each, scope, expiry and reviewer findings, and preserves the assessment’s uncertainty. Human release is itself exposed to automation bias and to the fall in detection when errors are rare \[[35](#ref-ParasuramanManzey2010), [36](#ref-Wolfe2005Rare)\] (Supplement S12.4).

Urgent containment has a narrower route. An authorized on-call human may approve a reversible action, such as a payout pause or API-key restriction, within minutes; quality review follows, and the draft does not enter organizational memory this way. Reversible actions can still interrupt service, so outage-class actions require notification and a restoration path (Supplement S11.2).

Human review also creates a capacity limit: at an assumed 30 minutes per draft, 20 drafts a day need 10 hours of review. Expired drafts are discarded, not released automatically, and E5 measures whether the agent’s contribution justifies this work (Supplement S12.4).

### 6.5 Protect the investigation from its inputs

Content the agent reads, such as storefront pages, refund evidence, retrieved documents and tool results, can carry injected instructions \[[37](#ref-Greshake2023)\]. The architecture treats it as data with no authority: the gateway enforces task and tenant scope, least privilege, the allowed tools, query limits and outbound-traffic restrictions, which constrain action even if hostile input influences reasoning (Supplement S12.5).

Approvals bind to the exact operation reviewed, proposed lessons stay outside organizational memory until tested and released, and outbound traffic is restricted (Supplement S11.3). The threat model has four attacker positions, up to an insider with release authority, whose false release can be detected and limited but not prevented. One consequential attack produces a plausible but false benign explanation, which human release alone does not defeat (Supplement S12.5).

Released benign assessments and exonerating lessons therefore expire on a fixed date, or earlier when their evidence or cluster membership changes. They are re-tested against independent counterexamples from closed cases or reviewers who did not write the lesson. Labels, assessments and decisions informed by them retain links so they can be revisited after expiry or retraction.

## 7. Interpreting feedback after protective decisions

This section answers RQ3 for the two feedback loops of Section 4.2 that leave the case: protective feedback, which changes the platform and so the evidence available afterwards (Sections 7.1 and 7.2), and organizational-learning feedback (Section 7.3).

### 7.1 Separate delay, observability and report truth

A control changes both activity and the evidence later available about it. Blocking a payment prevents that attempt from completing; holding a payout may delay it. The absence of a later outcome therefore cannot be interpreted without the decision that shaped its channel.

C1 keeps three questions separate (Figure 2): **Could a report still arrive? Could this outcome occur under the decision taken? Is the report true?** Their answers can depend on one another. A report may be late and false, while a control may close one channel and leave another open.

**Figure 2. How decisions shape later evidence.** Delay concerns report arrival; unobservability concerns outcomes a decision prevents; false reports concern truth. Separate fields preserve these distinctions, while evaluation must justify their joint assumptions. Corrected intelligence and tested lessons return through review and release.

![Figure 2: Decisions, delayed reports, outcomes made unobservable by controls and false reports](FIGURES/FIG2_FEEDBACK.svg)

#### Delay: a report has not arrived yet

A deployed payment-fraud system trains on user fraud reports that arrive after the transaction \[[5](#ref-Cao2019TitAnt)\], and a delay model can separate a pending outcome from a negative after enough time \[[9](#ref-Chapelle2014Delayed)\]. Reading immature negatives as final can reverse a comparison: Stripe’s engineers rolled back a fraud model whose measured performance fell below the earlier model’s as more fraud reports arrived \[[38](#ref-Drapeau2026ScalingRadar)\] (Supplement S12.6).

The records preserve arrival time, channel clocks and the evaluation’s maturity choice. A late report may evaluate an earlier fixed prediction. It must not enter that prediction’s features or a training run whose cutoff preceded its availability.

#### Observability: the decision changed the possible outcome

A payment permanently declined before completion cannot generate a chargeback on that attempt. It may still produce a complaint or incident finding. A payout hold changes when funds move, not when a dispute can arrive.

Network and bank rules set each channel’s window, its clock-start event and whether it adjudicates a report’s truth; on bank-debit rails, a dispute inside the no-questions window is honored without adjudication \[[39](#ref-Stripe2026SEPADebit), [40](#ref-Stripe2026ACHTerms)\]. Each channel record therefore names its rail, its clock-start event and whether it adjudicates truth, and records the decision’s effect on it: closed, delayed, changed in meaning, none or unknown (Supplement S11.4 and S12.6).

#### Truth: the report may be wrong

Bad-faith disputes and fabricated refund evidence can make the adversary a source of outcome labels \[[7](#ref-Dhama2026Causal), [41](#ref-Zhang2026Refund)\], and business-reported decisions that train a provider’s models may carry that business’s errors \[[42](#ref-Stripe2026CAE)\]. Report type and source therefore stay attached to the label, and any judgment that it is false is a separate assessment with its own provenance (Supplement S12.6).

#### What the records permit an evaluation to estimate

Selective-label methods and causal analysis require more than the outcome field \[[1](#ref-Lakkaraju2017Selective), [2](#ref-Kilbertus2020Fair), [4](#ref-HernanRobins2020)\].

An observational evaluation must define its target population, the decisions it compares and the outcome, then justify consistency, conditional exchangeability, overlap and no interference \[[4](#ref-HernanRobins2020)\]. The records support examining these assumptions; they do not validate an estimator or the bounds in theoretical payment models \[[7](#ref-Dhama2026Causal), [8](#ref-Dhama2026Limits)\] (Supplement S7).

Outcomes hidden by deterministic blocks support ranges, not a recovered comparison. With true resolved labels and no interference, if *m* of *n* attempts were blocked, and *k* allowed attempts are known fraud and *u* are unresolved, the share of these *n* that would be fraud if allowed lies between *k*/*n* and (*k* + *m* + *u*)/*n*.

Interference, delay and false reports add assumptions of their own (Supplement S7 and S12.6).

These assumptions are joint. Allowed payments may receive chargebacks while blocked items receive investigator labels or complaints, with different delays and clocks. Separate fields make these differences visible; they do not make the observation processes independent.

#### Attribution and resolution change measured ratios

FTC complaints allege tactics that change measured ratios, such as spreading activity across accounts and refunding on pre-dispute alerts \[[43](#ref-FTC2020FirstData)–[45](#ref-FTC2025Paddle)\]. The records therefore link each report to its transaction and keep each alert and its resolution; a lower chargeback ratio after alert resolution does not establish less abuse (Supplement S12.6).

### 7.2 Measure control errors and user costs separately

A known control decision can have unknown correctness. Published cohort error rates, such as identity-verification products’ false negative rates \[[46](#ref-Fatima2024)\], cannot directly serve as probabilities that an individual platform decision is wrong (Supplement S12.7).

The specification links a control decision to a correctness review where available and separately to population error estimates, each with its version, cohort, outcome window, denominator, uncertainty and scope; evaluation weighs detection gain against legitimate-user cost. Unknown, not-assessed and failed-open states (a check that failed and let the activity proceed) remain distinct from low risk \[[47](#ref-Stripe2026PAYG)\].

Controls need retesting as adversaries adapt \[[48](#ref-Meltzer2025)\], and test, replay and emulation records are marked when created and kept out of production labels, intelligence and lessons unless authorized for evaluation (Supplement S12.7).

### 7.3 Correct conclusions and test lessons before reuse

New evidence may require correcting or retracting released intelligence; the correction links to the original and repeats review and release. A reusable procedure becomes a proposed lesson that is tested against counterexamples, reviewed and released for a defined scope, and monitored; lessons that exonerate expire and are re-tested. Because planted or mistaken entries can steer later work \[[49](#ref-Dash2026), [50](#ref-Xiong2026MemoryManagement)\], a validated lesson guides procedure and is never evidence that the suspected activity occurred in the current case (Supplement S12.7).

## 8. Hypothetical investigations and public cases

Two traces apply the specification to fixed hypothetical observations; Supplement S6 gives each trace’s reasoning, records and arithmetic.

### 8.1 Trace A: an exposed key and a changed payout destination

A repository scan finds a publicly visible API key, and a human asks whether it enabled account compromise and payout redirection.

### 8.2 Trace B: linked storefronts and dispute activity

A risk assessment and a rejected application identify similar storefronts, and a human asks whether newly onboarded merchant accounts form an operation structured to evade dispute monitoring.

### 8.3 What retaining the context changes

Supplement Table S12.2 sets out five conclusions, each isolating one requirement: a partial baseline leaves the onset of misuse inconclusive, and learned time keeps a link learned later out of a frozen assessment (C2); a blocked payout’s return channel is closed, not negative, and transaction links restore an account’s chargebacks (C1); and an earlier released assessment adds no independent corroboration (C3). Omission removes information needed to rule an error out; it does not force one.

That context costs storage, query work, controlled cross-account access and investigator time. E1 tests the first two of these conclusions, E9, E3 and E8 the next three, and E5 the human work the agent creates; Section 8.4 estimates storage and query cost on synthetic data (Supplement S12.14).

### 8.4 Where to start and what it costs

A platform that already logs decisions, payments and disputes can start with the records behind Supplement Table S12.2 (Supplement S12.8). On one million synthetic payments with two outcome channels each, C1’s records took 1.7 GB as JSON, and reading one payment’s fraud-chargeback state took a median of 17 microseconds; a query run’s coverage record took about 900 bytes (Supplement S4.3, S4.4 and S12.8). These tests ran on one machine and do not estimate a platform’s costs. Reviewer time is not measured.

### 8.5 Public cases: two replays, 14 complaints and three court records

Two FTC complaints were rebuilt as synthetic outcome records from the patterns and rates they allege, with illustrative monitoring rules and assumed volumes and delays (Supplement S10) \[[43](#ref-FTC2020FirstData), [44](#ref-FTC2019Allied)\]. Complaint content is allegation; the replays test record design, not detection. Padded sales look like clean payments, and accounts with no recorded shared attribute cannot be linked (Supplement S12.9).

In the first replay, a view over recorded links flags the eight related accounts from about 350 captures per account a period, where the account view needs about 2,500 per account, but it also flags the modeled legitimate groups in at least 98 percent of runs at report rates of 1.75 to 3 percent, so it belongs beside the account view. In the second, one account reaches the chargeback rule’s monthly floor only at about 4,000 payments a month if a fifth of reported payments are refunded first, against 185 modeled (Supplement Figure S12.1). In 14 FTC pleadings against payment providers, coded by two language models with three more ruling on differences and no human coder or recheck of agreed marks, the five tactics the records could expose are alleged in 5 to 12 and padding, which they cannot expose, in 4; all 14 allege that a defendant saw warning signs and kept processing. An allegation does not show that a record would have exposed the conduct. Three court records describe most of those tactics and bound the claim: in each, a processor had the information or ran the conduct (Supplement S12.9).

### 8.6 What AI models conclude from the two traces

Eight AI models from two vendors answered written versions of Traces A and B, 30 sessions per model and condition (Supplement S8). In 32 comparisons planned in advance between records modeled on what providers already document (Section 2.4) and the C1 to C3 records, errors against a fixed answer key were more frequent with current-practice records in 4, less frequent in 2 and not shown to differ in 26, after correction for multiple tests. The key is not a validated measure: both reversals are on a learned-time question that an earlier visible burst also answers, and two of the four favorable pairs count “silence is weak evidence” as an error where no reporting window is defined, an answer not shown to be wrong. The models are not investigators, and the cases do not show how often such errors occur (Supplement S12.14).

## 9. Evaluating the specification

### 9.1 Questions, comparisons and failure criteria

The specification is worthwhile only if its added records and safeguards improve investigation enough to justify their cost. The plan separates the records from the agent: E3 and E9 test records without it, and E5 tests its benefit. Supplement S7.1 gives each hypothesis, design, primary measure and proposed failure criteria. E1, E3, E8 and E9 are confirmatory; the others are exploratory, and no confirmatory test isolates the field for false reports (Supplement S12.15).

- **E1, coverage and learned time** (confirmatory): do these records reduce unsupported conclusions without losing correct ones?
- **E3, report linkage and cluster monitoring** (confirmatory): does the network’s monthly rule applied to linked clusters flag evasion earlier than account-level monitoring?
- **E5, agent benefit:** with the same information, does the agent with human review match or improve on well-equipped investigators’ confirmed findings per reviewer hour, without materially more errors?
- **E8, release gate** (confirmatory): does it catch planted wrong drafts, including drafts resting only on released items, at realistic volume and error prevalence, with reviewers unaware which are planted, and at what reviewer time?
- **E9, channel states** (confirmatory): do they reduce the absolute error of evaluation results against a mature holdout reference, compared with the best reading without them (each rail’s standard window, blocked attempts excluded)?
- **E2, E4, E6 and E7** (exploratory) cover the assumptions needed for unobserved outcomes, harm to legitimate users, safeguards against adaptive attackers, and lesson reuse, negative transfer and poisoning (Supplement S12.15).

Every evaluation uses an as-of cutoff on the information each method may use, outcomes decided blind under rules set in advance, a stated treatment of labels shaped by control decisions, and marked test records. No test measures the records’ storage, query or access cost, so passing would not show that they justify it. E1, E5 and E8 study identifiable staff, and E8 requires a deception protocol; each needs ethics and privacy review before it starts (Supplement S7 and S12.15).

### 9.2 What the evidence can support

Supplement Table S12.1 sets each claim beside its evidence and what that evidence does not show. The weakest claims concern practice: the complaint counts and court records show what was alleged or described, not how often tactics occur or that a record would have helped, and no investigator has used the records.

A crosswalk to MITRE’s Fight Fraud Framework finds that 21 of its 110 in-scope techniques have no retained mechanism; fourteen of them are covered only by candidates outside the signal map (Supplement S2.2) \[[51](#ref-MITRE2026F3)\]. The prior-work comparison supports the specified distinctions, not priority for their individual components, and several of the closest precedents are 2026 preprints (Supplement S12.15).

**Rigor.** Rules and checkers were frozen before the second and third adversarial rounds, and the second model run was fixed in advance. The complaint sheet was fixed before coding, after three complaints had been read; the first receiver’s protocol was fixed before the full reading, after keyword searches of the report; and the note for the second was fixed before its filings were read. External validity is the main limit: synthetic records, model respondents and enforcement-selected cases. No payment system, account or private data was touched, and the supplement links the materials behind each model result (Supplement S12.15).

## 10. Conclusion

An investigation across payment products needs more than joined records: it must preserve why an outcome could be observed, what a query could see and whether apparent support comes from an earlier conclusion. The specification answers RQ1 with record classes, a store contract and C2’s coverage and learned-time records; RQ2 with an agent that tests explanations without operational authority, behind a gateway, a checker, independent quality review and C3’s human release; and RQ3 with C1’s decision-linked outcome channels and tested, released lessons.

The next test is operational value, which needs data this paper lacks. A platform or bank can audit a sample of its closed cases for the three failures and share counts only, with the kit of Supplement S7.1, and anyone can read a further court record under the protocol of Supplement S10.3. Results against the records are as useful as results for them.

## Use of generative AI

The author used Anthropic Claude and OpenAI ChatGPT/Codex in the research, as Section 3 describes, and for drafting and revision. The author takes responsibility for the content.

## Author and publication declarations

**Acknowledgments.** Thanks to Humza Akhtar (Section 2.3), Marc Bara (Section 6.4), Jiahong Dai (Sections 2.2 and 6.2), Brian Freeman (Section 2.3), Oleg Solozobov (Sections 2.1, 2.4, 5.2, 5.3 and 7.1) and Xuwei Tan (Sections 2.4 and 9.1) for feedback.

**Data and code availability.** The accompanying supplement provides the signal inventory, mappings, entity and interface records, source locators, schema pins and synthetic worked-example data. Reproduction scripts check the included counts, lineage and arithmetic and rebuild the documents. No private platform data, implementation of the proposed architecture or empirical system-evaluation code is supplied. Version 1.0 of these files is published with the preprint (https://doi.org/10.5281/zenodo.23772006); the working draft, with the files added since, and the review record are at https://github.com/matkowsky/payment-fraud.

**Funding.** This work received no funding.

**License.** Creative Commons Attribution 4.0 International (CC BY 4.0) applies to the author’s text, figures and supplement tables. The Stripe schema-derived components of two supplement tables remain under the MIT License, as THIRD_PARTY_NOTICES.md states.

**Ethics and confidentiality.** No human participants were involved. The paper uses only public sources, and no confidential information from any current or former employer was used.

**Competing interests.** The author previously worked for Microsoft and is seeking employment in security, fraud prevention, and trust and safety. The author has no current employment or consulting relationship. No company has received a draft of this work. The STIX 2.1 Errata 01 acknowledgments list the author, then at Microsoft, among participants of the OASIS Cyber Threat Intelligence Technical Committee; the paper cites the 2021 STIX 2.1 standard.

**Release status.** This is the working draft for version 1.1. It is not a published version and has not been peer reviewed. Version 1.0 is dated 29 October 2026.

## References

<div id="refs" class="references csl-bib-body hanging-indent" entry-spacing="1">

<div id="ref-Lakkaraju2017Selective" class="csl-entry">

\[1\] H. Lakkaraju, J. Kleinberg, J. Leskovec, J. Ludwig, and S. Mullainathan. 2017. The Selective Labels Problem: Evaluating Algorithmic Predictions in the Presence of Unobservables. *Proceedings of the 23rd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining*, pp. 275–284. <https://doi.org/10.1145/3097983.3098066>.

</div>

<div id="ref-Kilbertus2020Fair" class="csl-entry">

\[2\] N. Kilbertus, M. Gomez-Rodriguez, B. Schölkopf, K. Muandet, and I. Valera. 2020. Fair Decisions Despite Imperfect Predictions. *Proceedings of the Twenty Third International Conference on Artificial Intelligence and Statistics*, 108, pp. 277–287. <https://proceedings.mlr.press/v108/kilbertus20a.html>.

</div>

<div id="ref-Bottou2013Counterfactual" class="csl-entry">

\[3\] L. Bottou, J. Peters, J. Quiñonero-Candela, D. X. Charles, D. M. Chickering, E. Portugaly, D. Ray, P. Simard, and E. Snelson. 2013. Counterfactual Reasoning and Learning Systems: The Example of Computational Advertising. *Journal of Machine Learning Research*, 14(101), pp. 3207–3260. <https://jmlr.org/papers/v14/bottou13a.html>.

</div>

<div id="ref-HernanRobins2020" class="csl-entry">

\[4\] M. A. Hernán and J. M. Robins. 2020. Causal Inference: What If. Boca Raton, Chapman & Hall/CRC. Chapters cited: 1, 2, 3, 7 and 19. Cited version: author-hosted revision (19 August 2026). <https://miguelhernan.org/whatifbook>.

</div>

<div id="ref-Cao2019TitAnt" class="csl-entry">

\[5\] S. Cao, X. Yang, C. Chen, J. Zhou, X. Li, and Y. Qi. 2019. TitAnt: Online Real-time Transaction Fraud Detection in Ant Financial. *Proceedings of the VLDB Endowment*, 12(12), pp. 2082–2093. <https://doi.org/10.14778/3352063.3352126>.

</div>

<div id="ref-DalPozzolo2017Fraud" class="csl-entry">

\[6\] A. Dal Pozzolo, G. Boracchi, O. Caelen, C. Alippi, and G. Bontempi. 2018. Credit Card Fraud Detection: A Realistic Modeling and a Novel Learning Strategy. *IEEE Transactions on Neural Networks and Learning Systems*, 29(8), pp. 3784–3797. <https://doi.org/10.1109/TNNLS.2017.2736643>.

</div>

<div id="ref-Dhama2026Causal" class="csl-entry">

\[7\] G. Dhama. 2026. Causal Label Recovery in Payment Networks. arXiv preprint 2605.29272v1. <https://arxiv.org/abs/2605.29272v1>.

</div>

<div id="ref-Dhama2026Limits" class="csl-entry">

\[8\] G. Dhama. 2026. The Fundamental Limits of Fraud Detection in Card Payment Networks: An Information-Theoretic Theory of Delayed, Censored, Corrupted, and Counterfactual Feedback. arXiv preprint 2605.27557v2. <https://arxiv.org/abs/2605.27557v2>.

</div>

<div id="ref-Chapelle2014Delayed" class="csl-entry">

\[9\] O. Chapelle. 2014. Modeling Delayed Feedback in Display Advertising. *Proceedings of the 20th ACM SIGKDD International Conference on Knowledge Discovery and Data Mining*, pp. 1097–1105. <https://doi.org/10.1145/2623330.2623634>.

</div>

<div id="ref-Solozobov2026DecisionTrace" class="csl-entry">

\[10\] O. Solozobov. 2026. Decision Trace Schema for Governance Evidence in Real-Time Risk Systems. arXiv preprint 2604.09296v1. <https://arxiv.org/abs/2604.09296v1>.

</div>

<div id="ref-Wu2026EvidenceCoverage" class="csl-entry">

\[11\] M. Wu, L. Wang, Y. Zhang, and J. Deng. 2026. Evidence Coverage for Intent-Bound Execution: Scope, Obligations, and Cutoff Reasoning. arXiv preprint 2610.01386v1. <https://arxiv.org/abs/2610.01386v1>.

</div>

<div id="ref-Snodgrass1986Temporal" class="csl-entry">

\[12\] R. Snodgrass and I. Ahn. 1986. Temporal Databases. *Computer*, 19(9), pp. 35–42. <https://doi.org/10.1109/MC.1986.1663327>.

</div>

<div id="ref-Wang2026TOKI" class="csl-entry">

\[13\] Z. Wang. 2026. TOKI: A Bitemporal Operator Algebra for Contradiction Resolution in LLM-Agent Persistent Memory. arXiv preprint 2606.06240v1. <https://arxiv.org/abs/2606.06240v1>.

</div>

<div id="ref-Dan2026Anamnesis" class="csl-entry">

\[14\] A. Dan. 2026. Anamnesis: An Authority-Preserving Runtime Contract for Persistent AI Memory. Zenodo preprint, Version 1.0, 16 August 2026. <https://zenodo.org/records/22118090>.

</div>

<div id="ref-Razniewski2011Completeness" class="csl-entry">

\[15\] S. Razniewski and W. Nutt. 2011. Completeness of Queries over Incomplete Databases. *Proceedings of the VLDB Endowment*, 4(11), pp. 749–760. <https://doi.org/10.14778/3402707.3402715>.

</div>

<div id="ref-W3C2013PROVDM" class="csl-entry">

\[16\] World Wide Web Consortium. 2013. PROV-DM: The PROV data model. W3C Recommendation. <https://www.w3.org/TR/2013/REC-prov-dm-20130430/>.

</div>

<div id="ref-OASIS2021STIX" class="csl-entry">

\[17\] OASIS. 2021. STIX Version 2.1. OASIS Standard. <https://docs.oasis-open.org/cti/stix/v2.1/os/stix-v2.1-os.html>.

</div>

<div id="ref-ODNI2015ICD203" class="csl-entry">

\[18\] Office of the Director of National Intelligence. 2015. Intelligence Community Directive 203: Analytic Standards. Directive. As amended by technical amendments through 21 January 2022. <https://archive.dni.gov/files/documents/ICD/ICD-203.pdf>.

</div>

<div id="ref-Dai2026Hearsay" class="csl-entry">

\[19\] J. Dai, Z. Yang, P. Shao, K. Ng, Z. Liu, C. Ju, Y. He, and B. Hu. 2026. Hearsay: Can an Auditor Trust the Record a Deployed Agent Harness Writes? arXiv preprint 2609.32495v1. <https://arxiv.org/abs/2609.32495v1>.

</div>

<div id="ref-Doyle1979TMS" class="csl-entry">

\[20\] J. Doyle. 1979. A Truth Maintenance System. *Artificial Intelligence*, 12(3), pp. 231–272. <https://doi.org/10.1016/0004-3702(79)90008-0>.

</div>

<div id="ref-Sumers2024CoALA" class="csl-entry">

\[21\] T. R. Sumers, S. Yao, K. Narasimhan, and T. L. Griffiths. 2024. Cognitive Architectures for Language Agents. *Transactions on Machine Learning Research*. <https://arxiv.org/abs/2309.02427v3>.

</div>

<div id="ref-Wang2026AgentTraces" class="csl-entry">

\[22\] Y. Wang, J. Zhang, Z. Wu, T. Cai, Z. Liu, Z. Sun, M. Dong, M. Zheng, Y. Duan, X. Yin, and Y. Zhu. 2026. From Agent Traces to Trust: A Survey of Evidence Tracing and Execution Provenance in LLM Agents. arXiv preprint 2606.04990v5. <https://arxiv.org/abs/2606.04990v5>.

</div>

<div id="ref-Qi2026GovMem" class="csl-entry">

\[23\] Y. Qi, X. Xu, and Y. Li. 2026. When Not to Write Memory: Governing False Promotion from Correlated Agent Traces. *2026 6th International Conference on Machine Learning and Intelligent Systems Engineering (MLISE)*, pp. 228–234. <https://doi.org/10.1109/MLISE70044.2026.11607557>.

</div>

<div id="ref-Brown2026Quipu" class="csl-entry">

\[24\] S. Brown. 2026. Quipu: A Governed Bitemporal Knowledge Graph Store. arXiv preprint 2608.16813v1. <https://arxiv.org/abs/2608.16813v1>.

</div>

<div id="ref-Akhtar2026Contestable" class="csl-entry">

\[25\] H. Akhtar and B. Freeman. 2026. Contestable Agents for Data Governance: Recording Human Stewardship of AI-Generated Metadata Across Structured and Unstructured Systems. arXiv preprint 2610.31553v1. <https://arxiv.org/abs/2610.31553v1>.

</div>

<div id="ref-Evron2026AdversaryBrains" class="csl-entry">

\[26\] G. Evron. 2026. Adversary Brains: Hypothesis-Based Logical Signatures for Threat Actor Detection with LLMs. arXiv preprint 2610.35624v1. <https://arxiv.org/abs/2610.35624v1>.

</div>

<div id="ref-Adyen2026RiskMonitoring" class="csl-entry">

\[27\] Adyen. 2026. Monitor risk performance. Adyen documentation. <https://docs.adyen.com/risk-management/dispute-and-fraud-monitoring>. Accessed 26 October 2026.

</div>

<div id="ref-Stripe2026DisputeAnalytics" class="csl-entry">

\[28\] Stripe. 2026. Disputes analytics. Stripe documentation. <https://docs.stripe.com/payments/analytics/disputes>. Accessed 26 October 2026.

</div>

<div id="ref-Stripe2026SigmaRun" class="csl-entry">

\[29\] Stripe. 2026. The Scheduled Query object. Stripe documentation. <https://docs.stripe.com/api/sigma/scheduled_queries/object>. Accessed 26 October 2026.

</div>

<div id="ref-Solozobov2026Synthesis" class="csl-entry">

\[30\] O. Solozobov. 2026. Governed Auditable Decisioning Under Uncertainty: Synthesis and Agentic Extension. arXiv preprint 2604.19112v2. Cited version: arXiv 2604.19112v2 (2026). <https://arxiv.org/abs/2604.19112v2>.

</div>

<div id="ref-Tan2026SRFraud" class="csl-entry">

\[31\] X. Tan, Y. Ma, and X. Zhang. 2026. SR-Fraud: An Outcome-Supervised Reflective LLM Agent Framework for Non-Stationary Payment Fraud Detection. arXiv preprint 2609.27287v1. <https://arxiv.org/abs/2609.27287v1>.

</div>

<div id="ref-Sharma2026AuditableFraud" class="csl-entry">

\[32\] R. Sharma. 2026. Toward Auditable Fraud Detection: Combining Graph Features, Model Explanations, and Agentic Case Investigation. arXiv preprint 2607.19266v1. <https://arxiv.org/abs/2607.19266v1>.

</div>

<div id="ref-Liu2018GEM" class="csl-entry">

\[33\] Z. Liu, C. Chen, X. Yang, J. Zhou, X. Li, and L. Song. 2018. Heterogeneous Graph Neural Networks for Malicious Account Detection. *Proceedings of the 27th ACM International Conference on Information and Knowledge Management*, pp. 2077–2085. <https://doi.org/10.1145/3269206.3272010>.

</div>

<div id="ref-Bara2026EpistemicSybil" class="csl-entry">

\[34\] M. Bara. 2026. Epistemic Sybil Resistance: Multiplying AI Agents Without Multiplying Evidence. arXiv preprint 2609.01873v1. <https://arxiv.org/abs/2609.01873v1>.

</div>

<div id="ref-ParasuramanManzey2010" class="csl-entry">

\[35\] R. Parasuraman and D. H. Manzey. 2010. Complacency and Bias in Human Use of Automation: An Attentional Integration. *Human Factors*, 52(3), pp. 381–410. <https://doi.org/10.1177/0018720810376055>.

</div>

<div id="ref-Wolfe2005Rare" class="csl-entry">

\[36\] J. M. Wolfe, T. S. Horowitz, and N. M. Kenner. 2005. Rare Items Often Missed in Visual Searches. *Nature*, 435, pp. 439–440. <https://doi.org/10.1038/435439a>.

</div>

<div id="ref-Greshake2023" class="csl-entry">

\[37\] K. Greshake, S. Abdelnabi, S. Mishra, C. Endres, T. Holz, and M. Fritz. 2023. Not What You’ve Signed Up For: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection. *Proceedings of the 16th ACM Workshop on Artificial Intelligence and Security*, pp. 79–90. Cited version: arXiv 2302.12173v2 (5 May 2023). <https://doi.org/10.1145/3605764.3623985>.

</div>

<div id="ref-Drapeau2026ScalingRadar" class="csl-entry">

\[38\] R. Drapeau and S. Samant. 2026. Scaling Radar: Fighting fraud with agent-assisted machine learning. Stripe developer blog. <https://stripe.dev/blog/scaling-radar-fighting-fraud-with-agent-assisted-machine-learning>. Accessed 26 October 2026.

</div>

<div id="ref-Stripe2026SEPADebit" class="csl-entry">

\[39\] Stripe. 2026. SEPA Direct Debit payments. Stripe documentation. <https://docs.stripe.com/payments/sepa-debit>. Accessed 25 October 2026.

</div>

<div id="ref-Stripe2026ACHTerms" class="csl-entry">

\[40\] Stripe. 2026. ACH Payment Terms. Stripe Legal. <https://stripe.com/legal/ACH>. Accessed 25 October 2026.

</div>

<div id="ref-Zhang2026Refund" class="csl-entry">

\[41\] S. Zhang, E. He, X. Zhan, S. He, R. Xiao, X. Yi, and H. Li. 2026. Generative AI-Enabled Refund Fraud in Chinese E-Commerce: Investigation on Merchants and Platform Workers. arXiv preprint 2606.03215v1. <https://arxiv.org/abs/2606.03215v1>.

</div>

<div id="ref-Stripe2026CAE" class="csl-entry">

\[42\] Stripe. 2026. Customer account evaluations. Stripe documentation. <https://docs.stripe.com/radar/customer-account-evaluations>. Accessed 19 October 2026.

</div>

<div id="ref-FTC2020FirstData" class="csl-entry">

\[43\] Federal Trade Commission. 2020. FTC v. First Data Merchant Services LLC, No. 1:20-cv-03867 (S.D.N.Y.), Complaint, ECF 1. US District Court, Southern District of New York. Filed complaint; related stipulated order and nonadmission terms identified in S1. <https://www.ftc.gov/system/files/documents/cases/first_data_filed_complaint.pdf>. Accessed 22 October 2026.

</div>

<div id="ref-FTC2019Allied" class="csl-entry">

\[44\] Federal Trade Commission. 2019. FTC v. AlliedWallet, Inc., No. 2:19-cv-04355 (C.D. Cal.), Complaint, ECF 24. US District Court, Central District of California. Filed complaint; related stipulated order and nonadmission terms identified in S1. <https://www.ftc.gov/system/files/documents/cases/alliedwallet_complaint_7-3-19.pdf>. Accessed 21 October 2026.

</div>

<div id="ref-FTC2025Paddle" class="csl-entry">

\[45\] Federal Trade Commission. 2025. FTC v. Paddle.com Market Limited, No. 1:25-cv-01886 (D.D.C.), Complaint, ECF 1. US District Court, District of Columbia. Filed complaint; related stipulated order and nonadmission terms identified in S1. <https://www.ftc.gov/system/files/ftc_gov/pdf/PaddleComplaintForPermanentInjunction,MonetaryJudgment,andOtherRelief.pdf>. Accessed 21 October 2026.

</div>

<div id="ref-Fatima2024" class="csl-entry">

\[46\] K. Fatima, M. Schuckers, G. Cruz-Ortiz, D. Hou, S. Purnapatra, T. Andrews, A. Neupane, B. Marshall, and S. Schuckers. 2024. A Large-Scale Study of Performance and Equity of Commercial Remote Identity Verification Technologies Across Demographics. *2024 IEEE International Joint Conference on Biometrics*, pp. 1–8. <https://doi.org/10.1109/IJCB62174.2024.10744432>.

</div>

<div id="ref-Stripe2026PAYG" class="csl-entry">

\[47\] Stripe. 2026. Pay-as-you-go abuse evaluation. Stripe documentation. <https://docs.stripe.com/radar/pay-as-you-go-abuse>. Accessed 19 October 2026.

</div>

<div id="ref-Meltzer2025" class="csl-entry">

\[48\] J. Meltzer and V. Chadalapaka. 2025. How Stripe Radar responded to a new wave of card testing. Stripe blog. <https://stripe.com/blog/how-stripe-radar-responded-to-a-new-wave-of-card-testing>. Accessed 21 October 2026.

</div>

<div id="ref-Dash2026" class="csl-entry">

\[49\] P. Dash, T. Ge, A. Jain, T. Shah, and Z. Shang. 2026. From Untrusted Input to Trusted Memory: A Systematic Study of Memory Poisoning Attacks in LLM Agents. arXiv preprint 2606.04329v2. <https://arxiv.org/abs/2606.04329v2>.

</div>

<div id="ref-Xiong2026MemoryManagement" class="csl-entry">

\[50\] Z. Xiong, Y. Lin, W. Xie, P. He, Z. Liu, J. Tang, H. Lakkaraju, and Z. Xiang. 2026. How Memory Management Impacts LLM Agents: An Empirical Study of Experience-Following Behavior. *Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers)*, pp. 623–645. <https://doi.org/10.18653/v1/2026.acl-long.27>.

</div>

<div id="ref-MITRE2026F3" class="csl-entry">

\[51\] MITRE Center for Threat-Informed Defense. 2026. Fight Fraud Framework (F3), version 1.3. GitHub. Released 18 November 2026. <https://github.com/center-for-threat-informed-defense/fight-fraud-framework/tree/d264474>. Accessed 20 November 2026.

</div>

</div>
