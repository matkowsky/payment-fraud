# Threat Analytics Across Payment Products: Evidence Requirements for Agent Investigations

Jonathan Matkowsky

New York, New York. Correspondence: Jonathan@matkowsky.com

17 December 2026 · Accepted working draft for version 1.1 · Not published · Not peer reviewed

## Abstract

Abuse of a payment platform can cross products and accounts, and the platform’s own protective decisions change which outcomes can later be observed. A blocked payment cannot produce a chargeback; an incomplete search cannot establish absence; a reused conclusion cannot corroborate itself. This paper specifies the records an AI agent needs to investigate such cases under human authority, in three requirements. First, each outcome record links to the control decision that may have shaped it, with separate fields for reporting delay, outcomes the decision made unobservable, and false reports. Second, a gateway outside the agent records what each query covered, and every fact keeps when it happened and when the system learned it. Third, a person must release a conclusion before it enters organizational memory, where it serves only as a hypothesis or context.

Draft schemas, 29 cross-record rules and two reference checkers make the requirements testable; three adversarial rounds give the rules weak support. Synthetic replays of two FTC complaints show what the records expose and miss, a model-coded count shows which tactics 14 complaints allege, and three court records mark a limit. The specification synthesizes established methods and recent agent-governance designs. The architecture has not been built, no private data were used, and no practitioner has reviewed it.

**Keywords:** payment fraud, abuse investigation, threat intelligence, selective labels, agent memory, provenance, human oversight

## 1. Introduction

An investigation asks whether a card payment attempt drew a fraud chargeback. An AI agent queries the platform’s feed of outcome reports for the attempt’s reporting window, 4 February to 4 June 2026. The query covers the whole window and returns nothing. The agent drafts the conclusion that no fraud chargeback arrived, citing the query and a reading of the chargeback channel that shows its window closed with no report. A person releases it into the platform’s memory, where later investigations can read it. Remove one group of records at a time, and the rest can no longer tell this history from another that calls for a different conclusion (Supplement S4.4 gives each pair). Without the control decision and the chargeback channel’s state (C1), the absence seems to count against fraud; in the other history the platform blocked the attempt, so no chargeback could arrive. Without the query’s coverage (C2), the empty result seems to cover the whole window; in the other history the report feed was loaded only to 20 May. Without the release decision (C3), an earlier conclusion in memory seems reusable; in the other history no person released it.

Connecting more data is not enough: the connections must preserve what each record can establish. A payment log records activity, a risk score a model’s assessment, a control decision what the platform allowed, blocked or restricted, and an outcome label a reported result that may arrive late or be wrong. When these distinctions disappear, an investigation can mistake a decision for proof, an unobservable outcome for a benign one, or repeated analysis for corroboration. Recent agent-memory and decision-record designs address two or three of these failures in part (Section 2), but one investigation across payment products can meet all three, so its records must keep all three visible together.

This paper specifies records for threat analytics: investigation that connects product activity to intelligence, proposed detections and control recommendations, then learns from later outcomes. The setting is a payment platform offering several products to businesses and their end customers. The investigator is an AI agent: software that uses a language model to choose queries and interpret their results. It works within human-assigned tasks and enforced access limits. It can investigate and recommend; authorized people or accountable operational systems decide what happens to accounts, payments and controls.

The design addresses three research questions. **RQ1:** What records and analytical capabilities support investigation across payment products while preserving the meaning of observations and outcomes? **RQ2:** How can an agent test explanations and prepare useful outputs while people retain review, release and operational authority? **RQ3:** How can later outcomes and reusable lessons inform investigation without concealing the effects of controls or recycling conclusions as evidence?

The contribution is three requirements on the investigation’s records:

**C1** links outcomes to decisions. An outcome channel is a route, such as a chargeback, by which an outcome can be reported. Each outcome record links to the control decision that may have shaped it, and to the status of each channel that the decision closed, delayed or changed. Late reports, outcomes that a control made unobservable, and false reports occupy separate fields. An evaluation can then state the joint assumptions it needs about delay, observability and report truth, each of which may depend on the decision (Section 7).

**C2** records query coverage and learned time. Query coverage is what a query actually covered: the data and period it examined, and whether its result was complete. Learned time is when a fact became available to the system’s queries. Every query passes through a gateway, a checkpoint outside the agent, which records its coverage. Every fact keeps both when it happened and when the system learned it (Sections 5.1, 5.3 and 6.2).

**C3** requires human release before promotion into organizational memory. No agent output enters the evidence plane, which stores observations, as evidence of the activity under investigation (Sections 4.2 and 5.3). A person releases a conclusion into organizational memory, where it serves only as a hypothesis or context. Any record that an agent output informed, including one written while the output was open to its writer, links back to that output and counts as dependent, not as independent corroboration (Sections 4.2, 6.4 and 7.3).

The requirements work together. C1 identifies which outcomes the platform’s decisions left observable. C2 establishes what an investigation examined and could have known. C3 prevents the resulting interpretation from returning as independent support for itself. A record can satisfy one requirement and still mislead an investigation through a failure of another (Section 8.3).

Draft schemas, 29 cross-record rules and two checkers make the requirements’ structure and timing testable. In three rounds, language models wrote histories meant to break a requirement; they are not a sample. Revised on round 1’s 15, the frozen rules let 10 of round 2’s 12 through, seven through new gaps, and rejected two legitimate histories; revised again, they rejected 11 of 13 in round 3, two by outcome rules that round did not test, one passing under a stated limit and one exposing a checker fault, since fixed. The testers differ, so the gain cannot be credited to revision alone, and the rounds give the rules weak support (Supplement S4.4). Two hypothetical investigations, replays of two FTC complaints and a count of tactics alleged in 14 complaints apply the records. Three court records describe most of those tactics and mark a limit (Section 8). Supplement S12 gives further detail for each section, under headings that name it.

## 2. Relationship to prior work

The three requirements combine established ideas in a specific setting. Supplement S9 gives the extended comparison, and S1 source passages, publication status and a 50-source requirements matrix.

### 2.1 Decisions shape the outcomes used to judge them

