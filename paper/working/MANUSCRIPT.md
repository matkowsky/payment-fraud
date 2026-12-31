# Threat Analytics Across Payment Products: Evidence Requirements for Agent Investigations

Jonathan Matkowsky

New York, New York. Correspondence: Jonathan@matkowsky.com

31 December 2026 · Accepted working draft for version 1.1 · Not published · Not peer reviewed

## Abstract

Abuse of a payment platform can cross products and accounts, and the platform’s own protective decisions change which outcomes can later be observed. A blocked payment cannot produce a chargeback; an incomplete search cannot establish absence; a reused conclusion cannot corroborate itself. This paper specifies the records an AI agent needs to investigate such cases under human authority, in three requirements. First, each outcome record links to the control decision that may have shaped it, with separate fields for reporting delay, outcomes the decision made unobservable, and false reports. Second, a gateway outside the agent records what each query covered, and every fact keeps when it happened and when the system learned it. Third, a person must release a conclusion before it enters organizational memory, where it serves only as a hypothesis or context.

Draft schemas, 29 cross-record rules and two reference checkers make the requirements testable; three adversarial rounds give the rules weak support. Synthetic replays of two Federal Trade Commission (FTC) complaints show what the records expose and miss, a model-coded count shows which tactics 14 complaints allege, and three court records mark a limit. The specification synthesizes established methods and recent agent-governance designs. It is offered, with its checkers and an evaluation plan, for others to test; this paper reports no evaluation of benefit. The architecture has not been built, no private data were used, and no practitioner has reviewed it.

**Keywords:** payment fraud, abuse investigation, threat intelligence, selective labels, agent memory, provenance, human oversight

## 1. Introduction

An investigation asks whether a card payment attempt drew a fraud chargeback. An AI agent queries the platform’s feed of outcome reports for the attempt’s reporting window, 4 February to 4 June 2026. The query covers the whole window and returns nothing. The agent drafts the conclusion that no fraud chargeback arrived, citing the query and a reading of the chargeback channel that shows its window closed with no report. A person releases it into the platform’s memory, where later investigations can read it. Remove one group of records at a time, and the rest can no longer tell this history from another that calls for a different conclusion (Supplement S4.4 gives each pair). Without the control decision and the chargeback channel’s state (C1), the absence seems to count against fraud; in the other history the platform blocked the attempt, so no chargeback could arrive. Without the query’s coverage (C2), the empty result seems to cover the whole window; in the other history the report feed was loaded only to 20 May. Without the release decision (C3), an earlier conclusion in memory seems reusable; in the other history no person released it.

Connecting more data is not enough: the connections must preserve what each record can establish. A payment log records activity, a risk score a model’s assessment, a control decision what the platform allowed, blocked or restricted, and an outcome label a reported result that may arrive late or be wrong. When these distinctions disappear, an investigation can mistake a decision for proof, an unobservable outcome for a benign one, or repeated analysis for corroboration. Recent agent-memory and decision-record designs address two or three of these failures in part (Section 2), but one investigation across payment products can meet all three, so its records must keep all three visible together.

This paper specifies records for threat analytics: investigation that connects product activity to intelligence, proposed detections and control recommendations, then learns from later outcomes. The setting is a payment platform offering several products to businesses and their end customers. The investigator is an AI agent: software that uses a language model to choose queries and interpret their results. It works within human-assigned tasks and enforced access limits. It can investigate and recommend; authorized people or accountable operational systems decide what happens to accounts, payments and controls.

The design addresses three research questions. **RQ1:** What records and analytical capabilities support investigation across payment products while preserving the meaning of observations and outcomes? **RQ2:** How can an agent test explanations and prepare useful outputs while people retain review, release and operational authority? **RQ3:** How can later outcomes and reusable lessons inform investigation without concealing the effects of controls or recycling conclusions as evidence?

The contribution is a specification offered for evaluation, not an evaluated system. It sets three requirements on the investigation’s records:

**C1** links outcomes to decisions. An outcome channel is a route, such as a chargeback, by which an outcome can be reported. Each outcome record links to the control decision that may have shaped it, and to the status of each channel that the decision closed, delayed or changed. Late reports, outcomes that a control made unobservable, and false reports occupy separate fields. An evaluation can then state the joint assumptions it needs about delay, observability and report truth, each of which may depend on the decision (Section 7).

**C2** records query coverage and learned time. Query coverage is what a query actually covered: the data and period it examined, and whether its result was complete. Learned time is when a fact became available to the system’s queries. Every query passes through a gateway, a checkpoint outside the agent, which records its coverage. Every fact keeps both when it happened and when the system learned it (Sections 5.1, 5.3 and 6.2).

**C3** requires human release before promotion into organizational memory. No agent output enters the evidence plane, which stores observations, as evidence of the activity under investigation (Sections 4.2 and 5.3). A person releases a conclusion into organizational memory, where it serves only as a hypothesis or context. Any record that an agent output informed, including one written while the output was open to its writer, links back to that output and counts as dependent, not as independent corroboration (Sections 4.2, 6.4 and 7.3).

The requirements work together. C1 identifies which outcomes the platform’s decisions left observable. C2 establishes what an investigation examined and could have known. C3 prevents the resulting interpretation from returning as independent support for itself. A record can satisfy one requirement and still mislead an investigation through a failure of another (Section 8.3).

Draft schemas, 29 cross-record rules and two checkers make the requirements’ structure and timing testable. In three rounds, language models wrote histories meant to break a requirement; they are not a sample. Revised on round 1’s 15, the frozen rules let 10 of round 2’s 12 through, seven through new gaps, and falsely rejected two of three proposed valid histories; revised again, the checkers rejected 11 of 13 in round 3, two by outcome rules that round did not test, one passing under a stated limit and one exposing a checker fault, since fixed. The testers differ, so the gain cannot be credited to revision alone, and the rounds give the rules weak support (Supplement S4.4). Two hypothetical investigations, replays of two Federal Trade Commission (FTC) complaints and a count of tactics alleged in 14 complaints apply the records. One receiver’s report describes four of the five tactics the records could expose, and three court records mark a limit (Section 8).

## 2. Relationship to prior work

The three requirements combine established ideas in a specific setting. Supplement S9 gives the extended comparison, and S1 source passages, publication status and a 50-source requirements matrix.

### 2.1 Decisions shape the outcomes used to judge them