When a decision determines which cases receive outcome labels, evaluation faces the selective labels problem \[[1](#ref-Lakkaraju2017Selective),[2](#ref-Kilbertus2020Fair)\]. Counterfactual analysis is most direct when logged decisions were randomized with known probabilities, so that each sample can be reweighted to estimate average outcomes under another decision rule \[[3](#ref-Bottou2013Counterfactual)\].

Payment research addresses delayed, missing and false fraud reports, and how alert-driven review biases training data \[[4](#ref-Cao2019TitAnt)–[7](#ref-Dhama2026Limits)\]; Chapelle’s advertising model treats a click with no conversion yet as unlabeled rather than negative \[[8](#ref-Chapelle2014Delayed)\]. Decision-support research on financial fraud mostly builds classifiers \[[9](#ref-Ngai2011Fraud)\], noting for example that labels arrive late from offline checks and customers while high-scoring transactions are aborted \[[10](#ref-VanVlasselaer2015APATE)\]; C1 records such properties for each decision and channel. Two recent design preprints come closest to C1’s record. The Decision Event Schema seals each decision record and appends facts learned later, such as ground truth, as linked records \[[11](#ref-Solozobov2026DecisionTrace)\]. An execution-coverage model links records to decisions and distinguishes refused execution branches from late reports \[[12](#ref-Wu2026EvidenceCoverage)\]. C1 applies these ideas to several outcome channels at once, recording what each decision closed, delayed or changed for each channel and read time; it keeps the decision as the unit of record and could extend the Decision Event Schema rather than replace it.

### 2.2 Evidence depends on coverage, time and origin

Temporal databases distinguish when a fact held from when it was stored \[[13](#ref-Snodgrass1986Temporal)\], and agent-memory designs retain the same two kinds of time \[[14](#ref-Wang2026TOKI),[15](#ref-Dan2026Anamnesis)\]. Research on incomplete databases relates the completeness of a query answer to which data are known to be complete \[[16](#ref-Razniewski2011Completeness)\]. C2 combines explicit query coverage with learned time, recorded by a gateway outside the agent.

The W3C PROV data model expresses the derivation of one entity from another \[[17](#ref-W3C2013PROVDM)\]. STIX separates observed data from intelligence assertions and opinions \[[18](#ref-OASIS2021STIX)\], and US intelligence analytic standards ask analytic products to distinguish underlying information from assumptions and judgments \[[19](#ref-ODNI2015ICD203)\]. The agent’s own account of its work cannot establish what its tools actually examined; independently written run records are the relevant precedent \[[20](#ref-Dai2026Hearsay)\].

### 2.3 Released conclusions remain conclusions

Truth-maintenance research records the support for conclusions and revises them when that support changes \[[21](#ref-Doyle1979TMS)\]. A conceptual framework for language agents separates working, episodic, semantic and procedural memory \[[22](#ref-Sumers2024CoALA)\], and a survey argues that agent memory should keep raw observations, extracted facts and inferred items apart, with derivation links \[[23](#ref-Wang2026AgentTraces)\]. Together these establish substantial precedent for C3.

The closest designs differ in who authorizes reuse and what a reused item can establish. Anamnesis needs a separately recorded grant, not necessarily from a human, before a model-derived claim gains authority \[[15](#ref-Dan2026Anamnesis)\]; GovMem permits automatic promotion or human review \[[24](#ref-Qi2026GovMem)\]; and Quipu’s write gate requires human approval only under some policies \[[25](#ref-Brown2026Quipu)\]. A data-governance preprint commits no agent-proposed metadata decision before a steward reviews it and admits only verified records as precedent, but does not say who authorizes promotion or what a retrieved precedent may establish \[[26](#ref-Akhtar2026Contestable)\] (Supplement S9.4). C3 adds human release before reuse, limits a released conclusion to context or a hypothesis, and keeps dependence links. This design choice requires testing (E5 and E8, Section 9.1), and human approval does not guarantee truth.

### 2.4 What the combined specification contributes

Payment providers’ public documentation already exposes parts of the first two requirements: one provider’s dashboard shows whether allowed transactions later drew a chargeback and lists blocked ones separately \[[27](#ref-Adyen2026RiskMonitoring)\], and Stripe warns that recent dispute rates can look low and records each scheduled query run’s data as-of time \[[28](#ref-Stripe2026DisputeAnalytics),[29](#ref-Stripe2026SigmaRun)\]. A governance synthesis for fraud risk decision systems specifies no outcome channels, query coverage record or release rule for reuse \[[30](#ref-Solozobov2026Synthesis)\].

Two payment-agent preprints show why an agent must be compared with simpler alternatives given the same information: one reports better detection than its scoring agent alone on a single non-public replay benchmark; in the other, on a small balanced synthetic sample, the agent was correct less often than thresholding its own classifier’s score \[[31](#ref-Tan2026SRFraud),[32](#ref-Sharma2026AuditableFraud)\].

## 3. Deriving the specification from public evidence

This is design-science research, which builds and evaluates artifacts for an identified problem \[[33](#ref-Hevner2004Design)\]. The artifact is a specification: record classes and requirements (constructs), record schemas (a model), 29 cross-record rules (methods) and two reference checkers (a partial instantiation). In Peffers et al.’s process \[[34](#ref-Peffers2007DSRM)\], the work starts from objectives for a solution (C1 to C3); Section 8 demonstrates use on problem instances and Section 9 plans evaluation. In FEDS terms \[[35](#ref-Venable2016FEDS)\], evaluation so far is artificial and formative. The main remaining risk, whether investigators benefit, calls for naturalistic evaluation with real people, systems and settings, the step Section 10 names.

The design starts from documented product capabilities and asks how an adversary could misuse each one. For each abuse mechanism, a way abuse can occur, it then identifies the records needed to distinguish the malicious explanation from plausible alternatives. Stripe’s public catalog, roadmap and documentation define the illustrative scope, an instance rather than a sample: sources on other payment systems report the properties behind the three failures (Sections 2.1 and 2.4), but fit to other platforms is untested. Research, engineering accounts, incident reports and guidance supply the design premises.

The scope, read on 27 September 2026, contains 88 product and feature entries. A retained mechanism must target a documented capability, serve a plausible adversary goal and have supporting public evidence. The resulting inventory links 71 signals in 12 families to 61 of the 99 candidate mechanisms, and 20 low-priority candidates were not reviewed; Supplement S2 records every candidate’s disposition and how Stripe’s public job postings set priorities, and S3 the signals. Of the 39 signals for which the comparison applies, 32 have at least a partial counterpart in three published schemas of Stripe’s application programming interface (API), and a keyword search found none for 7 (Supplement S3 and S5); this describes the schemas, not Stripe’s private telemetry.

The synthesis distinguishes sourced findings, design choices and hypotheses (Supplement S2.1). One author, assisted by AI models, made the mappings and coverage judgments, and agreement between independent human coders has not been measured. A model that took no part in the mapping, given a linking rule written afterward, made 49 of 52 sampled links and 70 that the paper lacks, so the links are a sourced subset, not a complete map (Supplement S3; Section 9.2).

The author used Anthropic Claude and OpenAI ChatGPT/Codex in the research; where a result rests on models’ answers, the supplement names each model and its session conditions (S3, S4.4, S8 and S10.1). The models searched for and read the sources, proposed the mappings and comparison codes, ran the prior-work search, wrote the scripts, synthetic data and figures, and reviewed drafts. Every cited work was read in full, or, for a book or standard, the cited chapters; Supplement S1 records the version and passages for each and names the few parts not read, such as reference pages. The author read each cited work to the same depth, and the manuscript and supplement in full, more than once before this version was released. A check script recomputes the counts, lineage and arithmetic on every proposed change, the author decided what entered the paper, and model review is not independent human peer review.

## 4. From product activity to protective decisions

### 4.1 The platform and its participants

The proposed payment platform serves businesses, which serve end customers, through platform accounts or connected accounts under another business. People act for businesses through operator accounts, and software agents may hold delegated credentials; an end customer’s action is not automatically an action by the business or its operator.

### 4.2 The path from records to action

Data pipelines collect telemetry and state records, map them to shared entity and field definitions and preserve their origins; storage and correlation services make them searchable by time and entity. Investigators use them to prepare intelligence (assessments intended to inform decisions), proposed detections and recommendations. Authorized people or accountable operational systems decide whether to change controls, which changes what later records can show (Figure 1).

Three feedback loops connect this work: **investigative feedback** changes the next test within a case, **organizational-learning feedback** makes released intelligence or tested procedures available to later cases as context, and **protective feedback** changes the platform through an authorized decision. Each needs different authority and supports different inferences.

The architecture separates three logical layers, called planes, which need not use separate databases. The **evidence plane** holds observations with their source, time and entities. Scores and control decisions belong here as observations of what a model concluded or a control did, and derived features as values recomputable from recorded inputs; one that depends on an agent output, released item or agent-proposed cluster links back to it and counts as dependent. The **structured threat-knowledge plane** holds revisable inferences, such as relationships between entities, groups of activity and conclusions with confidence and provenance. The **organizational-memory plane** holds released intelligence and tested lessons about procedure, which guide later work as hypotheses or context.

**Figure 1. From product records to protective decisions.** Investigation produces drafts. In the normal path shown, independent quality review precedes human release; an authorized human may also decide urgent containment before review (Section 6.4), without releasing the draft into organizational memory. Each control decision records what the platform did, not whether the suspected abuse occurred. Drawn with generative AI (Section 3).

![Figure 1: Product records, investigation, review, authorized decisions and feedback](FIGURES/FIG1_LOOP.svg)

Dependence must also survive indirect reuse. The interfaces that write labels, assessments, control decisions, detections and threat-knowledge items automatically link every agent output and released item open in the writer’s case or session; only a person with release authority may remove a link, and removal is logged. Intelligence that returns through an external feed links to the released item it came from. These records cannot independently corroborate the agent’s findings. The links capture only exposure the interfaces observe, so a missing link does not establish independence; detections that rely on agent-dependent labels are validated on external outcome channels or on cases worked without agent outputs.

Supplement S4 defines 24 responsibilities, which are functions, not teams. The systems that produce C1’s decision records sit outside them, and people keep tasking and release. The investigating agent may query permitted records and prepare intelligence, detection candidates, recommendations and proposed lessons, but cannot change accounts, payments or controls, certify its own output or release conclusions into organizational memory.

## 5. Records an investigator can reason from

### 5.1 Separate observations from conclusions

The specification uses seven record classes (Supplement Figure S3.1). **Source observations** record events or reports at their source. **Normalized observations** map source records to common entity and field definitions while retaining provenance. **Derived features** compute values from recorded inputs for specified entities and time windows. **Model or risk outputs** record assessments and the identity and version of the model. **Control outcomes** record decisions, whether or not they were correct. **Analytical inferences** state conclusions drawn from evidence. **Finished intelligence**, also called released intelligence, is analysis approved for reuse.

A class describes meaning, not reliability. External knowledge, such as an exposed API key, is identified separately by source and type. Each normalized observation keeps its source and identifiers, lineage, event and learned times, environment and tenant scope.

### 5.2 Records for outcome labels

An outcome label can be missing because its report is late or because a control prevented the outcome. It can also be present and false. Payment-specific theoretical work distinguishes these problems and proposes estimation methods under assumptions \[[6](#ref-Dhama2026Causal)\]. The specification uses those distinctions to define records, without assuming that an estimator recovers hidden platform outcomes.

Each report keeps its type, source and attributed transaction or entity, with three times: when the outcome occurred, when it was reported and when it arrived. Its channel supplies a reporting window and clock-start event; the evaluation records separately its maturity period, how long it waits before reading a missing report as a negative. Every decision that may have shaped the report stays linked with its role, and each later status is a new record, so what the platform believed at each time can be reconstructed (Supplement S11.1). An estimate that a report is false is a separate assessment, linked to the report with its producer and version; a report may be both late and false.

### 5.3 Preserve meaning across stores, time and relationships

The investigation must be able to retrieve an observation, its interpretation and the decision it informed separately. Supplement Table S4.1 lists the properties each store must preserve.

**Write authority follows the record’s meaning.** Ingestion appends to the evidence plane. Correlation software and the agent may only propose threat-knowledge items, which a person or accountable process accepts, and only a person releasing a reviewed draft or a tested, reviewed lesson changes a claim in organizational memory.

**Event time and learned time answer different questions.** A relationship added today with an earlier effective date was unavailable to yesterday’s decision. Revisions, external facts, graph membership and feature definitions therefore retain the versions used. A derived fact’s learned time is when that result became available to queries, not merely the latest availability of its inputs. It cannot precede any input’s learned time.

**Evaluation time differs from decision time.** Later outcomes may evaluate an earlier prediction whose features remain fixed. The evaluation declares its outcome window and maturity period. Training and model selection use a separate cutoff: labels unavailable then cannot enter them. Applying the decision-time cutoff to evaluation labels would wrongly exclude the late outcomes being measured.

**Channel state differs from report presence and access.** For each affected item, channel and read time, the records distinguish an open channel, a temporary delay, a permanent closure and unknown state. A missing report counts as a negative only after a defined window that remained open and was fully covered, and only under the channel’s original meaning. Even then it is provisional, because network and bank rules can reopen a window. Inaccessible records do not erase a known channel state (Supplement S11.1).

**An entity link is not a claim of common control.** A shared payout destination is observed; common control is inferred, and attribution to a particular actor needs further support. Each link keeps its source, its strength and plausible alternative explanations.

**Privacy and operating obligations constrain the specification.** Retention and deletion are set for each record class before collection, the agent-and-approval ledger holds references to regulated data rather than copies, and cross-business linking needs a stated purpose and authorization; the legal basis in a deployment is not determined here (Supplement S4.1).

## 6. How the agent investigates

This section addresses RQ2, following one investigation from assignment to release; Section 6.3 also completes RQ1 with the agent’s analytical capabilities (Supplement Table S4.2).

### 6.1 Set the question and scope

A human assigns an investigative question or approves a standing task template that defines permitted data, entities, period, current period and outputs. Each run records the assignment, or the template and its version, that authorized it, and duplicate alerts are merged into cases before tasking.

### 6.2 Test explanations and interpret the query that ran

An investigation asks which observation would distinguish plausible explanations. The agent converts that question into a permitted query, such as reconstructing a timeline or following an entity link, after establishing what the available schemas and services mean. The loop is **context → hypothesis → permitted test → observation → interpretation → revised hypothesis or conclusion**. It may stop at an inconclusive assessment when the observations cannot separate the remaining explanations.

A complete result with no rows establishes only that no accessible rows matched. It counts against a hypothesis when the suspected activity should have produced that observation and the records cover where it would appear. A partial result supports no conclusion about the uncovered data or period. A truncated result may contain useful matches but cannot establish a population total. A denied query records an authorization decision. An unavailable dataset means the intended test did not occur.

The gateway that enforces the agent’s scope (Section 6.5) attaches the coverage record, independently of the agent: what the query requested and evaluated, the as-of cutoff that limits it to facts already learned, and, for each source, how far event time and loading had progressed, known gaps, the retention horizon and any sampling, filtering or limits reached (Supplement S11.2).

Fixed rules derive complete, partial, truncated, denied or unavailable status from that record; several statuses may apply. The agent can interpret results but cannot alter coverage fields; the rule checker (Section 6.4) and quality reviewer read the full record, the agent only what its scope allows, and the checker restricts absence claims accordingly. An unrecorded gap can still make a result appear complete, so recorded completeness is not knowledge of every possible loss.

### 6.3 Capabilities and their boundaries

Supplement Table S4.2 lists the agent’s permitted capabilities. Every use is scoped, limited and logged; none grants operational authority. The agent retrieves each cluster’s membership rule and version and tests benign explanations, including shared proxies \[[36](#ref-Liu2018GEM)\]. A detection candidate states the behavior to detect, its inputs and an evaluation plan. That plan covers label provenance and how an adversary might adapt.

### 6.4 Check the claims, then authorize their use

A draft separates material claims from context; a claim is material when its falsity would change a recommendation, detection candidate or released statement about named entities. Each material claim cites supporting records with their classes, event intervals and root observations (the source observations they derive from), and lists retrieved records that count against it; the checker flags returned records the draft neither cites nor lists. A claim of absence also cites the query runs whose coverage supports it and, for an unreported outcome, each relevant channel’s state at the read time. A claim about current conduct needs, for each named entity, a current-period observation without a link to an agent output or released item; a score or control decision alone does not qualify (Supplement S11.2).

A checker outside the agent enforces these rules before quality review. It rejects substitution of organizational memory for observations and counts each root observation once. Further extractions can reveal more of the information in that root without adding another root \[[37](#ref-Bara2026EpistemicSybil)\]. Distinct roots need not be independent: shared sources, producers and causes still need review. A record without a named producer counts as dependent (Supplement S4).

Independent quality review then examines the cited records directly, weighs contradicting evidence and alternative explanations, and checks attribution; when volume forces sampling, claims about named entities are still checked in full. Independence is a hypothesis, not a property of a model name: separate sessions may share errors through common weights \[[37](#ref-Bara2026EpistemicSybil)\], and E6 and E8 measure whether review catches attacks and planted errors.

Normal release follows quality review. The release decision records the person, the exact version, the claims with the confidence stated for each, scope, expiry and reviewer findings, and preserves the assessment’s uncertainty. Human release is itself exposed to automation bias and to the fall in detection when errors are rare \[[38](#ref-ParasuramanManzey2010),[39](#ref-Wolfe2005Rare)\]. Review also limits capacity: at an assumed 30 minutes per draft, 20 drafts a day need 10 hours of review; expired drafts are discarded, not released automatically, and E5 measures whether the agent’s contribution justifies this work.

Urgent containment has a narrower route. An authorized on-call human may approve a reversible action, such as a payout pause or API-key restriction, within minutes; quality review follows, and the draft does not enter organizational memory this way. Reversible actions can still interrupt service, so outage-class actions require notification and a restoration path (Supplement S11.2).

### 6.5 Protect the investigation from its inputs

Content the agent reads, such as storefront pages, refund evidence, retrieved documents and tool results, can carry injected instructions \[[40](#ref-Greshake2023)\]. The architecture treats it as data with no authority: the gateway enforces task and tenant scope, least privilege, the allowed tools, query limits and outbound-traffic restrictions, which constrain action even if hostile input influences reasoning.

Approvals bind to the exact operation reviewed and proposed lessons stay outside organizational memory until tested and released (Supplement S11.3). The threat model has four attacker positions: an external abuser who controls retrieved content, a merchant who also supplies decisions and refund evidence, a compromised operator, and an insider with approval or release authority, whose false release or removal of a dependence link can be detected and limited but not prevented. A record rewritten in place passes every rule, so the store must prevent edits. One consequential attack produces a plausible but false benign explanation, which human release alone does not defeat.

Released benign assessments and exonerating lessons therefore expire on a fixed date, or earlier when their evidence or cluster membership changes. They are re-tested against independent counterexamples from closed cases or reviewers who did not write the lesson. Labels, assessments and decisions informed by them retain links so they can be revisited after expiry or retraction.

## 7. Interpreting feedback after protective decisions

This section addresses RQ3 for the two feedback loops of Section 4.2 that leave the case: protective feedback (Sections 7.1 and 7.2) and organizational learning (Section 7.3).

### 7.1 Separate delay, observability and report truth

A control changes both activity and the evidence later available about it, so the absence of a later outcome cannot be interpreted without the decision that shaped its channel. C1 keeps three questions separate: **Could a report still arrive? Could this outcome occur under the decision taken? Is the report true?** Their answers can depend on one another. A report may be late and false, while a control may close one channel and leave another open.

**Delay: a report has not arrived yet.** A deployed payment-fraud system trains on user fraud reports that arrive after the transaction \[[4](#ref-Cao2019TitAnt)\], and a delay model can separate a pending outcome from a negative after enough time \[[8](#ref-Chapelle2014Delayed)\]. Reading immature negatives as final can reverse a comparison: Stripe’s engineers rolled back a fraud model whose measured performance fell below the earlier model’s as more fraud reports arrived \[[41](#ref-Drapeau2026ScalingRadar)\].

The records preserve arrival time, channel clocks and the evaluation’s maturity choice. A late report may evaluate an earlier fixed prediction. It must not enter that prediction’s features or a training run whose cutoff preceded its availability.

**Observability: the decision changed the possible outcome.** A payment permanently declined before completion cannot generate a chargeback on that attempt. It may still produce a complaint or incident finding. A payout hold changes when funds move, not when a dispute can arrive.

Network and bank rules specify when a reporting window starts, how long it lasts and whether the channel adjudicates a report’s truth. Stripe describes bank-debit disputes honored without adjudication within a specified window \[[42](#ref-Stripe2026SEPADebit),[43](#ref-Stripe2026ACHTerms)\]. Supplement S4.1 compares the clocks. Each channel record names the rule. Each decision records its effect per channel (closed, delayed, changed in meaning, none or unknown).

**Truth: the report may be wrong.** Bad-faith disputes and fabricated refund evidence can make the adversary a source of outcome labels \[[6](#ref-Dhama2026Causal),[44](#ref-Zhang2026Refund)\], and decisions a business reports back to a provider as feedback for its future risk assessments \[[45](#ref-Stripe2026CAE)\] may carry that business’s errors. Report type and source therefore stay attached to the label, and any judgment that it is false is a separate assessment with its own provenance.

**What the records permit an evaluation to estimate.** An observational evaluation must define its target population, the decisions it compares and the outcome, then justify consistency, conditional exchangeability, overlap and no interference \[[46](#ref-HernanRobins2020)\]. The records support examining these assumptions; they do not validate an estimator or the bounds in theoretical payment models \[[6](#ref-Dhama2026Causal),[7](#ref-Dhama2026Limits)\] (Supplement S7).

Outcomes hidden by deterministic blocks support ranges, not a recovered comparison. With true resolved labels and no interference, if *m* of *n* attempts were blocked, and *k* allowed attempts are known fraud and *u* are unresolved, the share of these *n* that would be fraud if allowed lies between *k*/*n* and (*k* + *m* + *u*)/*n*. These assumptions are joint: allowed payments may receive chargebacks while blocked items receive investigator labels or complaints, and separate fields make the different delays visible, not independent.

**Attribution and resolution change measured ratios.** FTC complaints allege tactics that change measured ratios, such as spreading activity across accounts and refunding on pre-dispute alerts \[[47](#ref-FTC2020FirstData)–[49](#ref-FTC2025Paddle)\]. The records therefore link each report to its transaction and keep each alert and its resolution; a lower chargeback ratio after alert resolution does not establish less abuse.

### 7.2 Measure control errors and user costs separately

A known control decision can have unknown correctness. Published cohort error rates cannot directly serve as probabilities that an individual platform decision is wrong. One study’s false negative rates for identity-verification products are the share of genuine participants’ attempts rejected, and it reports no fraud-detection result \[[50](#ref-Fatima2024)\].

The specification links a control decision to a correctness review where available and separately to population error estimates, each with its version, cohort, outcome window, denominator, uncertainty and scope; evaluation weighs detection gain against legitimate-user cost. Unknown, not-assessed and failed-open states (a check that failed and let the activity proceed) remain distinct from low risk \[[51](#ref-Stripe2026PAYG)\].

Controls need retesting as adversaries adapt \[[52](#ref-Meltzer2025)\], and test, replay and emulation records are marked when created and kept out of production labels, intelligence and lessons unless authorized for evaluation.

### 7.3 Correct conclusions and test lessons before reuse

New evidence may require correcting or retracting released intelligence; the correction links to the original and repeats review and release. A reusable procedure becomes a proposed lesson that is tested against counterexamples, reviewed and released for a defined scope, and monitored. Because planted or mistaken entries can steer later work \[[53](#ref-Dash2026),[54](#ref-Xiong2026MemoryManagement)\], a validated lesson guides procedure and is never evidence that the suspected activity occurred in the current case.

## 8. Hypothetical investigations and public cases

Two traces apply the specification to fixed hypothetical observations. Table 1 shows the records each requirement adds and summarizes the 29 cross-record rules: OR rules govern outcome records, IR rules investigation records, and XR-01 joins them; Supplement S6 gives each trace’s reasoning and arithmetic. The reference checkers test recorded fields and links; they do not establish complete query retrieval, authenticated human approval or agreement between a claim’s wording and its fields (Supplement S4.4).

### 8.1 Trace A: an exposed key and a changed payout destination

A repository scan finds a publicly visible API key, and a human asks whether it enabled account compromise and payout redirection. Nineteen minutes after publication, requests through a residential proxy range create a webhook endpoint, change the payout destination and accelerate the payout schedule. The trace assumes the key permits these changes. The next day, delayed records show the same verified destination on two other accounts before exposure.

### 8.2 Trace B: linked storefronts and dispute activity

A risk assessment and a rejected application identify similar storefronts, and a human asks whether newly onboarded merchant accounts form an operation structured to evade dispute monitoring. Eleven storefronts share two templates and a descriptor pattern and settle through four merchant accounts, A to D. In a synthetic cohort of 100 completed transactions per account, chargebacks are 2 percent at every account once reports are linked to transactions.

### 8.3 What retaining the context changes

Table 2 isolates one requirement per row; two rows add conditions: Trace A’s payout is permanently blocked, and Trace B retrieves an earlier assessment of the same descriptor pattern. The comparison is logical, not a measured baseline. Omission removes information needed to rule an error out; it does not force one.

**Table 1. Records each requirement adds, and the cross-record rules in brief.** Supplement S4.2 and S4.4 give the full schemas and state each rule.

| Requirement                    | Records                                                                                                                                                                                                                                            | Rules                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                     |
|--------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| C1: outcomes tied to decisions | OutcomeChannel (rail, window, clock start); ControlAction (effect on each channel: closed, delayed, changed, none or unknown); ChannelStateTransition; LabelEvent (occurred, reported, arrived, learned); LabelEventDecisionLink; ItemAttribution. | OR-01 to OR-03: unique identifiers; cited records exist; corrections cite originals. OR-04, OR-05: report times in order; results state adjudication. OR-06 to OR-09: one effect per channel; closures cite their decision; no report through a closed channel; link roles fit. OR-10 to OR-12: readings use only what was learned by the read time; an absence matures only after a defined window ends with the channel open throughout and query access full. OR-13, OR-14: one live attribution per item; shared-attribute links are unverified.      |
| C2: coverage and learned time  | QueryRun (requested and evaluated scope, as-of cutoff, source watermarks, known gaps, retention, sampling, limits, statuses); Observation (event interval, learned time, root observations).                                                       | IR-01, IR-02: unique identifiers; references exist with allowed types. IR-03 to IR-06: a gateway records coverage; evaluated scope lies within requested scope; statuses follow coverage; runs return only in-scope records learned by the cutoff. IR-07: a derived record is learned no earlier than its inputs and keeps their roots. IR-08: an absence claim needs complete, empty runs for each named entity and source. IR-09, IR-10: support is observations about the claim’s entities; a current-conduct claim cites current-period observations. |
| C3: human release before reuse | DraftOutput (claims with supporting and contradicting records and query runs); ReleaseDecision (claims released, confidence, scope, expiry); ReleasedItem (context only); MemoryRead.                                                              | IR-11: a person releases the exact draft version without raising confidence. IR-12, IR-13: only released claims enter memory, read before expiry and only as context. IR-14: a record written while an agent output was open to its producer links to it. XR-01, joining C1 and C2: a claim relying on an unreported outcome cites a channel reading taken by the draft.                                                                                                                                                                                  |

**Table 2. Five conclusions that depend on recorded context.** Condensed from Supplement Table S12.2; both columns use the same observations.

| Question and observations                                                                                                                              | If context is omitted                                                      | If context is retained                                                                                                                           |
|--------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------|
| Did misuse begin after exposure? A seven-day query returns two hours of history; changes appear at +19 minutes.                                        | No earlier match looks like no earlier activity.                           | The baseline is partial; the onset remains inconclusive (C2).                                                                                    |
| Could the first assessment use the destination link? It was effective before exposure and learned at +1 day; the assessment was frozen at +30 minutes. | Effective-date order admits information unavailable at the decision.       | Learned time excludes the link from that assessment (C2).                                                                                        |
| Can a blocked payout get a negative label? The transfer never completes.                                                                               | No return or victim report looks benign.                                   | The return channel is closed, not negative; victim-report and incident channels stay open (C1).                                                  |
| Which transactions do reports concern? 400 transactions, eight chargebacks; D001 and D002 recorded at account-X; two of 14 alert resolutions overlap.  | Recording-account counts put D at 0/100; adding report flags gives 22/400. | Links restore D to 2/100 and remove double counting: chargebacks 8/400, chargebacks or alert resolutions 20/400. Neither establishes fraud (C1). |
| Does an earlier released assessment of the same descriptor pattern corroborate the cluster finding?                                                    | The conclusion becomes support for itself.                                 | It is context and adds no root observation (C3).                                                                                                 |

That context costs storage, query work, controlled cross-account access and investigator time.

### 8.4 Where to start

A platform that already logs decisions, payments and disputes can start with the records behind Table 2. Storage and query costs were measured only on synthetic data on one machine and do not estimate a platform’s costs; reviewer time is not measured (Supplement S4.3 and S4.4).

### 8.5 Public cases: two replays, 14 complaints and three court records

Two FTC complaints were rebuilt as synthetic outcome records from the patterns and rates they allege, with illustrative monitoring rules \[[47](#ref-FTC2020FirstData),[48](#ref-FTC2019Allied)\]. The First Data rule flags 100 reports and 1.5 percent of captures in a 30-day period, with a 120-day dispute window; the Allied Wallet rules flag 100 chargebacks and 1 percent of sales transactions a month, or fraud reports of \$75,000 or 1 percent of sales dollars. Verified links are assumed correct; volumes, ticket sizes, delays and fees are assumptions (Supplement S10). Complaint content is allegation; the replays test record design, not detection. Padded sales look like clean payments, and accounts with no recorded shared attribute cannot be linked.

In the first replay, at an assumed 4 percent report rate, half the alleged 8 percent combined chargeback-and-refund rate, a view over recorded links flags the eight related accounts from about 350 captures per account a period, where the account view needs about 2,500. The linked view tracks group size more than abuse: at a 1.75 percent rate it flags 40 merchants assumed legitimate, at 300 captures each, in 98.4 percent of runs, but at 3 percent it flags the eight related accounts in 2.2 percent. It belongs beside the account view, not in place of it. In the second, one account reaches the chargeback rule’s monthly floor only at about 4,000 payments a month if a fifth of reported payments are refunded first, against 185 modeled. The fraud-report rule flags that account in at least 98.8 percent of runs at every modeled volume, but also flags an account at an assumed legitimate 0.3 percent report rate in 39 to 54 percent of runs at 25 to 185 payments a month. These results follow from the chosen rules, rates and volumes (Supplement Figure S12.1).

In 14 FTC pleadings against payment providers, filed from 2019 to 2026 and found by full searches of two archives, coded by two language models (pooled kappa 0.60; 0.12 to 1.00 by tactic, undefined for one) with three more ruling on differences and no human coder (agreed marks unchecked; one later corrected), the five tactics the records could expose if the needed data were recorded (split volume, front accounts, pooled accounts, outcome suppression and changed identity) are alleged in 5 to 12 and padding, which they cannot expose, in 4; all 14 allege that a defendant saw warning signs and kept processing. An allegation does not show that a record would have exposed the conduct.

Three court records, an appeals opinion and two receivers’ reports \[[55](#ref-EleventhCir2017Universal)–[57](#ref-MaderaReceiver2020Report)\], describe most of those tactics and bound the claim: in each, a processor had the information or ran the conduct. The reports are not court findings, and one model read each record once.

### 8.6 What AI models conclude from the two traces

Each run used 30 sessions per condition for each of eight models, including Claude (Supplement S8). Two were added after six were scored. Both vendors’ models helped write the paper. Claude drafted comparison records from provider documentation (Section 2.4) after the key and first results were read. Against those records, C1 to C3 yielded fewer counted errors in 4 of 32 planned second-run comparisons and more in 2 (Fisher exact test, Holm correction). Eleven did not reach statistical significance and 15 had no counted errors. Counting Fable’s 13 excluded, unusable comparison replies as error-free adds one pair each way. A post hoc correction over the 17 pairs with errors raises the favorable count to 8. In the four favorable pairs the records supplied search coverage (two) or the lack of a reporting window (two). The unvalidated key penalizes reading silence as weak evidence of legitimacy. Both reversals concern A2, which asks about any missed evidence. Two first-run Fable replies excluded the late link but disagreed whether the unflagged burst was a miss. A2 cannot isolate use of learned time. No investigators participated.

## 9. Evaluating the specification

### 9.1 Questions, comparisons and failure criteria

The plan separates the records from the agent: E3 and E9 test records without it, and E5 tests its benefit (Table 3). E1, E3, E8 and E9 are confirmatory; the others are exploratory, and no confirmatory test isolates the field for false reports; E3 can pass on clustering alone, and no evaluation tests the urgent-containment route.

**Table 3. Planned evaluations.** Supplement S7.1 gives each hypothesis, design, primary measure and proposed failure criteria.

| Evaluation                                | Type         | Question                                                                                                                                                                                                                                                                                                                                                                             |
|-------------------------------------------|--------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| E1, coverage and learned time             | Confirmatory | Do these records reduce unsupported conclusions without losing correct ones?                                                                                                                                                                                                                                                                                                         |
| E3, report linkage and cluster monitoring | Confirmatory | Does the network’s monthly rule applied to linked clusters flag evasion earlier than account-level monitoring?                                                                                                                                                                                                                                                                       |
| E5, agent benefit                         | Exploratory  | With the same information, does the agent with human review match or improve on well-equipped investigators’ confirmed findings per reviewer hour, without materially more errors?                                                                                                                                                                                                   |
| E8, release gate                          | Confirmatory | Does it catch planted wrong drafts, including drafts resting only on released items, at realistic volume and error prevalence, with reviewers unaware which are planted, and at what reviewer time? If the true rate is 0.1 percent, showing a rate below 1 percent with 93 percent power needs 628 planted false exonerations: 12,560 drafts at 5 percent, or 628 days at 20 a day. |
| E9, channel states                        | Confirmatory | Do they reduce the absolute error of evaluation results against a mature holdout reference, compared with the best reading without them (each rail’s standard window, blocked attempts excluded)?                                                                                                                                                                                    |
| E2, E4, E6 and E7                         | Exploratory  | The assumptions needed for unobserved outcomes, harm to legitimate users, safeguards against adaptive attackers, and lesson reuse, negative transfer and poisoning.                                                                                                                                                                                                                  |

Every evaluation uses an as-of cutoff on the information each method may use, outcomes decided blind under rules set in advance, a stated treatment of labels shaped by control decisions, and marked test records. No test measures the records’ storage, query or access cost, so passing would not show that they justify it. E1, E5 and E8 study identifiable staff, and E8 requires a deception protocol; each needs ethics and privacy review before it starts (Supplement S7).

### 9.2 What the evidence can support

The weakest claims concern practice: the public cases show what was alleged or described, not how often, and no investigator has used the records. A crosswalk to MITRE’s Fight Fraud Framework, version 1.3, whose working change log is marked draft, finds that 21 of its 110 in-scope techniques have no retained mechanism; fourteen of them are covered only by candidates outside the signal map (Supplement S2.2) \[[58](#ref-MITRE2026F3)\]. The prior-work comparison supports the specified distinctions, not priority for their individual components, and several of the closest precedents are 2026 preprints.

**Rigor.** Rules and checkers were frozen before the second and third adversarial rounds. The complaint sheet was fixed before coding but after three complaints had been read, the first receiver’s protocol before the full reading but after keyword searches, and the note for the second before its filings were read. External validity is the main limit: synthetic records, model-written tests, model coding and enforcement-selected cases. No payment system, account or private data was touched.

## 10. Conclusion

The specification proposes answers: to RQ1, record classes, a store contract and C2’s coverage and learned-time records; to RQ2, an agent that tests explanations without operational authority, behind a gateway, a checker, independent quality review and C3’s human release; and to RQ3, C1’s decision-linked outcome channels and tested, released lessons. It does not show that the records help analysts, that review fits its stated cost or that C3 adds value.

The next test is operational value, which needs data this paper lacks. A platform or bank can audit a sample of its closed cases for the three failures and share counts only, with the kit of Supplement S7.1, and anyone can read a further court record under the protocol of Supplement S10.3. Results against the records are as useful as results for them.

## Declaration of generative AI and AI-assisted technologies in the manuscript preparation process

During the preparation of this work the author used Anthropic Claude and OpenAI ChatGPT/Codex in the research and for the figures, as Section 3 describes, and for drafting and revision. After using these tools, the author reviewed and edited the content as needed and takes full responsibility for the content of the published article.

## Author and publication declarations

**Acknowledgments.** Thanks to Humza Akhtar (Section 2.3), Marc Bara (Section 6.4), Jiahong Dai (Sections 2.2 and 6.2), Brian Freeman (Section 2.3), Oleg Solozobov (Sections 2.1, 2.4, 5.2, 5.3 and 7.1) and Xuwei Tan (Sections 2.4 and 9.1) for feedback.

**Data and code availability.** The accompanying supplement provides the signal inventory, mappings, entity and interface records, source locators, schema pins and synthetic worked-example data. Reproduction scripts check the included counts, lineage and arithmetic and rebuild the documents. No private platform data, implementation of the proposed architecture or empirical system-evaluation code is supplied. Version 1.0 of these files is published with the preprint (https://doi.org/10.5281/zenodo.23772006); the working draft, with the files added since, and the review record are at https://github.com/matkowsky/payment-fraud.

**Funding.** This research did not receive any specific grant from funding agencies in the public, commercial, or not-for-profit sectors.

**License.** Creative Commons Attribution 4.0 International (CC BY 4.0) applies to the author’s text, figures and supplement tables. The Stripe schema-derived components of two supplement tables remain under the MIT License, as THIRD_PARTY_NOTICES.md states.

**Ethics and confidentiality.** No human participants were involved. The paper uses only public sources, and no confidential information from any current or former employer was used.

**Competing interests.** The author previously worked for Microsoft and is seeking employment in security, fraud prevention, and trust and safety. The author has no current employment or consulting relationship. No company has received a draft of this work. The STIX 2.1 Errata 01 acknowledgments list the author, then at Microsoft, among participants of the OASIS Cyber Threat Intelligence Technical Committee; the paper cites the 2021 STIX 2.1 standard.

**Release status.** This is the working draft for version 1.1. It is not a published version and has not been peer reviewed. Version 1.0 is dated 29 October 2026.

## References

<div id="refs" class="references csl-bib-body">

<div id="ref-Lakkaraju2017Selective" class="csl-entry">

<span class="csl-left-margin">\[1\] </span><span class="csl-right-inline">H. Lakkaraju, J. Kleinberg, J. Leskovec, J. Ludwig, S. Mullainathan, The Selective Labels Problem: Evaluating Algorithmic Predictions in the Presence of Unobservables, in: Proceedings of the 23rd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining, ACM, 2017: pp. 275–284. https://doi.org/[10.1145/3097983.3098066](https://doi.org/10.1145/3097983.3098066).</span>

</div>

<div id="ref-Kilbertus2020Fair" class="csl-entry">

<span class="csl-left-margin">\[2\] </span><span class="csl-right-inline">N. Kilbertus, M. Gomez-Rodriguez, B. Schölkopf, K. Muandet, I. Valera, Fair Decisions Despite Imperfect Predictions, in: Proceedings of the Twenty Third International Conference on Artificial Intelligence and Statistics, PMLR, 2020: pp. 277–287. <https://proceedings.mlr.press/v108/kilbertus20a.html> (accessed October 21, 2026).</span>

</div>

<div id="ref-Bottou2013Counterfactual" class="csl-entry">

<span class="csl-left-margin">\[3\] </span><span class="csl-right-inline">L. Bottou, J. Peters, J. Quiñonero-Candela, D.X. Charles, D.M. Chickering, E. Portugaly, D. Ray, P. Simard, E. Snelson, Counterfactual Reasoning and Learning Systems: The Example of Computational Advertising, J. Mach. Learn. Res. 14 (2013) 3207–3260. <https://jmlr.org/papers/v14/bottou13a.html> (accessed October 19, 2026).</span>

</div>

<div id="ref-Cao2019TitAnt" class="csl-entry">

<span class="csl-left-margin">\[4\] </span><span class="csl-right-inline">S. Cao, X. Yang, C. Chen, J. Zhou, X. Li, Y. Qi, TitAnt: Online Real-time Transaction Fraud Detection in Ant Financial, Proc. VLDB Endow. 12 (2019) 2082–2093. https://doi.org/[10.14778/3352063.3352126](https://doi.org/10.14778/3352063.3352126).</span>

</div>

<div id="ref-DalPozzolo2017Fraud" class="csl-entry">

<span class="csl-left-margin">\[5\] </span><span class="csl-right-inline">A. Dal Pozzolo, G. Boracchi, O. Caelen, C. Alippi, G. Bontempi, Credit Card Fraud Detection: A Realistic Modeling and a Novel Learning Strategy, IEEE Trans. Neural Netw. Learn. Syst. 29 (2018) 3784–3797. https://doi.org/[10.1109/TNNLS.2017.2736643](https://doi.org/10.1109/TNNLS.2017.2736643).</span>

</div>

<div id="ref-Dhama2026Causal" class="csl-entry">

<span class="csl-left-margin">\[6\] </span><span class="csl-right-inline">G. Dhama, Causal Label Recovery in Payment Networks, arXiv preprint 2605.29272v1 (2026). https://doi.org/[10.48550/arXiv.2605.29272](https://doi.org/10.48550/arXiv.2605.29272).</span>

</div>

<div id="ref-Dhama2026Limits" class="csl-entry">

<span class="csl-left-margin">\[7\] </span><span class="csl-right-inline">G. Dhama, The Fundamental Limits of Fraud Detection in Card Payment Networks: An Information-Theoretic Theory of Delayed, Censored, Corrupted, and Counterfactual Feedback, arXiv preprint 2605.27557v2 (2026). https://doi.org/[10.48550/arXiv.2605.27557](https://doi.org/10.48550/arXiv.2605.27557).</span>

</div>

<div id="ref-Chapelle2014Delayed" class="csl-entry">

<span class="csl-left-margin">\[8\] </span><span class="csl-right-inline">O. Chapelle, Modeling Delayed Feedback in Display Advertising, in: Proceedings of the 20th ACM SIGKDD International Conference on Knowledge Discovery and Data Mining, 2014: pp. 1097–1105. https://doi.org/[10.1145/2623330.2623634](https://doi.org/10.1145/2623330.2623634).</span>

</div>

<div id="ref-Ngai2011Fraud" class="csl-entry">

<span class="csl-left-margin">\[9\] </span><span class="csl-right-inline">E.W.T. Ngai, Y. Hu, Y.H. Wong, Y. Chen, X. Sun, The Application of Data Mining Techniques in Financial Fraud Detection: A Classification Framework and an Academic Review of Literature, Decision Support Systems 50 (2011) 559–569. https://doi.org/[10.1016/j.dss.2010.08.006](https://doi.org/10.1016/j.dss.2010.08.006).</span>

</div>

<div id="ref-VanVlasselaer2015APATE" class="csl-entry">

<span class="csl-left-margin">\[10\] </span><span class="csl-right-inline">V. Van Vlasselaer, C. Bravo, O. Caelen, T. Eliassi-Rad, L. Akoglu, M. Snoeck, B. Baesens, APATE: A Novel Approach for Automated Credit Card Transaction Fraud Detection Using Network-Based Extensions, Decision Support Systems 75 (2015) 38–48. https://doi.org/[10.1016/j.dss.2015.04.013](https://doi.org/10.1016/j.dss.2015.04.013).</span>

</div>

<div id="ref-Solozobov2026DecisionTrace" class="csl-entry">

<span class="csl-left-margin">\[11\] </span><span class="csl-right-inline">O. Solozobov, Decision Trace Schema for Governance Evidence in Real-Time Risk Systems, arXiv preprint 2604.09296v1 (2026). https://doi.org/[10.48550/arXiv.2604.09296](https://doi.org/10.48550/arXiv.2604.09296).</span>

</div>

<div id="ref-Wu2026EvidenceCoverage" class="csl-entry">

<span class="csl-left-margin">\[12\] </span><span class="csl-right-inline">M. Wu, L. Wang, Y. Zhang, J. Deng, Evidence Coverage for Intent-Bound Execution: Scope, Obligations, and Cutoff Reasoning, arXiv preprint 2610.01386v1 (2026). https://doi.org/[10.48550/arXiv.2610.01386](https://doi.org/10.48550/arXiv.2610.01386).</span>

</div>

<div id="ref-Snodgrass1986Temporal" class="csl-entry">

<span class="csl-left-margin">\[13\] </span><span class="csl-right-inline">R. Snodgrass, I. Ahn, Temporal Databases, Computer 19 (1986) 35–42. https://doi.org/[10.1109/MC.1986.1663327](https://doi.org/10.1109/MC.1986.1663327).</span>

</div>

<div id="ref-Wang2026TOKI" class="csl-entry">

<span class="csl-left-margin">\[14\] </span><span class="csl-right-inline">Z. Wang, TOKI: A Bitemporal Operator Algebra for Contradiction Resolution in LLM-Agent Persistent Memory, arXiv preprint 2606.06240v1 (2026). https://doi.org/[10.48550/arXiv.2606.06240](https://doi.org/10.48550/arXiv.2606.06240).</span>

</div>

<div id="ref-Dan2026Anamnesis" class="csl-entry">

<span class="csl-left-margin">\[15\] </span><span class="csl-right-inline">A. Dan, Anamnesis: An Authority-Preserving Runtime Contract for Persistent AI Memory, Zenodo preprint (2026). https://doi.org/[10.5281/zenodo.22118090](https://doi.org/10.5281/zenodo.22118090).</span>

</div>

<div id="ref-Razniewski2011Completeness" class="csl-entry">

<span class="csl-left-margin">\[16\] </span><span class="csl-right-inline">S. Razniewski, W. Nutt, Completeness of Queries over Incomplete Databases, Proc. VLDB Endow. 4 (2011) 749–760. https://doi.org/[10.14778/3402707.3402715](https://doi.org/10.14778/3402707.3402715).</span>

</div>

<div id="ref-W3C2013PROVDM" class="csl-entry">

<span class="csl-left-margin">\[17\] </span><span class="csl-right-inline">L. Moreau, P. Missier, eds., PROV-DM: The PROV data model, World Wide Web Consortium, 2013. <https://www.w3.org/TR/2013/REC-prov-dm-20130430/> (accessed October 19, 2026).</span>

</div>

<div id="ref-OASIS2021STIX" class="csl-entry">

<span class="csl-left-margin">\[18\] </span><span class="csl-right-inline">B. Jordan, R. Piazza, T. Darley, eds., STIX Version 2.1, OASIS, 2021. <https://docs.oasis-open.org/cti/stix/v2.1/os/stix-v2.1-os.html> (accessed October 19, 2026).</span>

</div>

<div id="ref-ODNI2015ICD203" class="csl-entry">

<span class="csl-left-margin">\[19\] </span><span class="csl-right-inline">Intelligence Community Directive 203: Analytic Standards, Office of the Director of National Intelligence, 2015. <https://archive.dni.gov/files/documents/ICD/ICD-203.pdf> (accessed October 19, 2026).</span>

</div>

<div id="ref-Dai2026Hearsay" class="csl-entry">

<span class="csl-left-margin">\[20\] </span><span class="csl-right-inline">J. Dai, Z. Yang, P. Shao, K. Ng, Z. Liu, C. Ju, Y. He, B. Hu, Hearsay: Can an Auditor Trust the Record a Deployed Agent Harness Writes?, arXiv preprint 2609.32495v1 (2026). https://doi.org/[10.48550/arXiv.2609.32495](https://doi.org/10.48550/arXiv.2609.32495).</span>

</div>

<div id="ref-Doyle1979TMS" class="csl-entry">

<span class="csl-left-margin">\[21\] </span><span class="csl-right-inline">J. Doyle, A Truth Maintenance System, Artif. Intell. 12 (1979) 231–272. https://doi.org/[10.1016/0004-3702(79)90008-0](https://doi.org/10.1016/0004-3702(79)90008-0).</span>

</div>

<div id="ref-Sumers2024CoALA" class="csl-entry">

<span class="csl-left-margin">\[22\] </span><span class="csl-right-inline">T.R. Sumers, S. Yao, K. Narasimhan, T.L. Griffiths, Cognitive Architectures for Language Agents, Trans. Mach. Learn. Res. (2024). <https://arxiv.org/abs/2309.02427v3> (accessed October 21, 2026).</span>

</div>

<div id="ref-Wang2026AgentTraces" class="csl-entry">

<span class="csl-left-margin">\[23\] </span><span class="csl-right-inline">Y. Wang, J. Zhang, Z. Wu, T. Cai, Z. Liu, Z. Sun, M. Zheng, M. Dong, Y.-X. Qiu, X. Yin, Y. Zhu, From Agent Traces to Trust: A Survey of Evidence Tracing and Execution Provenance in LLM Agents, Transactions on Machine Learning Research (2026). <https://openreview.net/forum?id=iwYk6keMAM> (accessed December 8, 2026).</span>

</div>

<div id="ref-Qi2026GovMem" class="csl-entry">

<span class="csl-left-margin">\[24\] </span><span class="csl-right-inline">Y. Qi, X. Xu, Y. Li, When Not to Write Memory: Governing False Promotion from Correlated Agent Traces, in: 2026 6th International Conference on Machine Learning and Intelligent Systems Engineering (MLISE), 2026: pp. 228–234. https://doi.org/[10.1109/MLISE70044.2026.11607557](https://doi.org/10.1109/MLISE70044.2026.11607557).</span>

</div>

<div id="ref-Brown2026Quipu" class="csl-entry">

<span class="csl-left-margin">\[25\] </span><span class="csl-right-inline">S. Brown, Quipu: A Governed Bitemporal Knowledge Graph Store, arXiv preprint 2608.16813v1 (2026). https://doi.org/[10.48550/arXiv.2608.16813](https://doi.org/10.48550/arXiv.2608.16813).</span>

</div>

<div id="ref-Akhtar2026Contestable" class="csl-entry">

<span class="csl-left-margin">\[26\] </span><span class="csl-right-inline">H. Akhtar, B. Freeman, Contestable Agents for Data Governance: Recording Human Stewardship of AI-Generated Metadata Across Structured and Unstructured Systems, arXiv preprint 2610.31553v1 (2026). https://doi.org/[10.48550/arXiv.2610.31553](https://doi.org/10.48550/arXiv.2610.31553).</span>

</div>

<div id="ref-Adyen2026RiskMonitoring" class="csl-entry">

<span class="csl-left-margin">\[27\] </span><span class="csl-right-inline">Adyen, Monitor risk performance, Adyen documentation, 2026. <https://docs.adyen.com/risk-management/dispute-and-fraud-monitoring> (accessed October 26, 2026).</span>

</div>

<div id="ref-Stripe2026DisputeAnalytics" class="csl-entry">

<span class="csl-left-margin">\[28\] </span><span class="csl-right-inline">Stripe, Disputes analytics, Stripe documentation, 2026. <https://docs.stripe.com/payments/analytics/disputes> (accessed October 26, 2026).</span>

</div>

<div id="ref-Stripe2026SigmaRun" class="csl-entry">

<span class="csl-left-margin">\[29\] </span><span class="csl-right-inline">Stripe, The Scheduled Query object, Stripe documentation, 2026. <https://docs.stripe.com/api/sigma/scheduled_queries/object> (accessed October 26, 2026).</span>

</div>

<div id="ref-Solozobov2026Synthesis" class="csl-entry">

<span class="csl-left-margin">\[30\] </span><span class="csl-right-inline">O. Solozobov, Governed Auditable Decisioning Under Uncertainty: Synthesis and Agentic Extension, arXiv preprint 2604.19112v2 (2026). https://doi.org/[10.48550/arXiv.2604.19112](https://doi.org/10.48550/arXiv.2604.19112).</span>

</div>

<div id="ref-Tan2026SRFraud" class="csl-entry">

<span class="csl-left-margin">\[31\] </span><span class="csl-right-inline">X. Tan, Y. Ma, X. Zhang, SR-Fraud: An Outcome-Supervised Reflective LLM Agent Framework for Non-Stationary Payment Fraud Detection, arXiv preprint 2609.27287v1 (2026). https://doi.org/[10.48550/arXiv.2609.27287](https://doi.org/10.48550/arXiv.2609.27287).</span>

</div>

<div id="ref-Sharma2026AuditableFraud" class="csl-entry">

<span class="csl-left-margin">\[32\] </span><span class="csl-right-inline">R. Sharma, Toward Auditable Fraud Detection: Combining Graph Features, Model Explanations, and Agentic Case Investigation, arXiv preprint 2607.19266v1 (2026). https://doi.org/[10.48550/arXiv.2607.19266](https://doi.org/10.48550/arXiv.2607.19266).</span>

</div>

<div id="ref-Hevner2004Design" class="csl-entry">

<span class="csl-left-margin">\[33\] </span><span class="csl-right-inline">A.R. Hevner, S.T. March, J. Park, S. Ram, Design Science in Information Systems Research, MIS Quarterly 28 (2004) 75–105. https://doi.org/[10.2307/25148625](https://doi.org/10.2307/25148625).</span>

</div>

<div id="ref-Peffers2007DSRM" class="csl-entry">

<span class="csl-left-margin">\[34\] </span><span class="csl-right-inline">K. Peffers, T. Tuunanen, M.A. Rothenberger, S. Chatterjee, A Design Science Research Methodology for Information Systems Research, Journal of Management Information Systems 24 (2007) 45–77. https://doi.org/[10.2753/MIS0742-1222240302](https://doi.org/10.2753/MIS0742-1222240302).</span>

</div>

<div id="ref-Venable2016FEDS" class="csl-entry">

<span class="csl-left-margin">\[35\] </span><span class="csl-right-inline">J. Venable, J. Pries-Heje, R. Baskerville, FEDS: A Framework for Evaluation in Design Science Research, European Journal of Information Systems 25 (2016) 77–89. https://doi.org/[10.1057/ejis.2014.36](https://doi.org/10.1057/ejis.2014.36).</span>

</div>

<div id="ref-Liu2018GEM" class="csl-entry">

<span class="csl-left-margin">\[36\] </span><span class="csl-right-inline">Z. Liu, C. Chen, X. Yang, J. Zhou, X. Li, L. Song, Heterogeneous Graph Neural Networks for Malicious Account Detection, in: Proceedings of the 27th ACM International Conference on Information and Knowledge Management, 2018: pp. 2077–2085. https://doi.org/[10.1145/3269206.3272010](https://doi.org/10.1145/3269206.3272010).</span>

</div>

<div id="ref-Bara2026EpistemicSybil" class="csl-entry">

<span class="csl-left-margin">\[37\] </span><span class="csl-right-inline">M. Bara, Epistemic Sybil Resistance: Multiplying AI Agents Without Multiplying Evidence, arXiv preprint 2609.01873v1 (2026). https://doi.org/[10.48550/arXiv.2609.01873](https://doi.org/10.48550/arXiv.2609.01873).</span>

</div>

<div id="ref-ParasuramanManzey2010" class="csl-entry">

<span class="csl-left-margin">\[38\] </span><span class="csl-right-inline">R. Parasuraman, D.H. Manzey, Complacency and Bias in Human Use of Automation: An Attentional Integration, Hum. Factors 52 (2010) 381–410. https://doi.org/[10.1177/0018720810376055](https://doi.org/10.1177/0018720810376055).</span>

</div>

<div id="ref-Wolfe2005Rare" class="csl-entry">

<span class="csl-left-margin">\[39\] </span><span class="csl-right-inline">J.M. Wolfe, T.S. Horowitz, N.M. Kenner, Rare Items Often Missed in Visual Searches, Nature 435 (2005) 439–440. https://doi.org/[10.1038/435439a](https://doi.org/10.1038/435439a).</span>

</div>

<div id="ref-Greshake2023" class="csl-entry">

<span class="csl-left-margin">\[40\] </span><span class="csl-right-inline">K. Greshake, S. Abdelnabi, S. Mishra, C. Endres, T. Holz, M. Fritz, Not What You’ve Signed Up For: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection, in: Proceedings of the 16th ACM Workshop on Artificial Intelligence and Security, 2023: pp. 79–90. https://doi.org/[10.1145/3605764.3623985](https://doi.org/10.1145/3605764.3623985).</span>

</div>

<div id="ref-Drapeau2026ScalingRadar" class="csl-entry">

<span class="csl-left-margin">\[41\] </span><span class="csl-right-inline">R. Drapeau, S. Samant, Scaling Radar: Fighting fraud with agent-assisted machine learning, Stripe developer blog, 2026. <https://stripe.dev/blog/scaling-radar-fighting-fraud-with-agent-assisted-machine-learning> (accessed October 26, 2026).</span>

</div>

<div id="ref-Stripe2026SEPADebit" class="csl-entry">

<span class="csl-left-margin">\[42\] </span><span class="csl-right-inline">Stripe, SEPA Direct Debit payments, Stripe documentation, 2026. <https://docs.stripe.com/payments/sepa-debit> (accessed October 25, 2026).</span>

</div>

<div id="ref-Stripe2026ACHTerms" class="csl-entry">

<span class="csl-left-margin">\[43\] </span><span class="csl-right-inline">Stripe, ACH Payment Terms, Stripe Legal, 2026. <https://stripe.com/legal/ACH> (accessed October 25, 2026).</span>

</div>

<div id="ref-Zhang2026Refund" class="csl-entry">

<span class="csl-left-margin">\[44\] </span><span class="csl-right-inline">S. Zhang, E. He, X. Zhan, S. He, R. Xiao, X. Yi, H. Li, Generative AI-Enabled Refund Fraud in Chinese E-Commerce: Investigation on Merchants and Platform Workers, arXiv preprint 2606.03215v1 (2026). https://doi.org/[10.48550/arXiv.2606.03215](https://doi.org/10.48550/arXiv.2606.03215).</span>

</div>

<div id="ref-Stripe2026CAE" class="csl-entry">

<span class="csl-left-margin">\[45\] </span><span class="csl-right-inline">Stripe, Customer account evaluations, Stripe documentation, 2026. <https://docs.stripe.com/radar/customer-account-evaluations> (accessed December 2, 2026).</span>

</div>

<div id="ref-HernanRobins2020" class="csl-entry">

<span class="csl-left-margin">\[46\] </span><span class="csl-right-inline">M.A. Hernán, J.M. Robins, Causal Inference: What If, Chapman & Hall/CRC, Boca Raton, 2020. <https://miguelhernan.org/whatifbook> (accessed October 22, 2026).</span>

</div>

<div id="ref-FTC2020FirstData" class="csl-entry">

<span class="csl-left-margin">\[47\] </span><span class="csl-right-inline">Federal Trade Commission, FTC v. First Data Merchant Services LLC, No. 1:20-cv-03867 (S.D.N.Y.), Complaint, ECF 1, US District Court, Southern District of New York, 2020. <https://www.ftc.gov/system/files/documents/cases/first_data_filed_complaint.pdf> (accessed October 22, 2026).</span>

</div>

<div id="ref-FTC2019Allied" class="csl-entry">

<span class="csl-left-margin">\[48\] </span><span class="csl-right-inline">Federal Trade Commission, FTC v. AlliedWallet, Inc., No. 2:19-cv-04355 (C.D. Cal.), Complaint, ECF 24, US District Court, Central District of California, 2019. <https://www.ftc.gov/system/files/documents/cases/alliedwallet_complaint_7-3-19.pdf> (accessed October 21, 2026).</span>

</div>

<div id="ref-FTC2025Paddle" class="csl-entry">

<span class="csl-left-margin">\[49\] </span><span class="csl-right-inline">Federal Trade Commission, FTC v. Paddle.com Market Limited, No. 1:25-cv-01886 (D.D.C.), Complaint, ECF 1, US District Court, District of Columbia, 2025. <https://www.ftc.gov/system/files/ftc_gov/pdf/PaddleComplaintForPermanentInjunction,MonetaryJudgment,andOtherRelief.pdf> (accessed October 21, 2026).</span>

</div>

<div id="ref-Fatima2024" class="csl-entry">

<span class="csl-left-margin">\[50\] </span><span class="csl-right-inline">K. Fatima, M. Schuckers, G. Cruz-Ortiz, D. Hou, S. Purnapatra, T. Andrews, A. Neupane, B. Marshall, S. Schuckers, A Large-Scale Study of Performance and Equity of Commercial Remote Identity Verification Technologies Across Demographics, in: 2024 IEEE International Joint Conference on Biometrics, 2024: pp. 1–8. https://doi.org/[10.1109/IJCB62174.2024.10744432](https://doi.org/10.1109/IJCB62174.2024.10744432).</span>

</div>

<div id="ref-Stripe2026PAYG" class="csl-entry">

<span class="csl-left-margin">\[51\] </span><span class="csl-right-inline">Stripe, Pay-as-you-go abuse evaluation, Stripe documentation, 2026. <https://docs.stripe.com/radar/pay-as-you-go-abuse> (accessed October 19, 2026).</span>

</div>

<div id="ref-Meltzer2025" class="csl-entry">

<span class="csl-left-margin">\[52\] </span><span class="csl-right-inline">J. Meltzer, V. Chadalapaka, How Stripe Radar responded to a new wave of card testing, Stripe blog, 2025. <https://stripe.com/blog/how-stripe-radar-responded-to-a-new-wave-of-card-testing> (accessed October 21, 2026).</span>

</div>

<div id="ref-Dash2026" class="csl-entry">

<span class="csl-left-margin">\[53\] </span><span class="csl-right-inline">P. Dash, T. Ge, A. Jain, T. Shah, Z. Shang, From Untrusted Input to Trusted Memory: A Systematic Study of Memory Poisoning Attacks in LLM Agents, arXiv preprint 2606.04329v2 (2026). https://doi.org/[10.48550/arXiv.2606.04329](https://doi.org/10.48550/arXiv.2606.04329).</span>

</div>

<div id="ref-Xiong2026MemoryManagement" class="csl-entry">

<span class="csl-left-margin">\[54\] </span><span class="csl-right-inline">Z. Xiong, Y. Lin, W. Xie, P. He, Z. Liu, J. Tang, H. Lakkaraju, Z. Xiang, How Memory Management Impacts LLM Agents: An Empirical Study of Experience-Following Behavior, in: Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), Association for Computational Linguistics, 2026: pp. 623–645. https://doi.org/[10.18653/v1/2026.acl-long.27](https://doi.org/10.18653/v1/2026.acl-long.27).</span>

</div>

<div id="ref-EleventhCir2017Universal" class="csl-entry">

<span class="csl-left-margin">\[55\] </span><span class="csl-right-inline">US Court of Appeals for the Eleventh Circuit, FTC v. WV Universal Management, LLC, No. 16-17727, 877 F.3d 1234 (11th Cir.), 2017. <https://www.courtlistener.com/opinion/4450999/federal-trade-commissioner-v-universal-processing-services-of-wisconsin/> (accessed November 22, 2026).</span>

</div>

<div id="ref-ApexReceiver2018Report" class="csl-entry">

<span class="csl-left-margin">\[56\] </span><span class="csl-right-inline">Temporary Receiver for Apex Capital Group, LLC, Preliminary report of temporary receiver. ECF 31, FTC v. Apex Capital Group, LLC, No. 2:18-cv-09573 (C.D. Cal.), US District Court, Central District of California, 2018. <https://www.courtlistener.com/docket/8438203/31/federal-trade-commission-v-apex-capital-group-llc/> (accessed November 22, 2026).</span>

</div>

<div id="ref-MaderaReceiver2020Report" class="csl-entry">

<span class="csl-left-margin">\[57\] </span><span class="csl-right-inline">Temporary Receiver for Madera Merchant Services, LLC and B & P Enterprises, LLC, Receiver’s interim report. ECF 34, FTC and State of Ohio v. Madera Merchant Services, LLC, No. 3:19-cv-00195 (W.D. Tex.), US District Court, Western District of Texas, 2020. <https://www.courtlistener.com/docket/15975614/federal-trade-commission-v-madera-merchant-services-llc/> (accessed November 22, 2026).</span>

</div>

<div id="ref-MITRE2026F3" class="csl-entry">

<span class="csl-left-margin">\[58\] </span><span class="csl-right-inline">MITRE Center for Threat-Informed Defense, Fight Fraud Framework (F3), version 1.3, GitHub, 2026. <https://github.com/center-for-threat-informed-defense/fight-fraud-framework/tree/d264474> (accessed November 20, 2026).</span>

</div>

</div>