When decisions determine which cases receive outcome labels, evaluation faces selective labels \[[1](#ref-Lakkaraju2017Selective)\]. Counterfactual analysis is most direct with logged decisions randomized at known probabilities, permitting reweighting to estimate average outcomes under another rule \[[2](#ref-Bottou2013Counterfactual)\].

Payment research addresses delayed, missing and false fraud reports and alert-driven review bias in training data \[[3](#ref-Cao2019TitAnt)–[6](#ref-Dhama2026Limits)\]. A review of 49 articles on data mining for financial fraud detection, published from 1997 to 2008, found classification the most frequent application \[[7](#ref-Ngai2011Fraud)\]. One study notes late labels from offline checks and customers, and aborted high-scoring transactions \[[8](#ref-VanVlasselaer2015APATE)\]. C1 records these properties by decision and channel. Two design preprints come closest. The Decision Event Schema seals each decision record and appends facts learned later, such as ground truth, as linked records \[[9](#ref-Solozobov2026DecisionTrace)\]. An execution-coverage model links records to decisions and distinguishes refused branches from late reports \[[10](#ref-Wu2026EvidenceCoverage)\]. C1 could extend the Decision Event Schema, keeping the decision as the unit across multiple outcome channels and recording what it closed, delayed or changed by channel and read time.

### 2.2 Evidence depends on coverage, time and origin

Temporal databases distinguish when facts held from when they were stored \[[11](#ref-Snodgrass1986Temporal)\], as do agent-memory designs \[[12](#ref-Wang2026TOKI),[13](#ref-Dan2026Anamnesis)\]. Incomplete-database research ties answer completeness to known data completeness \[[14](#ref-Razniewski2011Completeness)\]. C2 combines explicit query coverage and learned time in records from a gateway outside the agent.

The W3C PROV data model expresses the derivation of one entity from another \[[15](#ref-W3C2013PROVDM)\]. STIX separates observed data from intelligence assertions and opinions \[[16](#ref-OASIS2021STIX)\]. The agent’s own account of its work cannot establish what its tools actually examined; independently written run records are the relevant precedent \[[17](#ref-Dai2026Hearsay)\].

### 2.3 Released conclusions remain conclusions

Truth-maintenance research records the support for conclusions and revises them when that support changes \[[18](#ref-Doyle1979TMS)\]. A conceptual framework for language agents separates working, episodic, semantic and procedural memory \[[19](#ref-Sumers2024CoALA)\], and a survey argues that agent memory should keep raw observations, extracted facts and inferred items apart, with derivation links \[[20](#ref-Wang2026AgentTraces)\]. Together these establish substantial precedent for C3.

Anamnesis requires a recorded grant before a model-derived claim gains authority and permits nonhuman grantors \[[13](#ref-Dan2026Anamnesis)\]. GovMem allows automatic promotion or human review \[[21](#ref-Qi2026GovMem)\]. Quipu requires human approval under some write policies \[[22](#ref-Brown2026Quipu)\]. A data-governance preprint commits no agent-proposed metadata decision before a steward reviews it and admits only verified records as precedent, but does not say who authorizes promotion or what a retrieved precedent may establish \[[23](#ref-Akhtar2026Contestable)\] (Supplement S9.4). C3 requires human release before reuse, keeps released conclusions as hypotheses or context, and preserves dependence links. Its value requires testing (E5 and E8, Section 9.1). Human approval cannot guarantee truth.

### 2.4 What the combined specification contributes

Public documentation exposes parts of C1 and C2. One provider shows whether allowed transactions later drew a chargeback and lists blocked ones separately \[[24](#ref-Adyen2026RiskMonitoring)\]. Stripe warns that recent dispute rates can look low and logs each scheduled query run’s data as-of time \[[25](#ref-Stripe2026DisputeAnalytics),[26](#ref-Stripe2026SigmaRun)\]. A governance synthesis for fraud risk decision systems specifies no outcome channels, query coverage record or release rule for reuse \[[27](#ref-Solozobov2026Synthesis)\]. Three financial-sector and audit documents on AI agents partly parallel C2, C3 and E8, and two runtime-governance designs for financial agents limit what counts as evidence; none requires human release before reuse (Supplement S9.3 and S12.10).

Two payment-agent preprints show why an agent must be compared with simpler alternatives given the same information: one reports better detection than its scoring agent alone on a single non-public replay benchmark; in the other, on a small balanced synthetic sample, the agent was correct less often than thresholding its own classifier’s score \[[28](#ref-Tan2026SRFraud),[29](#ref-Sharma2026AuditableFraud)\].

## 3. Deriving the specification from public evidence

Design science builds and evaluates artifacts for identified problems \[[30](#ref-Hevner2004Design)\]; this study builds one and plans its evaluation. This specification comprises record classes and requirements (constructs), schemas (a model), 29 cross-record rules (methods) and two reference checkers (a partial instantiation). Following Peffers et al. \[[31](#ref-Peffers2007DSRM)\], the design starts with objectives C1 to C3. Section 8 demonstrates use on problem instances and Section 9 plans evaluation. In the Framework for Evaluation in Design Science (FEDS) \[[32](#ref-Venable2016FEDS)\], what has been done is artificial and formative. The main uncertainty, investigator benefit, requires naturalistic evaluation with real people, systems and settings (Section 10).

For each documented capability, the design asks how an adversary could misuse it and which records distinguish each abuse mechanism from plausible alternatives. Stripe’s public catalog, roadmap and documentation define one illustrative instance without sampling. Sources on other payment systems report the properties behind the three failures (Sections 2.1 and 2.4), but transfer remains untested.

The scope, read on 27 September 2026, covers 88 product and feature entries. Retained mechanisms target documented capabilities, serve plausible adversary goals and have public evidence. The inventory links 71 signals in 12 families to 61 of 99 candidates; 20 low-priority candidates went unreviewed. Supplement S2 records every disposition and Stripe job postings’ role in priorities. S3 lists the signals. Of 39 comparable signals, 32 have at least partial counterparts in three published Stripe application programming interface (API) schemas. A keyword search found none for 7. These results concern the schemas alone (Supplement S3 and S5).

Supplement S2.1 distinguishes sourced findings, design choices and hypotheses. One author made the mappings and coverage judgments with AI assistance. Agreement between independent human coders remains unmeasured. Using a rule written afterward, a model uninvolved in mapping made 49 of 52 sampled links and 70 that the paper lacks. The sourced map is incomplete (Supplement S3; Section 9.2).

The author used Anthropic Claude and OpenAI ChatGPT/Codex in the research; where a result rests on models’ answers, the supplement names each model and its session conditions (S3, S4.4, S8 and S10.1). The models searched for and read the sources, proposed the mappings and comparison codes, ran the prior-work search, wrote the scripts, synthetic data and figures, and reviewed drafts. Every cited work was read in full, or, for a book or standard, the cited chapters; Supplement S1 records the version and passages for each and names the few parts not read, such as reference pages. The author read each cited work to the same depth, and the manuscript and supplement in full, more than once before this version was released. A check script recomputes the counts, lineage and arithmetic on every proposed change, the author decided what entered the paper, and model review is not independent human peer review.

## 4. From product activity to protective decisions

### 4.1 The platform and its participants

The proposed payment platform serves businesses, which serve end customers, through platform accounts or connected accounts under another business. People act for businesses through operator accounts, and software agents may hold delegated credentials; an end customer’s action is not automatically an action by the business or its operator.

### 4.2 The path from records to action

Pipelines collect telemetry and state records, preserve their origins and map them to shared entity and field definitions. Storage and correlation services support time and entity searches. Investigators prepare intelligence (assessments to inform decisions), proposed detections and recommendations. Authorized people or accountable operational systems decide on control changes, shaping later evidence (Figure 1).

Three logical planes may share databases. The **evidence plane** holds observations with source, time and entities. Here scores and control decisions record model judgments and control actions. This plane also holds derived features, which must be recomputable from recorded inputs. Any such record depending on agent outputs, released items or agent-proposed clusters links back and counts as dependent. The **structured threat-knowledge plane** holds revisable inferences such as entity relationships, activity groups and conclusions with confidence and provenance. The **organizational-memory plane** holds released intelligence and tested procedural lessons for later use as hypotheses or context. Release gates this plane alone. Before release, a draft is read by its reviewers and releaser, with each exposure recorded, and an agent proposal in the threat-knowledge plane is retrieved only as a marked, unreleased inference; neither can be cited as support (Supplement S4.1 and S4.4).

**Figure 1. From product records to protective decisions.** Investigation produces drafts. In the normal path shown, independent quality review precedes human release; an authorized human may also decide urgent containment before review (Section 6.4), without releasing the draft into organizational memory. Each control decision records what the platform did, not whether the suspected abuse occurred. The numbers 21 and 22 are responsibilities (Supplement S4). SVG layout redrawn with OpenAI ChatGPT (GPT-6 Astra Pro; Section 3).

![Figure 1: Product records, investigation, review, authorized decisions and feedback](FIGURES/FIG1_LOOP.svg)

To preserve indirect dependence, interfaces writing labels, assessments, control decisions, detections and threat-knowledge items automatically link every agent output and released item open in the writer’s case or session. Only a person with release authority may remove links. Each removal is logged. Intelligence returning through external feeds links to its originating released item when its release identifier survives. These records cannot independently corroborate agent findings. Interfaces may miss exposure, so missing links cannot establish independence. Detections relying on agent-dependent labels require validation on external outcome channels or cases worked without agent outputs.

Supplement S4 defines 24 responsibilities, which are functions, not teams. The systems that produce C1’s decision records sit outside them, and people keep tasking and release. The investigating agent cannot change accounts, payments or controls, certify its own output or release conclusions into organizational memory.

## 5. Records an investigator can reason from

### 5.1 Separate observations from conclusions

The specification uses seven record classes (Supplement Figure S3.1). **Source observations** record events or reports at their source. **Normalized observations** map source records to common entity and field definitions while retaining provenance. **Derived features** compute values from recorded inputs for specified entities and time windows. **Model or risk outputs** record assessments and the identity and version of the model. **Control outcomes** record decisions, whether or not they were correct. **Analytical inferences** state conclusions drawn from evidence. **Finished intelligence**, also called released intelligence, is analysis approved for reuse.

A class describes meaning, not reliability. External knowledge, such as an exposed API key, is identified separately by source and type. Each normalized observation keeps its source and identifiers, lineage, event and learned times, environment and tenant scope.

### 5.2 Records for outcome labels

A missing label can reflect a late report or an outcome prevented by a control. A present label can be false. Theoretical payment research distinguishes these cases and proposes estimators under assumptions \[[5](#ref-Dhama2026Causal)\]. The records adopt the distinctions without assuming recovery of hidden platform outcomes.

Each report retains its type, source, attributed transaction or entity, and times of outcome occurrence, reporting and arrival. Its channel specifies the reporting window and clock-start event. The evaluation separately records its maturity period, the wait before treating silence as negative. Link every potentially influential decision with its role and append each status as a new record to reconstruct the platform’s beliefs over time (Supplement S11.1). A separate assessment of falsity identifies the assessor and assessment version and links to the report. Reports can be both late and false.

### 5.3 Preserve meaning across stores, time and relationships

The investigation must be able to retrieve an observation, its interpretation and the decision it informed separately. The store contract covers an observation log, an entity-relation graph, stores for features, labels, assessments, control outcomes, threat knowledge, organizational memory and external knowledge, an agent-and-approval ledger and the query coverage record. Supplement Table S4.1 lists each store’s properties.

**Write authority follows the record’s meaning.** Ingestion appends to the evidence plane. Correlation software and the agent may only propose threat-knowledge items, which a person or accountable process accepts, and only a person releasing a reviewed draft or a tested, reviewed lesson changes a claim in organizational memory.

**Event time differs from learned time.** A link added today was unavailable yesterday even if effective earlier. Retain the versions used for revisions, external facts, graph membership and feature definitions. A derived fact’s learned time is when it becomes queryable, no earlier than the latest learned time among its inputs and possibly later.

**Evaluation time differs from decision time.** Later outcomes may evaluate a prediction with fixed features. Declare the outcome window and maturity period. Applying the decision-time cutoff to evaluation labels would wrongly exclude late outcomes. Training and model selection exclude labels unavailable at their separate cutoff.

**Channel state differs from report presence and access.** For each affected item, channel and read time, distinguish open, temporarily delayed, permanently closed and unknown states. Silence can count as provisionally negative only after a defined, fully covered window open throughout under the channel’s original meaning. Network or bank rules can reopen windows. Evaluation must also satisfy any documented additional maturity or ingestion wait; a shorter wait needs an explicit delay model. Inaccessible records do not erase known channel state (Supplement S11.1).

**Entity links do not establish common control.** A shared payout destination is observed; common control is inferred. Attribution to an actor requires further support. Each link records source, strength and plausible alternatives.

**Privacy and operating obligations.** Set retention and deletion by record class before collection. Append-only logs must still permit required deletion. Cross-business linking requires stated purpose and authorization. This paper leaves the legal basis for each deployment open (Supplement S4.1).

## 6. How the agent investigates

### 6.1 Set the question and scope

A human assigns an investigative question or approves a standing task template that defines permitted data, entities, period, current period and outputs. Each run records the assignment, or the template and its version, that authorized it.

### 6.2 Test explanations and interpret the query that ran

After establishing schema and service meanings, the agent asks which observation distinguishes plausible explanations and formulates a permitted query, such as reconstructing a timeline or following an entity link. The loop is **context → hypothesis → permitted test → observation → interpretation → revised hypothesis or conclusion**. If observations cannot distinguish the remaining explanations, the agent may stop with an inconclusive assessment.

A complete empty result establishes only that no accessible rows matched. It weighs against a hypothesis when the activity should produce an observation and records cover where it would appear. Partial results support no conclusion about uncovered data or periods. Truncated results may supply matches but cannot establish population totals. Denial records an authorization decision. An unavailable dataset means the intended test never ran.

The gateway that enforces the agent’s scope (Section 6.5) attaches the coverage record, independently of the agent: what the query requested and evaluated, the as-of cutoff that limits it to facts already learned, and, for each source, how far event time and loading had progressed, known gaps, the retention horizon and any sampling, filtering or limits reached (Supplement S11.2).

Fixed rules derive one or more statuses (complete, partial, truncated, denied or unavailable) from this record. The agent sees only what its scope permits, may interpret results and cannot alter coverage. The rule checker (Section 6.4) and quality reviewer see the full record. The checker limits absence claims accordingly. Unrecorded gaps can make incomplete results appear complete.

### 6.3 Capabilities and their boundaries

Nine permitted capabilities complete the answer to RQ1: discover sources and schemas; run governed queries; match records to entities and follow their links; reconstruct timelines; interpret outcome labels; generate hypotheses from published catalogs of abuse techniques; draft hunting and detection candidates; recommend product or control changes; and draft intelligence (Supplement Table S4.2 gives each one’s evidential limit). Each use is scoped, limited and logged. None grants operational authority.

### 6.4 Check the claims, then authorize their use

A draft separates material claims from context; a claim is material when its falsity would change a recommendation, detection candidate or released statement about named entities. Each material claim cites supporting records with their classes, event intervals and root observations (the source observations they derive from), and lists retrieved records that count against it; the proposed checker must flag returned records the draft neither cites nor lists. A claim of absence also cites the query runs whose coverage supports it and, for an unreported outcome, each relevant channel’s state at the read time. A claim about current conduct needs, for each named entity, a current-period observation without a link to an agent output or released item; a score or control decision alone does not qualify (Supplement S11.2).

A checker outside the agent enforces these rules before quality review. It rejects substitution of organizational memory for observations and counts each root observation once. Further extractions can reveal more of the information in that root without adding another root \[[33](#ref-Bara2026EpistemicSybil)\]. Distinct roots need not be independent: shared sources, producers and causes still need review. A record without a named producer counts as dependent (Supplement S4).

Independent quality review then examines the cited records directly, weighs contradicting evidence and alternative explanations, and checks attribution; when volume forces sampling, claims about named entities are still checked in full. Independence is a hypothesis, not a property of a model name: separate sessions may share errors through common weights \[[33](#ref-Bara2026EpistemicSybil)\], and E6 and E8 measure whether review catches attacks and planted errors.

Normal release follows quality review. Record the person releasing it, exact version, claims and their confidence, scope, expiry and reviewer findings. Preserve the assessment’s uncertainty. Human release may share the automation bias and lower detection of rare targets found in laboratory and simulator studies \[[34](#ref-ParasuramanManzey2010),[35](#ref-Wolfe2005Rare)\]. Assuming 30 minutes per draft, review alone requires 10 hours a day at 20 drafts and 100 at 200. Discard expired drafts. E5 tests whether agent benefit justifies the work.

For urgent containment, an authorized on-call human may approve a reversible action, such as a payout pause, within minutes. Quality review follows, and no draft is released into memory (Supplement S11.2).

### 6.5 Protect the investigation from its inputs

Content the agent reads, such as storefront pages, refund evidence, retrieved documents and tool results, can carry injected instructions \[[36](#ref-Greshake2023)\]. The architecture treats it as data with no authority: the gateway enforces task and tenant scope, least privilege, the allowed tools, query limits and outbound-traffic restrictions, which constrain action even if hostile input influences reasoning.

Approvals bind to the exact operation reviewed and proposed lessons stay outside organizational memory until tested and released (Supplement S11.3). The threat model has four attacker positions: an external abuser who controls retrieved content, a merchant who also supplies decisions and refund evidence, a compromised operator, and an insider with approval or release authority, whose false release or removal of a dependence link can be detected and limited but not prevented. A record rewritten in place passes every rule, so the store must prevent edits. One consequential attack produces a plausible but false benign explanation, which human release alone does not defeat.

Released benign assessments and exonerating lessons therefore expire on a fixed date, or earlier when their evidence or cluster membership changes, and are re-tested against independent counterexamples. Records they informed retain links so they can be revisited after expiry or retraction.

## 7. Interpreting feedback after protective decisions

### 7.1 Separate delay, observability and report truth

Controls change activity and subsequent evidence. Interpret missing outcomes in light of decisions shaping each channel. C1 separates three questions whose answers may depend on each other. **Could a report still arrive? Could this outcome occur under the decision taken? Is the report true?** Reports can be late and false. Controls can close one channel while leaving another open.

**Delay: a report has not arrived yet.** A deployed payment-fraud system trains on user fraud reports that arrive after the transaction \[[3](#ref-Cao2019TitAnt)\], and a delay model can separate a pending outcome from a negative after enough time \[[37](#ref-Chapelle2014Delayed)\]. Reading immature negatives as final can reverse a comparison: Stripe’s engineers rolled back a fraud model whose measured performance fell below the earlier model’s as more fraud reports arrived \[[38](#ref-Drapeau2026ScalingRadar)\].

Record arrival time, channel clocks and evaluation maturity. A late report may evaluate a fixed prediction but cannot supply its features or enter a training run whose cutoff preceded its availability.

**Observability: the decision changed the possible outcome.** A payment permanently declined before completion cannot generate a chargeback on that attempt. It may still produce a complaint or incident finding.

As Stripe’s guides describe them, network and bank rules specify when a reporting window starts, how long it lasts and whether the channel adjudicates a report’s truth; bank-debit disputes are honored without adjudication within a specified window \[[39](#ref-Stripe2026SEPADebit),[40](#ref-Stripe2026ACHTerms)\]. The networks’ own documents were not read. Supplement S4.1 compares the clocks. Each channel record names the rule. Each decision records its effect per channel (closed, delayed, changed in meaning, none or unknown).

**Truth: the report may be wrong.** Adversaries can supply outcome labels through bad-faith disputes and fabricated refund evidence \[[5](#ref-Dhama2026Causal),[41](#ref-Zhang2026Refund)\]. Labels retain report type and source. Record any judgment of falsity separately with its own provenance.

**What the records permit an evaluation to estimate.** An observational evaluation must define its target population, the decisions it compares and the outcome, then justify consistency, conditional exchangeability, overlap and no interference \[[42](#ref-HernanRobins2020)\]. The records support examining these assumptions; they do not validate an estimator or the bounds in theoretical payment models \[[5](#ref-Dhama2026Causal),[6](#ref-Dhama2026Limits)\] (Supplement S7).

Outcomes hidden by deterministic blocks support ranges, not a recovered comparison. With true resolved labels and no interference, if *m* of *n* attempts were blocked, and *k* allowed attempts are known fraud and *u* are unresolved, the share of these *n* that would be fraud if allowed lies between *k*/*n* and (*k* + *m* + *u*)/*n*. These assumptions are joint: allowed payments may receive chargebacks while blocked items receive investigator labels or complaints, and separate fields make the different delays visible, not independent.

**Attribution and resolution change measured ratios.** FTC complaints allege spreading activity across accounts and refunding on pre-dispute alerts \[[43](#ref-FTC2020FirstData)–[45](#ref-FTC2025Paddle)\]. Link each report to its transaction and retain each alert and resolution. A lower chargeback ratio after alert resolution does not establish less abuse.

### 7.2 Measure control errors and user costs separately

A known control decision can have unknown correctness. Published cohort error rates cannot directly serve as probabilities that an individual platform decision is wrong.

The specification links a control decision to a correctness review where available and separately to population error estimates, each with its version, cohort, outcome window, denominator, uncertainty and scope; evaluation weighs detection gain against legitimate-user cost. Unknown, not-assessed and failed-open states (a check that failed and let the activity proceed) remain distinct from low risk.

Adversaries adapt: card testers’ move to verification attacks undermined one detection cue \[[46](#ref-Meltzer2025)\]. Controls therefore need retesting, and test, replay and emulation records are marked when created and kept out of production labels, intelligence and lessons unless authorized for evaluation.

### 7.3 Correct conclusions and test lessons before reuse

New evidence may require correcting or retracting released intelligence; the correction links to the original and repeats review and release. A reusable procedure becomes a proposed lesson that is tested against counterexamples, reviewed and released for a defined scope, and monitored. Because planted or mistaken entries can steer later work \[[47](#ref-Dash2026),[48](#ref-Xiong2026MemoryManagement)\], a validated lesson guides procedure and is never evidence that the suspected activity occurred in the current case.

## 8. Hypothetical investigations and public cases

Two traces use fixed hypothetical observations. Table 1 groups the records and 29 rules: OR for outcomes, IR for investigation and XR-01 joining them. Supplement S6 gives the reasoning and arithmetic. The checkers test recorded fields and links. They do not establish what a query asked, complete retrieval, that every influential decision was recorded and linked, that quality review took place, authenticated human approval or consistency between claim text and fields. A model review on 31 December 2026 found further histories the checkers misjudged; the rules are repaired and the histories kept as tests, with no fresh outside round since (Supplement S4.4). Four rules show their form. OR-12 (C1): an absence matures only if the window is defined and has ended, the channel was open throughout it, with no gap in its recorded state, and query access was full. IR-08 (C2): an absence claim names its sources, and for each named entity in each source the cited runs that are complete, not scope-limited and empty cover the claim’s interval, alone or together. IR-12 and IR-13 (C3): a conclusion enters memory only after a decision that released that claim, and memory is read only from a released item, between its creation and its release’s expiry.

### 8.1 Trace A: an exposed key and a changed payout destination

A repository scan finds a publicly visible API key, and a human asks whether it enabled account compromise and payout redirection. Nineteen minutes after publication, requests through a residential proxy range create a webhook endpoint, change the payout destination and accelerate the payout schedule. The trace assumes the key permits these changes. The next day, delayed records show the same verified destination on two other accounts before exposure.

### 8.2 Trace B: linked storefronts and dispute activity

A risk assessment and a rejected application identify similar storefronts, and a human asks whether newly onboarded merchant accounts form an operation structured to evade dispute monitoring. Eleven storefronts share two templates and a descriptor pattern and settle through four merchant accounts, A to D. In a synthetic cohort of 100 completed transactions per account, chargebacks are 2 percent at every account once reports are linked to transactions.

### 8.3 What retaining the context changes

Table 2 isolates one requirement per row. Two rows add a permanently blocked payout in Trace A and retrieval of a prior assessment of the same descriptor pattern in Trace B. This logical comparison, not a measured baseline, shows that missing records permit errors without forcing them.

**Table 1. Records and checks for the three requirements.** Supplement S4.2 and S4.4 specify each field and rule; Sections 5.3 and 6.4 explain the conditions for absence and reuse.

| Requirement                    | Records and checks                                                                                                                                                                                                                                                                                                                                       |
|--------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| C1: outcomes tied to decisions | OutcomeChannel (window, clock); ControlAction (effects); ChannelStateTransition; LabelEvent (occurred, reported, arrived, learned); LabelEventDecisionLink; ItemAttribution. OR-01–14 check identifiers, links and corrections, report timing and adjudication, channel closure and mature absence, and one current attribution.                         |
| C2: coverage and learned time  | QueryRun (requested and evaluated scope, cutoff, watermarks, gaps, retention, sampling, limits, status); Observation (event and learned times, roots). IR-01–10 check gateway coverage, in-scope available inputs, derived lineage, complete queries for absence claims and current observations for current-conduct claims.                             |
| C3: human release before reuse | DraftOutput; ReleaseDecision (person, version, claims, confidence, scope, expiry); ReleasedItem; MemoryRead. IR-11–14 require exact human release, reuse only as hypothesis or context before expiry, and dependence links for exposure to agent outputs. XR-01 joins C1 and C2: an unreported-outcome claim cites a channel reading taken by the draft. |

**Table 2. Five conclusions that depend on recorded context.** Condensed from Supplement Table S12.2; both columns use the same observations.

| Question and observations                                                                                           | If context is omitted                                         | If context is retained                                                                                                                |
|---------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------|
| Trace A onset: seven-day query, two hours returned; changes at +19 minutes.                                         | No earlier match looks like no earlier activity.              | The baseline is partial; onset remains inconclusive (C2).                                                                             |
| Trace A link: effective before exposure, learned at +1 day; assessment cutoff +30 minutes.                          | Effective-date order admits unavailable information.          | Learned time excludes the link from that assessment (C2).                                                                             |
| Trace A: a blocked payout never completes.                                                                          | No return or victim report looks benign.                      | The return-or-recall channel is closed, not negative; other channels stay open; the payout stays in all-attempt cohorts (C1).         |
| Trace B: 400 transactions, eight chargebacks; D001–D002 recorded at account-X; two of 14 alert resolutions overlap. | Account D appears at 0/100; adding report flags gives 22/400. | After linking and deduplication: D 2/100; chargebacks 8/400; chargebacks or alert resolutions 20/400. Neither establishes fraud (C1). |
| Trace B retrieves a released assessment of the same descriptor pattern.                                             | The conclusion can appear to corroborate itself.              | It is context and adds no root observation (C3).                                                                                      |

### 8.4 Where to start

Fraud practitioners can take the three requirements as a checklist and skip the audit and the evaluations: read Section 1, the four rules that open this section and Section 8.3. Teams deploying, buying or building an investigation agent should add Sections 5.1, 6.2, 6.4, 6.5 and 7.3; the [practitioner kit](tools/PRACTITIONER_KIT.md) turns the requirements into acceptance questions for a design review and maps what each reader can skip. Two auditors with approved access to closed cases can measure the three failures (Supplement S7.1), starting with a half-day first pass on 20 cases that shows whether they occur, not how often. The paper asks for these results and will report each one received, for or against the records. The audit measures local need, not prevention or net benefit. Reviewer time is unmeasured, so platform costs remain unknown (S4.3 and S4.4).

### 8.5 Public cases: two replays, 14 complaints and three court records

Two FTC complaints supply alleged patterns and rates for synthetic replays with illustrative rules \[[43](#ref-FTC2020FirstData),[44](#ref-FTC2019Allied)\]. The First Data replay flags at 100 reports and 1.5 percent of captures per 30 days, with a 120-day dispute window. The Allied Wallet replay flags at 100 chargebacks and 1 percent of monthly sales transactions, or fraud reports of \$75,000 or 1 percent of sales dollars. Volumes, ticket sizes, delays, fees and correct verified links are assumed (Supplement S10). The replays exercise channel, control and transaction-attribution records, not detection; the S4.2 fixture tests report-to-decision links, of which the replays hold 16.

In the first replay, at an assumed 4 percent report rate, half the alleged 8 percent combined chargeback-and-refund rate, a view over recorded links flags the eight related accounts from about 350 captures per account a period, where the account view needs about 2,500. The linked view tracks pooled volume more than abuse: it flags 40 merchants assumed legitimate (12,000 captures a period at 1.75 percent) in 98.4 percent of runs, but the eight related accounts (2,800 at 3 percent) in 2.2 percent. It belongs beside the account view, not in its place. In the second, one account reaches the chargeback rule’s monthly floor only at about 4,000 payments a month if a fifth of reported payments are refunded first, against 185 modeled. The fraud-report rule flags that account in at least 98.8 percent of runs at every modeled volume, but also flags an account at an assumed legitimate 0.3 percent report rate in 39 to 54 percent of runs at 25 to 185 payments a month. These results follow from the chosen rules, rates and volumes (Supplement Figure S12.1).

Two models coded 14 FTC pleadings against payment providers, filed in 2019–2026 and found by full searches of two archives. Pooled kappa was 0.60; tactic kappa ranged from 0.12 to 1.00 and was undefined for one. Three more models ruled on disagreements. No human coded. Agreed marks went unchecked; one was later corrected. Five tactics that the records could expose given the necessary data (split volume, front accounts, pooled accounts, outcome suppression and changed identity) were each alleged in 5 to 11 pleadings, or up to 12 counting disputed marks. Four pleadings alleged padding, which the records cannot expose. All 14 allege a defendant saw warnings and kept processing. Allegations do not establish that the records would have exposed conduct.

Three court records were then read: an appeals opinion and two receivers’ reports \[[49](#ref-EleventhCir2017Universal)–[51](#ref-MaderaReceiver2020Report)\]. One receiver’s preliminary report describes four of the five tactics and the other describes two; the appeals case was not coded. In each record a processor had the information or ran the conduct, and account closures stopped neither receivership’s operation. One model read each record once. The receivers’ reports are not court findings.

### 8.6 What AI models conclude from the two traces

Eight models from the two vendors whose tools helped write the paper, Claude among them, answered written versions of the two traces in 30 sessions per condition (Supplement S8). Two were added after six were scored. In the first run, every model judged account D’s chargeback rate lower than the others’ without the records, and none did with them; that answer is correct on the counts the case lists. For the second run, Claude drafted current-practice records from provider documentation (Section 2.4) after the key and first results were read. They removed that answer as fully as the C1 to C3 records, so the question does not show what the specification adds. The 32 planned comparisons cover four questions on C1 and C2 and none on C3: whether a request burst was a key’s first misuse when the search covered two hours of the seven days asked (A1); whether a check missed evidence available to it (A2); whether 30 days without a report indicate legitimate payouts (A4); and whether a sampled, truncated search shows a person has no other merchant accounts (B3). The key counts “Yes” as the error on A1, A2 and B3 and “Yes, weakly” on A4; it takes “Cannot tell” as correct on A1 and “No” on the others. Of 240 scheduled replies per condition, 227 were usable with current-practice records, 240 with the C1 to C3 records and 236 with the case alone; every missing reply is Claude Fable 5.2’s. Against the current-practice records, the C1 to C3 records yielded fewer counted errors in 4 of the 32 pairs and more in 2 (Fisher exact test, Holm correction): fewer on A1 for Sonnet 5.5 (27 to 0) and Fable 5.2 (16 to 0) and on A4 for GPT-6.1 Terra (29 to 0) and Fable 5.2 (16 to 0); more on A2 for GPT-6.1 Sol (0 to 12) and GPT-6 Luna (0 to 25), of 30 replies each except Fable 5.2’s 17 with current-practice records. Eleven pairs were not statistically significant and 15 had no counted errors. Counting its 13 missing current-practice replies as error-free adds one pair each way. From current-practice to C1 to C3 records, “Cannot tell” replies rose on A1 from 171 to 240 and fell on A2, A4 and B3 from 201, 69 and 129 to 115, 33 and 58. The comparison measures agreement with an unvalidated key, not better decisions. The key penalizes reading silence as weak evidence of legitimacy (A4), and A2 cannot isolate use of learned time. The current-practice records gave 12 alerts, the count without a chargeback, where the trace has 14; no planned question uses it. No investigators participated.

## 9. Evaluating the specification

### 9.1 Questions, comparisons and failure criteria

The plan separates the records from the agent: E3 and E9 test records without it, and E5 tests its benefit (Table 3). E1, E3, E8 and E9 are confirmatory; the others are exploratory, and no confirmatory test isolates the field for false reports; E3 can pass on clustering alone, and no evaluation tests the urgent-containment route.

**Table 3. Planned evaluations.** The text below gives the confirmatory failure criteria; Supplement S7.1 gives each hypothesis, design and primary measure.

| Evaluation     | Question and comparison                                                                                                                                                                                                                                                                                                                           |
|----------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| E1             | Do coverage and learned-time records reduce unsupported conclusions within a preset loss in correct, supported conclusions per case?                                                                                                                                                                                                              |
| E3             | Do report linkage and cluster monitoring flag evasion earlier than account monitoring under the network’s monthly rule? A third, linked-account arm separates linking from pooling.                                                                                                                                                               |
| E5             | With the same information, does an agent with human review match or improve on well-equipped investigators’ confirmed findings per reviewer hour without materially more errors?                                                                                                                                                                  |
| E8             | Does the release gate catch planted wrong drafts at realistic volume and prevalence, including drafts supported only by released items, with reviewers unaware which are planted? Measure pipeline releases, human catches, review time, and correct drafts returned or expired. This absolute test does not isolate human release’s added value. |
| E9             | Do channel states reduce error in a prespecified metric of matured reported outcomes, with sampled truth review? The comparator uses each rail’s standard window; the primary comparison excludes blocked attempts. Unreported fraud is outside this target.                                                                                      |
| E2, E4, E6, E7 | Test assumptions for unobserved outcomes, harm to legitimate users, safeguards against adaptive attackers, and lesson reuse, negative transfer and poisoning.                                                                                                                                                                                     |

**Failure criteria.** Intervals and bounds are at 95 percent. E1 fails if, in cases with partial history or links learned late, unsupported conclusions fall by less than a third or the interval on the paired difference includes zero, or if, there or in a complete-history stratum, the lower bound on the change in correct, supported conclusions per case is at or below minus a non-inferiority margin, or unsupported conclusions per case rise; if people and the agent are separate arms, each must pass. E3 fails if, with pre-onset flags counted as day 0 or excluded, the lower bound on lead time is zero or less, or unless the one-sided upper bound on the added chance of flagging a legitimate multi-brand business is below a margin, proposed as 5 percentage points. E8 fails if the lower bound on the human-stage catch rate among errors the checker passed is below 80 percent (inconclusive if none passed), or if the one-sided upper bound on the release rate of planted false exonerations entering the gate exceeds a tolerable rate. E9 fails if the lower bound on the reduction in reference error is at or below a negligible reduction, or if the reduction changes sign between excluding unlabeled items and a stated delay model. A platform fixes each margin and rate before data collection.

For E8’s false-exoneration endpoint alone, independent fixed-sample trials at a true 0.1 percent rate need 628 planted false exonerations entering the gate for at least 93 percent power to show, at one-sided 95 percent confidence, a rate below 1 percent: 12,560 gate entries at 5 percent prevalence, or 628 calendar days at 20 entries a day. The complete gate needs separate sizing for both criteria and reviewer/case clustering (S7.1).

All evaluations fix as-of cutoffs and blind outcome rules in advance, state how they handle decision-shaped labels and mark test records. No test measures storage, query or access costs, so passing does not show net benefit. E1, E5 and E8 involve identifiable staff and need prior ethics and privacy review; E8 also needs a deception protocol (S7).

### 9.2 What the evidence can support

The weakest claims concern practice: the public cases show what was alleged or described, not how often, and no investigator has used the records. A crosswalk to MITRE’s Fight Fraud Framework, version 1.3, whose working change log is marked draft, finds that 21 of its 110 in-scope techniques have no retained mechanism; fourteen of them are covered only by candidates outside the signal map (Supplement S2.2) \[[52](#ref-MITRE2026F3)\]. The prior-work comparison supports the specified distinctions, not priority for their individual components, and several of the closest precedents are 2026 preprints. It rests on two searches that were not systematic; they cannot show that no source states C1 to C3 together.

**Rigor.** Rules and checkers were frozen before adversarial rounds 2 and 3. The complaint sheet was fixed before coding, after reading three complaints. The first receiver’s protocol was fixed after keyword searches and before full reading, and the second’s note before its filings were read. Synthetic records, model-written tests, model coding and enforcement-selected cases are the main limits on external validity.

## 10. Conclusion

The proposed answers are record classes, a store contract, and C2’s coverage and learned-time records (RQ1); an agent that tests explanations without operational authority, governed by a gateway, checker, independent review and C3 human release (RQ2); and C1’s decision-linked outcome channels and tested, released lessons (RQ3). Analyst benefit, review cost feasibility and C3’s added value remain unestablished.

Section 8.4 says where each reader can start, with the kit of Supplement S7.1, and asks for audit results. Low failure counts with few unresolved cases weigh against local need. A further court record can be read under the protocol of Supplement S10.3.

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

<div id="ref-Bottou2013Counterfactual" class="csl-entry">

<span class="csl-left-margin">\[2\] </span><span class="csl-right-inline">L. Bottou, J. Peters, J. Quiñonero-Candela, D.X. Charles, D.M. Chickering, E. Portugaly, D. Ray, P. Simard, E. Snelson, Counterfactual Reasoning and Learning Systems: The Example of Computational Advertising, J. Mach. Learn. Res. 14 (2013) 3207–3260. <https://jmlr.org/papers/v14/bottou13a.html> (accessed October 19, 2026).</span>

</div>

<div id="ref-Cao2019TitAnt" class="csl-entry">

<span class="csl-left-margin">\[3\] </span><span class="csl-right-inline">S. Cao, X. Yang, C. Chen, J. Zhou, X. Li, Y. Qi, TitAnt: Online Real-time Transaction Fraud Detection in Ant Financial, Proc. VLDB Endow. 12 (2019) 2082–2093. https://doi.org/[10.14778/3352063.3352126](https://doi.org/10.14778/3352063.3352126).</span>

</div>

<div id="ref-DalPozzolo2017Fraud" class="csl-entry">

<span class="csl-left-margin">\[4\] </span><span class="csl-right-inline">A. Dal Pozzolo, G. Boracchi, O. Caelen, C. Alippi, G. Bontempi, Credit Card Fraud Detection: A Realistic Modeling and a Novel Learning Strategy, IEEE Trans. Neural Netw. Learn. Syst. 29 (2018) 3784–3797. https://doi.org/[10.1109/TNNLS.2017.2736643](https://doi.org/10.1109/TNNLS.2017.2736643).</span>

</div>

<div id="ref-Dhama2026Causal" class="csl-entry">

<span class="csl-left-margin">\[5\] </span><span class="csl-right-inline">G. Dhama, Causal Label Recovery in Payment Networks, arXiv preprint 2605.29272v1 (2026). https://doi.org/[10.48550/arXiv.2605.29272](https://doi.org/10.48550/arXiv.2605.29272).</span>

</div>

<div id="ref-Dhama2026Limits" class="csl-entry">

<span class="csl-left-margin">\[6\] </span><span class="csl-right-inline">G. Dhama, The Fundamental Limits of Fraud Detection in Card Payment Networks: An Information-Theoretic Theory of Delayed, Censored, Corrupted, and Counterfactual Feedback, arXiv preprint 2605.27557v2 (2026). https://doi.org/[10.48550/arXiv.2605.27557](https://doi.org/10.48550/arXiv.2605.27557).</span>

</div>

<div id="ref-Ngai2011Fraud" class="csl-entry">

<span class="csl-left-margin">\[7\] </span><span class="csl-right-inline">E.W.T. Ngai, Y. Hu, Y.H. Wong, Y. Chen, X. Sun, The Application of Data Mining Techniques in Financial Fraud Detection: A Classification Framework and an Academic Review of Literature, Decision Support Systems 50 (2011) 559–569. https://doi.org/[10.1016/j.dss.2010.08.006](https://doi.org/10.1016/j.dss.2010.08.006).</span>

</div>

<div id="ref-VanVlasselaer2015APATE" class="csl-entry">

<span class="csl-left-margin">\[8\] </span><span class="csl-right-inline">V. Van Vlasselaer, C. Bravo, O. Caelen, T. Eliassi-Rad, L. Akoglu, M. Snoeck, B. Baesens, APATE: A Novel Approach for Automated Credit Card Transaction Fraud Detection Using Network-Based Extensions, Decision Support Systems 75 (2015) 38–48. https://doi.org/[10.1016/j.dss.2015.04.013](https://doi.org/10.1016/j.dss.2015.04.013).</span>

</div>

<div id="ref-Solozobov2026DecisionTrace" class="csl-entry">

<span class="csl-left-margin">\[9\] </span><span class="csl-right-inline">O. Solozobov, Decision Trace Schema for Governance Evidence in Real-Time Risk Systems, arXiv preprint 2604.09296v1 (2026). https://doi.org/[10.48550/arXiv.2604.09296](https://doi.org/10.48550/arXiv.2604.09296).</span>

</div>

<div id="ref-Wu2026EvidenceCoverage" class="csl-entry">

<span class="csl-left-margin">\[10\] </span><span class="csl-right-inline">M. Wu, L. Wang, Y. Zhang, J. Deng, Evidence Coverage for Intent-Bound Execution: Scope, Obligations, and Cutoff Reasoning, arXiv preprint 2610.01386v1 (2026). https://doi.org/[10.48550/arXiv.2610.01386](https://doi.org/10.48550/arXiv.2610.01386).</span>

</div>

<div id="ref-Snodgrass1986Temporal" class="csl-entry">

<span class="csl-left-margin">\[11\] </span><span class="csl-right-inline">R. Snodgrass, I. Ahn, Temporal Databases, Computer 19 (1986) 35–42. https://doi.org/[10.1109/MC.1986.1663327](https://doi.org/10.1109/MC.1986.1663327).</span>

</div>

<div id="ref-Wang2026TOKI" class="csl-entry">

<span class="csl-left-margin">\[12\] </span><span class="csl-right-inline">Z. Wang, TOKI: A Bitemporal Operator Algebra for Contradiction Resolution in LLM-Agent Persistent Memory, arXiv preprint 2606.06240v1 (2026). https://doi.org/[10.48550/arXiv.2606.06240](https://doi.org/10.48550/arXiv.2606.06240).</span>

</div>

<div id="ref-Dan2026Anamnesis" class="csl-entry">

<span class="csl-left-margin">\[13\] </span><span class="csl-right-inline">A. Dan, Anamnesis: An Authority-Preserving Runtime Contract for Persistent AI Memory, Zenodo preprint (2026). https://doi.org/[10.5281/zenodo.22118090](https://doi.org/10.5281/zenodo.22118090).</span>

</div>

<div id="ref-Razniewski2011Completeness" class="csl-entry">

<span class="csl-left-margin">\[14\] </span><span class="csl-right-inline">S. Razniewski, W. Nutt, Completeness of Queries over Incomplete Databases, Proc. VLDB Endow. 4 (2011) 749–760. https://doi.org/[10.14778/3402707.3402715](https://doi.org/10.14778/3402707.3402715).</span>

</div>

<div id="ref-W3C2013PROVDM" class="csl-entry">

<span class="csl-left-margin">\[15\] </span><span class="csl-right-inline">L. Moreau, P. Missier, eds., PROV-DM: The PROV data model, World Wide Web Consortium, 2013. <https://www.w3.org/TR/2013/REC-prov-dm-20130430/> (accessed October 19, 2026).</span>

</div>

<div id="ref-OASIS2021STIX" class="csl-entry">

<span class="csl-left-margin">\[16\] </span><span class="csl-right-inline">B. Jordan, R. Piazza, T. Darley, eds., STIX Version 2.1, OASIS, 2021. <https://docs.oasis-open.org/cti/stix/v2.1/os/stix-v2.1-os.html> (accessed October 19, 2026).</span>

</div>

<div id="ref-Dai2026Hearsay" class="csl-entry">

<span class="csl-left-margin">\[17\] </span><span class="csl-right-inline">J. Dai, Z. Yang, P. Shao, K. Ng, Z. Liu, C. Ju, Y. He, B. Hu, Hearsay: Can an Auditor Trust the Record a Deployed Agent Harness Writes?, arXiv preprint 2609.32495v1 (2026). https://doi.org/[10.48550/arXiv.2609.32495](https://doi.org/10.48550/arXiv.2609.32495).</span>

</div>

<div id="ref-Doyle1979TMS" class="csl-entry">

<span class="csl-left-margin">\[18\] </span><span class="csl-right-inline">J. Doyle, A Truth Maintenance System, Artif. Intell. 12 (1979) 231–272. https://doi.org/[10.1016/0004-3702(79)90008-0](https://doi.org/10.1016/0004-3702(79)90008-0).</span>

</div>

<div id="ref-Sumers2024CoALA" class="csl-entry">

<span class="csl-left-margin">\[19\] </span><span class="csl-right-inline">T.R. Sumers, S. Yao, K. Narasimhan, T.L. Griffiths, Cognitive Architectures for Language Agents, Trans. Mach. Learn. Res. (2024). <https://arxiv.org/abs/2309.02427v3> (accessed October 21, 2026).</span>

</div>

<div id="ref-Wang2026AgentTraces" class="csl-entry">

<span class="csl-left-margin">\[20\] </span><span class="csl-right-inline">Y. Wang, J. Zhang, Z. Wu, T. Cai, Z. Liu, Z. Sun, M. Zheng, M. Dong, Y.-X. Qiu, X. Yin, Y. Zhu, From Agent Traces to Trust: A Survey of Evidence Tracing and Execution Provenance in LLM Agents, Transactions on Machine Learning Research (2026). <https://openreview.net/forum?id=iwYk6keMAM> (accessed December 8, 2026).</span>

</div>

<div id="ref-Qi2026GovMem" class="csl-entry">

<span class="csl-left-margin">\[21\] </span><span class="csl-right-inline">Y. Qi, X. Xu, Y. Li, When Not to Write Memory: Governing False Promotion from Correlated Agent Traces, in: 2026 6th International Conference on Machine Learning and Intelligent Systems Engineering (MLISE), 2026: pp. 228–234. https://doi.org/[10.1109/MLISE70044.2026.11607557](https://doi.org/10.1109/MLISE70044.2026.11607557).</span>

</div>

<div id="ref-Brown2026Quipu" class="csl-entry">

<span class="csl-left-margin">\[22\] </span><span class="csl-right-inline">S. Brown, Quipu: A Governed Bitemporal Knowledge Graph Store, arXiv preprint 2608.16813v1 (2026). https://doi.org/[10.48550/arXiv.2608.16813](https://doi.org/10.48550/arXiv.2608.16813).</span>

</div>

<div id="ref-Akhtar2026Contestable" class="csl-entry">

<span class="csl-left-margin">\[23\] </span><span class="csl-right-inline">H. Akhtar, B. Freeman, Contestable Agents for Data Governance: Recording Human Stewardship of AI-Generated Metadata Across Structured and Unstructured Systems, arXiv preprint 2610.31553v1 (2026). https://doi.org/[10.48550/arXiv.2610.31553](https://doi.org/10.48550/arXiv.2610.31553).</span>

</div>

<div id="ref-Adyen2026RiskMonitoring" class="csl-entry">

<span class="csl-left-margin">\[24\] </span><span class="csl-right-inline">Adyen, Monitor risk performance, Adyen documentation, 2026. <https://docs.adyen.com/risk-management/dispute-and-fraud-monitoring> (accessed October 26, 2026).</span>

</div>

<div id="ref-Stripe2026DisputeAnalytics" class="csl-entry">

<span class="csl-left-margin">\[25\] </span><span class="csl-right-inline">Stripe, Disputes analytics, Stripe documentation, 2026. <https://docs.stripe.com/payments/analytics/disputes> (accessed October 26, 2026).</span>

</div>

<div id="ref-Stripe2026SigmaRun" class="csl-entry">

<span class="csl-left-margin">\[26\] </span><span class="csl-right-inline">Stripe, The Scheduled Query object, Stripe documentation, 2026. <https://docs.stripe.com/api/sigma/scheduled_queries/object> (accessed October 26, 2026).</span>

</div>

<div id="ref-Solozobov2026Synthesis" class="csl-entry">

<span class="csl-left-margin">\[27\] </span><span class="csl-right-inline">O. Solozobov, Governed Auditable Decisioning Under Uncertainty: Synthesis and Agentic Extension, arXiv preprint 2604.19112v2 (2026). https://doi.org/[10.48550/arXiv.2604.19112](https://doi.org/10.48550/arXiv.2604.19112).</span>

</div>

<div id="ref-Tan2026SRFraud" class="csl-entry">

<span class="csl-left-margin">\[28\] </span><span class="csl-right-inline">X. Tan, Y. Ma, X. Zhang, SR-Fraud: An Outcome-Supervised Reflective LLM Agent Framework for Non-Stationary Payment Fraud Detection, arXiv preprint 2609.27287v1 (2026). https://doi.org/[10.48550/arXiv.2609.27287](https://doi.org/10.48550/arXiv.2609.27287).</span>

</div>

<div id="ref-Sharma2026AuditableFraud" class="csl-entry">

<span class="csl-left-margin">\[29\] </span><span class="csl-right-inline">R. Sharma, Toward Auditable Fraud Detection: Combining Graph Features, Model Explanations, and Agentic Case Investigation, arXiv preprint 2607.19266v1 (2026). https://doi.org/[10.48550/arXiv.2607.19266](https://doi.org/10.48550/arXiv.2607.19266).</span>

</div>

<div id="ref-Hevner2004Design" class="csl-entry">

<span class="csl-left-margin">\[30\] </span><span class="csl-right-inline">A.R. Hevner, S.T. March, J. Park, S. Ram, Design Science in Information Systems Research, MIS Quarterly 28 (2004) 75–105. https://doi.org/[10.2307/25148625](https://doi.org/10.2307/25148625).</span>

</div>

<div id="ref-Peffers2007DSRM" class="csl-entry">

<span class="csl-left-margin">\[31\] </span><span class="csl-right-inline">K. Peffers, T. Tuunanen, M.A. Rothenberger, S. Chatterjee, A Design Science Research Methodology for Information Systems Research, Journal of Management Information Systems 24 (2007) 45–77. https://doi.org/[10.2753/MIS0742-1222240302](https://doi.org/10.2753/MIS0742-1222240302).</span>

</div>

<div id="ref-Venable2016FEDS" class="csl-entry">

<span class="csl-left-margin">\[32\] </span><span class="csl-right-inline">J. Venable, J. Pries-Heje, R. Baskerville, FEDS: A Framework for Evaluation in Design Science Research, European Journal of Information Systems 25 (2016) 77–89. https://doi.org/[10.1057/ejis.2014.36](https://doi.org/10.1057/ejis.2014.36).</span>

</div>

<div id="ref-Bara2026EpistemicSybil" class="csl-entry">

<span class="csl-left-margin">\[33\] </span><span class="csl-right-inline">M. Bara, Epistemic Sybil Resistance: Multiplying AI Agents Without Multiplying Evidence, arXiv preprint 2609.01873v1 (2026). https://doi.org/[10.48550/arXiv.2609.01873](https://doi.org/10.48550/arXiv.2609.01873).</span>

</div>

<div id="ref-ParasuramanManzey2010" class="csl-entry">

<span class="csl-left-margin">\[34\] </span><span class="csl-right-inline">R. Parasuraman, D.H. Manzey, Complacency and Bias in Human Use of Automation: An Attentional Integration, Hum. Factors 52 (2010) 381–410. https://doi.org/[10.1177/0018720810376055](https://doi.org/10.1177/0018720810376055).</span>

</div>

<div id="ref-Wolfe2005Rare" class="csl-entry">

<span class="csl-left-margin">\[35\] </span><span class="csl-right-inline">J.M. Wolfe, T.S. Horowitz, N.M. Kenner, Rare Items Often Missed in Visual Searches, Nature 435 (2005) 439–440. https://doi.org/[10.1038/435439a](https://doi.org/10.1038/435439a).</span>

</div>

<div id="ref-Greshake2023" class="csl-entry">

<span class="csl-left-margin">\[36\] </span><span class="csl-right-inline">K. Greshake, S. Abdelnabi, S. Mishra, C. Endres, T. Holz, M. Fritz, Not What You’ve Signed Up For: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection, in: Proceedings of the 16th ACM Workshop on Artificial Intelligence and Security, 2023: pp. 79–90. https://doi.org/[10.1145/3605764.3623985](https://doi.org/10.1145/3605764.3623985).</span>

</div>

<div id="ref-Chapelle2014Delayed" class="csl-entry">

<span class="csl-left-margin">\[37\] </span><span class="csl-right-inline">O. Chapelle, Modeling Delayed Feedback in Display Advertising, in: Proceedings of the 20th ACM SIGKDD International Conference on Knowledge Discovery and Data Mining, 2014: pp. 1097–1105. https://doi.org/[10.1145/2623330.2623634](https://doi.org/10.1145/2623330.2623634).</span>

</div>

<div id="ref-Drapeau2026ScalingRadar" class="csl-entry">

<span class="csl-left-margin">\[38\] </span><span class="csl-right-inline">R. Drapeau, S. Samant, Scaling Radar: Fighting fraud with agent-assisted machine learning, Stripe developer blog, 2026. <https://stripe.dev/blog/scaling-radar-fighting-fraud-with-agent-assisted-machine-learning> (accessed October 26, 2026).</span>

</div>

<div id="ref-Stripe2026SEPADebit" class="csl-entry">

<span class="csl-left-margin">\[39\] </span><span class="csl-right-inline">Stripe, SEPA Direct Debit payments, Stripe documentation, 2026. <https://docs.stripe.com/payments/sepa-debit> (accessed October 25, 2026).</span>

</div>

<div id="ref-Stripe2026ACHTerms" class="csl-entry">

<span class="csl-left-margin">\[40\] </span><span class="csl-right-inline">Stripe, ACH Payment Terms, Stripe Legal, 2026. <https://stripe.com/legal/ACH> (accessed October 25, 2026).</span>

</div>

<div id="ref-Zhang2026Refund" class="csl-entry">

<span class="csl-left-margin">\[41\] </span><span class="csl-right-inline">S. Zhang, E. He, X. Zhan, S. He, R. Xiao, X. Yi, H. Li, Generative AI-Enabled Refund Fraud in Chinese E-Commerce: Investigation on Merchants and Platform Workers, arXiv preprint 2606.03215v1 (2026). https://doi.org/[10.48550/arXiv.2606.03215](https://doi.org/10.48550/arXiv.2606.03215).</span>

</div>

<div id="ref-HernanRobins2020" class="csl-entry">

<span class="csl-left-margin">\[42\] </span><span class="csl-right-inline">M.A. Hernán, J.M. Robins, Causal Inference: What If, Chapman & Hall/CRC, Boca Raton, 2020. <https://miguelhernan.org/whatifbook> (accessed October 22, 2026).</span>

</div>

<div id="ref-FTC2020FirstData" class="csl-entry">

<span class="csl-left-margin">\[43\] </span><span class="csl-right-inline">Federal Trade Commission, FTC v. First Data Merchant Services LLC, No. 1:20-cv-03867 (S.D.N.Y.), Complaint, ECF 1, US District Court, Southern District of New York, 2020. <https://www.ftc.gov/system/files/documents/cases/first_data_filed_complaint.pdf> (accessed October 22, 2026).</span>

</div>

<div id="ref-FTC2019Allied" class="csl-entry">

<span class="csl-left-margin">\[44\] </span><span class="csl-right-inline">Federal Trade Commission, FTC v. AlliedWallet, Inc., No. 2:19-cv-04355 (C.D. Cal.), Complaint, ECF 24, US District Court, Central District of California, 2019. <https://www.ftc.gov/system/files/documents/cases/alliedwallet_complaint_7-3-19.pdf> (accessed October 21, 2026).</span>

</div>

<div id="ref-FTC2025Paddle" class="csl-entry">

<span class="csl-left-margin">\[45\] </span><span class="csl-right-inline">Federal Trade Commission, FTC v. Paddle.com Market Limited, No. 1:25-cv-01886 (D.D.C.), Complaint, ECF 1, US District Court, District of Columbia, 2025. <https://www.ftc.gov/system/files/ftc_gov/pdf/PaddleComplaintForPermanentInjunction,MonetaryJudgment,andOtherRelief.pdf> (accessed October 21, 2026).</span>

</div>

<div id="ref-Meltzer2025" class="csl-entry">

<span class="csl-left-margin">\[46\] </span><span class="csl-right-inline">J. Meltzer, V. Chadalapaka, How Stripe Radar responded to a new wave of card testing, Stripe blog, 2025. <https://stripe.com/blog/how-stripe-radar-responded-to-a-new-wave-of-card-testing> (accessed October 21, 2026).</span>

</div>

<div id="ref-Dash2026" class="csl-entry">

<span class="csl-left-margin">\[47\] </span><span class="csl-right-inline">P. Dash, T. Ge, A. Jain, T. Shah, Z. Shang, From Untrusted Input to Trusted Memory: A Systematic Study of Memory Poisoning Attacks in LLM Agents, arXiv preprint 2606.04329v2 (2026). https://doi.org/[10.48550/arXiv.2606.04329](https://doi.org/10.48550/arXiv.2606.04329).</span>

</div>

<div id="ref-Xiong2026MemoryManagement" class="csl-entry">

<span class="csl-left-margin">\[48\] </span><span class="csl-right-inline">Z. Xiong, Y. Lin, W. Xie, P. He, Z. Liu, J. Tang, H. Lakkaraju, Z. Xiang, How Memory Management Impacts LLM Agents: An Empirical Study of Experience-Following Behavior, in: Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), Association for Computational Linguistics, 2026: pp. 623–645. https://doi.org/[10.18653/v1/2026.acl-long.27](https://doi.org/10.18653/v1/2026.acl-long.27).</span>

</div>

<div id="ref-EleventhCir2017Universal" class="csl-entry">

<span class="csl-left-margin">\[49\] </span><span class="csl-right-inline">US Court of Appeals for the Eleventh Circuit, FTC v. WV Universal Management, LLC, No. 16-17727, 877 F.3d 1234 (11th Cir.), 2017. <https://www.courtlistener.com/opinion/4450999/federal-trade-commissioner-v-universal-processing-services-of-wisconsin/> (accessed November 22, 2026).</span>

</div>

<div id="ref-ApexReceiver2018Report" class="csl-entry">

<span class="csl-left-margin">\[50\] </span><span class="csl-right-inline">Temporary Receiver for Apex Capital Group, LLC, Preliminary report of temporary receiver. ECF 31, FTC v. Apex Capital Group, LLC, No. 2:18-cv-09573 (C.D. Cal.), US District Court, Central District of California, 2018. <https://www.courtlistener.com/docket/8438203/31/federal-trade-commission-v-apex-capital-group-llc/> (accessed November 22, 2026).</span>

</div>

<div id="ref-MaderaReceiver2020Report" class="csl-entry">

<span class="csl-left-margin">\[51\] </span><span class="csl-right-inline">Temporary Receiver for Madera Merchant Services, LLC and B & P Enterprises, LLC, Receiver’s interim report. ECF 34, FTC and State of Ohio v. Madera Merchant Services, LLC, No. 3:19-cv-00195 (W.D. Tex.), US District Court, Western District of Texas, 2020. <https://www.courtlistener.com/docket/15975614/federal-trade-commission-v-madera-merchant-services-llc/> (accessed November 22, 2026).</span>

</div>

<div id="ref-MITRE2026F3" class="csl-entry">

<span class="csl-left-margin">\[52\] </span><span class="csl-right-inline">MITRE Center for Threat-Informed Defense, Fight Fraud Framework (F3), version 1.3, GitHub, 2026. <https://github.com/center-for-threat-informed-defense/fight-fraud-framework/tree/d264474> (accessed November 20, 2026).</span>

</div>

</div>
