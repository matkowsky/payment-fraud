# Supplement: signals, interfaces and worked-example data

Jonathan Matkowsky

31 December 2026 · Accepted working draft for version 1.1 · Not published · Not peer reviewed

This supplement accompanies the [manuscript](MANUSCRIPT.md). S1 and S2 explain the sources and selection. S3 to S5 specify the signals, records and interfaces. S6 supplies the hypothetical investigations and their arithmetic; S7 gives the proposed evaluations. S8 tests eight AI models on written versions of the two investigations. S9 extends the comparison with prior work. S10 replays two FTC complaints on synthetic records and counts the tactics alleged in 14. S11 gives specification detail that the manuscript summarizes. The 19 CSV files use UTF-8 encoding and stable mechanism, source and signal identifiers. Citation labels match the package’s [BibLaTeX references](REFERENCES.bib).

## S1. Sources and comparisons

[Source notes](SUPPLEMENT/S1_CITED_SOURCE_NOTES.csv) identify the version, supporting passages, publication status and supported claim for each of the 151 cited works. The [requirements matrix](SUPPLEMENT/S1_REQUIREMENTS_MATRIX.csv) compares 50 sources against C1 to C3. It codes two parts of C1 and C2 and three of C3: an outcome linked to its decision, and late, unobservable and false reports kept apart (C1); query coverage and learned time (C2); typed separation of observations, inferences and memory, a human principal before reuse, and links from records an agent output informed back to that output (C3). E means explicit support, P partial or adjacent support, and a dot means the cited material does not establish the requirement. The `payment_setting` column records yes for a payment or payment-fraud setting, P for a setting partly in payments or adjacent to payment fraud, and no otherwise. It marks two cyber threat intelligence sources, STIX 2.1 and Hettema’s belief-revision paper, as cyber; other security and threat-intelligence sources are coded no. The source notes link to the matrix by citation key, and their inspection dates are in UTC.

[Stage coverage](SUPPLEMENT/S1_STAGE_COVERAGE.csv) supplies the source-level codes behind Table S1.1. Source notes record bibliographic and access issues separately from claims about a method.

**Table S1.1. Stages described in the cited research.** E means explicitly described; P means partial coverage or a different scope; a dot means not established by the cited material. Each family receives the strongest source-level code in S1, so one row may combine several systems. L1: signal sources; L2: ingestion and stores; L3: entities, correlation and knowledge; L4: investigation; L5: outputs; L6: feedback; L7: governance; L8: learning and correction.

| Research family and inspected examples                                                                                   | L1  | L2  | L3  | L4  | L5  | L6  | L7  | L8  | Payment domain |
|--------------------------------------------------------------------------------------------------------------------------|-----|-----|-----|-----|-----|-----|-----|-----|----------------|
| Industrial payment and risk systems: TitAnt, GEM                                                                         | P   | E   | P   | .   | P   | P   | .   | P   | yes            |
| Stripe’s engineering publications, 2019 to 2025                                                                          | P   | E   | P   | P   | P   | E   | .   | P   | yes            |
| Threat-intelligence and security-operations architectures: reference models, intelligence lifecycle and agent benchmarks | P   | P   | E   | E   | E   | P   | E   | E   | no             |
| Preprints on agents making fraud decisions: SR-Fraud and Sharma’s auditable agent                                        | P   | P   | P   | E   | P   | E   | P   | E   | yes            |

Study populations and denominators constrain the comparisons. Sharma’s balanced synthetic sample contains 60 cases drawn from transactions its classifier scored between 0.2 and 0.8: thresholding the classifier at 0.5 decides 43 correctly and the agent 39. Six of the agent’s eight overrides replace a correct decision with an error. Fatima’s verification rates concern genuine participants under the study’s completion and exclusion rules; they do not measure fraud detection. Doerfler’s 47.8 percent same-session success rate concerns challenged sign-ins. Its 97.3 percent rate of access within one week counts users, not sign-ins. Doerfler’s Section 5.3 and Table 7 caption take users who failed a challenge as the denominator; its introduction takes users who saw a challenge. Its abstract treats the complement of the first rate as legitimate users failing to sign in, but its results note that hijacking activity depresses per-session success. Subtracting the first rate from 100 percent therefore does not give a clean legitimate-user failure rate. Neither Fatima’s nor Doerfler’s aggregate rate establishes whether an individual event was decided correctly.

FTC complaints describe allegations, and the stipulated orders do not establish them on their merits. Vendor publications support attributed descriptions of interfaces or observations, not independent evidence of industry-wide effectiveness.

## S2. Product scope and mechanism selection

[Product scope](SUPPLEMENT/S2_SURFACE_BASELINE.csv) contains 88 public product and feature entries, read on 27 September 2026: 53 catalog items, twenty items from the Q3 2026 public roadmap (seventeen appear in a cached copy of that roadmap; the other three are confirmed as shipped in Stripe’s changelog), ten separately documented capabilities and five careers-page footer items. These entries define the scope for candidate selection, not a complete or current product catalog. Each row lists candidate mechanism IDs, not validated coverage or retained signal mappings; a dot means none is listed. The entries list 85 of the 99 candidates; the other 14 appear only in the allocation table. Six retained mechanisms are not listed against any product entry: ID-14 (account farming and aged-account preparation for later abuse), PAY-04 (card testing through attacker-controlled merchant or connected accounts), MP-02 (payment-method cashing through a self-controlled merchant or connected account), MP-04 (merchant misrepresentation and transaction laundering behind a front), MP-07 (merchant-side dispute evasion) and BOT-04 (CAPTCHA and challenge defeat). S5 identifies the exact API schemas used for interface comparisons.

**Products and business-reported records (manuscript Section 4.1).** The platform’s products may span onboarding, identity verification, payments, subscriptions, payouts, treasury and risk controls. Businesses may also report their customers’ registrations, logins and payments. The specification identifies what investigators need from these records without assuming a provider already collects or links them.

A retained mechanism targets a documented capability, serves a plausible adversary goal and has supporting public evidence. Sources include research, incident reports, government and intergovernmental guidance, and platform documentation. Four public job postings for abuse, risk and machine-learning roles helped prioritize topics but do not establish incidents; two are cited here \[[1](#ref-Stripe2026),[2](#ref-StripeARE2026)\], and the allocation keys record the other two. The stated priority basis names a posting topic for 24 candidates. Twenty-three of them are among the 26 candidates allocated Tier 1; all 23 are mapped and carry 65 of the 163 links. The 24th, EC-06, is unmapped. Every mapped mechanism has support beyond postings in the mechanism-to-source links.

[Mechanism allocation](SUPPLEMENT/S2_MECHANISM_ALLOCATION.csv) records all 99 candidates and their final dispositions. The signal map retains 61 mechanisms: 52 of the 53 dedicated candidates, all eight targeted candidates and the one adjacent-logged candidate, ID-18, insider access abuse by platform or partner staff. Of the other 38, nine are covered, four are record gaps, four are screened gaps and twenty are unreviewed, as the table below defines, and one reviewed candidate, PAY-12, has no signal mapping. PAY-12 concerns triangulation fraud: filling real customers’ orders through another seller using stolen payment credentials. Its review record notes framework evidence only. The four record gaps are fake reviews (MP-08), e-skimming on merchant checkout pages (API-09), supply-chain compromise of commerce plugins and packages (API-10) and business stablecoin issuance abuse (MP-11). A second rater named a record each would need, and the inventory holds no such record (S3). [Allocation keys](SUPPLEMENT/S2_ALLOCATION_KEYS.csv) decode the source abbreviations. The `Class` code, also the prefix before each key’s colon, gives the source type: a for law-enforcement announcements and vendor or incident reports, including EchoLeak (a:ECHO), which is cited by its arXiv identifier; b for research papers; b\* for other arXiv preprints; c for government and intergovernmental publications and the MITRE fraud framework; d for Stripe’s documentation, roadmap, blog and public repositories; and e for Stripe’s job postings. All four b keys name a peer-reviewed venue. In the `Verification` column, V marks a key recorded as verified, and S marks a key that rests on a summarizing retrieval whose exact passage was not retained, as the `d:S` row states. The allocation file repeats S as a suffix on its evidence keys, as in `a:SSN (S)`. Priority labels explain selection emphasis; they do not measure evidence quality.

#### Reading the selection records

The allocation file’s `disposition` field states the final selection decision. Signal coverage is recorded separately in S3; a reviewed candidate need not have a signal mapping.

| Disposition     | Meaning                                                                                                 |
|-----------------|---------------------------------------------------------------------------------------------------------|
| dedicated       | Reviewed as a distinct mechanism                                                                        |
| targeted        | Received a focused review of its implications for the design                                            |
| covered         | Judged covered by existing records, not retained as a separate mapped mechanism                         |
| record gap      | Reviewed and first judged covered; a second-rater check found that no record in the inventory covers it |
| screened gap    | Screened without identified supporting evidence and logged as a low-priority gap                        |
| unreviewed      | Not reviewed; all twenty such candidates have low priority                                              |
| adjacent logged | Recorded as adjacent to the core mechanisms; the one such candidate is retained in the signal map       |

`Priority (basis)` and `Impact (basis)` retain the selection judgments and their stated reasons. In a priority basis, `r:` introduces a topic named in a job posting, with the posting’s key in parentheses where given, and `p:` introduces platform-documentation keys. A posting key such as `(EM)` is the allocation key `e:EM` without its class prefix; platform-documentation keys keep their `d:` prefix. Impact bases use no prefixes. `Scope` distinguishes core and adjacent mechanisms. `Parent` records a stated relationship to another mechanism; a dot means none is listed. `Evidence keys` are identifiers, not evidence grades. `Maturity` is the estimate, before review, of how developed the published research was; `after_review_maturity` pairs it with the later classification where both were supplied. `Evidence` is the confidence label used to allocate effort (verified, provisional or unresolved), not a certification of each source’s claims. `Depth` is the initial allocation: Tier 1 for the deeper review, Tier 2 otherwise, or a logged gap when evidence was unresolved. `recorded_status` states each review’s outcome.

Searches covered nine abuse paths, coded U1 to U9: API-key takeover (U1), identity provenance at onboarding (U2), document integrity, including identity and business documents (U3), account compromise (U4), payout redirection (U5), card testing (U6), abusive merchants (U7), mule and pass-through funds (U8), and attacks on agents or operator assistants (U9). Only the entity-relationship notes cite these codes. Searches followed relevant publications, public guidance and references. This focused selection does not establish exhaustive coverage of abuse or related systems.

### S2.1 Claim types

Research can propose an untested design, while documentation can directly establish an interface. Neither publication status nor the number of sources validates the integrated specification. No claim in either document rests on author experience.

**Table S2.1. How to read the manuscript’s claims.** Claim type describes what a statement establishes. Source type and publication status describe where its support comes from.

| Claim type                   | What it means                                                                                                                                                      |
|------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Fact                         | A description supported by evidence, including a public specification or an artifact this study produced; source and version are given where they matter           |
| Peer-reviewed prior research | A finding reported in a peer-reviewed publication whose publication status was confirmed, applicable only to the setting and conditions it studied                 |
| Inference                    | A conclusion motivated by stated premises; the sources do not establish the conclusion directly                                                                    |
| Design requirement           | A property chosen for the proposed platform on the stated evidence and reasoning; it is not claimed as necessary for every platform or as observed in a deployment |
| Hypothesis                   | A proposition to test for the proposed platform, including every detection candidate in the manuscript                                                             |
| Proposed implementation      | One possible way to satisfy a requirement                                                                                                                          |
| Empirically validated result | A measurement, valid for the proposition and setting actually tested; results for individual components do not validate this integrated design                     |

### S2.2 External coverage check

An external check compares the candidates with MITRE’s Fight Fraud Framework (F3), version 1.3 \[[3](#ref-MITRE2026F3)\]. Its technique list does not come from Stripe’s materials; the scope judgments still follow the product scope. Mechanism selection used version 1.1 (allocation key c:F3), which lacked 38 of version 1.3’s techniques. The [F3 crosswalk](SUPPLEMENT/S2_F3_CROSSWALK.csv) maps each of its 153 techniques and sub-techniques to the candidate mechanisms that cover it, with a reason for each scope decision. Of the 110 within the product scope, a retained mechanism covers 34 fully and 55 in part. Of the other 21, fourteen are covered only by candidates outside the signal map. Two of the fourteen rest only on candidates judged covered by existing records, among them device fingerprint spoofing. Three rest only on candidates recorded as record gaps: the adversary-in-the-browser technique and two of its sub-techniques, which the candidates describe but no record in the inventory covers. Six rest only on unreviewed candidates, among them 3-D Secure bypass, and three rest on covered and unreviewed candidates together. None rests on a screened gap. Seven are covered by no candidate: DLL injection in the browser, compromise of point-of-sale systems, coercion, keylogging, abuse of accessibility features, theft from password managers and SEO poisoning. Scope and coverage are one reviewer’s judgments, recorded for each row.

## S3. Signals, mappings and lineage

The [signal inventory](SUPPLEMENT/S3_SIGNALS.csv) defines all 71 signals, with their families, classes, feature inputs, mechanism and source IDs, public counterparts, entities, uses and limits. Its `internal_representation_status` value, DR for every signal, marks a design requirement, not observed platform instrumentation. [Mechanism-to-signal mappings](SUPPLEMENT/S3_MECHANISM_SIGNAL_PAIRS.csv) contain 163 links: 154 design mappings motivated by evidence and nine marked as inferential. These links explain why a record is proposed; they do not establish a detector’s effectiveness or make its fields uniquely necessary.

The outcome-channel requirements use SIG-70 and SIG-71 to record each payment-level or account-level control decision’s effect on each outcome channel, SIG-27 to separate authentication results from reported liability status, and SIG-58 for dispute reasons and payout returns. SIG-70 also keeps manual-review dispositions. Each record retains its source, version and uncertainty.

The inventory contains 26 source observations (SO), two normalized observations (NO), 24 derived features (DF), two model or risk outputs (MO) and ten control outcomes (CO). Seven signals provide external knowledge (XK). The inventory therefore covers five of the seven record classes in manuscript Section 5.1, plus external knowledge. Analytical inferences and finished intelligence are later outputs, not input signals.

**Figure S3.1. What each record class can establish.** Counts refer to the 71 signals; the two output classes hold none.

![Figure S3.1: Record classes and their evidentiary limits](FIGURES/FIG_S3_1_SIGNAL_CLASSES.svg)

**Table S3.1. The 71 signals by family.** SO: source observation; NO: normalized observation; DF: derived feature; MO: model or risk output; CO: control outcome; XK: external knowledge. The final column counts partial public counterparts, cases where that comparison does not apply, and signals with no counterpart identified in the pinned schemas (manuscript Section 3). Token allowances permit another party to spend from a crypto wallet.

| Family                                               | Signals | Classes          | Partial / n/a / none identified |
|------------------------------------------------------|---------|------------------|---------------------------------|
| Identity and onboarding                              | 8       | SO 3, DF 4, CO 1 | 3 / 4 / 1                       |
| Authentication, session and operator administration  | 10      | SO 5, DF 4, CO 1 | 6 / 4 / 0                       |
| Credentials, API keys and request context            | 5       | SO 3, DF 1, XK 1 | 2 / 2 / 1                       |
| Funds movement and payout destinations               | 11      | SO 4, DF 5, CO 2 | 6 / 5 / 0                       |
| Payment attempts, authorization and payment controls | 7       | SO 2, DF 4, CO 1 | 3 / 4 / 0                       |
| End-customer lifecycle and entitlement               | 7       | SO 2, DF 4, CO 1 | 3 / 4 / 0                       |
| Merchant storefront and business claims              | 2       | DF 1, XK 1       | 0 / 2 / 0                       |
| Platform outputs and labels                          | 4       | SO 1, MO 2, CO 1 | 4 / 0 / 0                       |
| Agents, tools and approvals                          | 8       | SO 5, CO 3       | 4 / 0 / 4                       |
| Wallet signing and token allowances                  | 2       | SO 1, DF 1       | 0 / 1 / 1                       |
| External threat knowledge                            | 5       | XK 5             | 0 / 5 / 0                       |
| Provenance classes                                   | 2       | NO 2             | 1 / 1 / 0                       |

SIG-44, SIG-45 and SIG-46 apply across mechanisms. They record technique-catalog mappings, minimum observation provenance and the provenance of test records, respectively. The other 68 signals map to specific mechanisms. All 61 mapped mechanisms have at least one mapping motivated by evidence; S2 explains PAY-12’s exclusion.

**Second-rater check of the links (10 November 2026).** The links were made without a written linking rule. For this check a rule was written afterward ([packet](tools/second_coder/PACKET.md)): link a mechanism to a signal when an investigator of that mechanism would need the record, and a listed source describes behaviour the record would capture. A rater that took no part in the mapping, OpenAI’s GPT-6 Astra Pro in a session without memory, project files or web access, applied the rule to a seeded random sample of 20 of the 61 mapped mechanisms and 5 of the 13 then judged covered. It saw the 68 mechanism-specific signals and the recorded scope of each mechanism’s sources, not the sources and not the links. Claude models had proposed the links; ChatGPT models assisted with other parts of the paper. Over the 1,360 mechanism-signal pairs for the 20 mapped mechanisms, the rater made 49 of the paper’s 52 links and 70 that the paper lacks (Cohen’s kappa 0.55); two mechanisms matched exactly. Of the three links it did not make, the paper marks two as inference. Thirty-two of the 70 added links attach six general-purpose signals, such as request context and funds movement, to further mechanisms. The links are therefore a sourced subset: each gives a reason for a record, and other mechanisms may need the same record. Counts of links describe this subset, not a complete map. For four of the five covered mechanisms the rater named no missing record; for fake reviews (MP-08) it named review content, reviewer identities and posting histories. A second packet on 11 November gave the same rater the other eight covered mechanisms; it named no missing record for five and a missing record for three (API-09, API-10 and MP-11). The inventory was searched for each named record and none was found, so these four are now recorded as record gaps (S2) and the other nine remain covered. The check tests whether the rule reproduces the links from recorded source scopes. It is not a human coder and does not test the sources. The [run record](tools/second_coder/real_run/RUN_RECORD.md), answers and score are in the package.

Each input ID for the 24 derived features names another signal in the inventory. No feature depends, directly or indirectly, on itself. For example, SIG-24 uses SIG-27 to enumerate its eligible transaction cohort, including completed payments with no report. The separate chargeback-or-alert-resolution measure also uses SIG-25. Keeping these inputs explicit makes the denominator and the distinction between measures inspectable.

The [source directory](SUPPLEMENT/S3_SOURCE_DIRECTORY.csv) identifies 61 design sources. Of these, 27 are not among the 151 cited works and have no S1 source note. Each source was read in full in October 2026. Later reads are dated in the row. For one, a vendor blog post (L112), the cited passages were read verbatim and the other paragraphs only as a close paraphrase. One FTC complaint (L127) was first read in part on 21 October; a complete copy was read on 29 October. The directory records each source’s type, the depth of the read, with qualifiers such as the version read or pages not read, the access date and the scope. Where only a preprint or an author copy was read, the row says so. [Mechanism/source joins](SUPPLEMENT/S3_MAPPING_SOURCE_JOINS.csv) supply 126 links, each with its source identifier, recorded depth and scope limit. These records preserve the premises behind the mappings, including limits on transferring evidence from another setting.

The public-counterpart classification asks whether a pinned schema contains an object, field or event that supplies part of the required observation. Of the 71 signals, 32 have partial counterparts. The question does not apply to 32: 24 derived features, seven external-knowledge signals and one provenance signal. A keyword search of the three files identified no counterpart for seven, including request context, identity-capture session context and several agent observations. That absence is bounded by the terms searched. S5 gives the exact locators and explains the limits of partial counterparts; the inventory records each signal’s classification.

Identifier links establish limited relationships. A storefront-to-merchant identifier link does not show that a payment through the merchant account settled. A verified identifier from the same namespace and relevant interval can support a stronger, or *hard*, link. A descriptor or shared IP address may support only a weaker, or *soft*, link. Neither alone establishes common control or malicious intent.

The inventory preserves the manuscript’s interpretation rules: onboarding-link histories are a design analogy (S3.1), and error estimates retain their cohorts and denominators (Section 7.2). Each outcome channel retains its decision context (Section 7.1), and each broader outcome measure requires its own evaluation (Sections 8.2 and 9.1).

### S3.1 How abuse mechanisms motivate the records

Manuscript Section 5.2 keeps the outcome-label records. The evidence for the other records follows.

#### Exposure and misuse require different evidence

Measurements of exposed secrets establish exposure or validity at a particular time, not unauthorized use. Meli and colleagues found a median of about 1,800 unique candidate secrets daily. Of the monitored secrets, 81 percent remained sixteen days after discovery. They did not test credentials against the services \[[4](#ref-Meli2019)\]. Demir and colleagues confirmed 1,748 active credentials for 14 services, with payment services among the largest groups. Traced through nine archived crawl snapshots, the verified credentials had been publicly exposed for 12 months on average \[[5](#ref-Demir2026)\]. That duration does not show continuous credential validity.

The specification therefore records exposure location and time as external knowledge, then compares credential use before and after exposure. Public visibility, validity, attacker possession and misuse remain separate propositions.

Timing can matter at minute scale. In a deliberate cloud-key exposure experiment, an actor used the key within minutes while an automatic quarantine limited its actions. Researchers later removed that restriction to observe further operations \[[6](#ref-Gamazo2023)\]. Microsoft reported attackers launching follow-on payment fraud attempts as little as five minutes after stealing credentials and session cookies through phishing that relayed the victim’s login \[[7](#ref-Microsoft2022AiTM)\]. These observations motivate precise timestamps without establishing typical attack speed.

#### Access needs a history

A login challenge is an extra verification step at sign-in. Research examines challenges triggered by unfamiliar devices and networks \[[8](#ref-Doerfler2019)\]. The design records authentication context, session issuance and later use. Applying the same lifecycle to onboarding links, which let businesses complete account setup, is a design analogy.

Changes after access can identify what an intruder attempted. In reported OAuth-application abuse, intruders used compromised accounts to create applications, grant them permissions, add credentials to new and existing applications and create inbox rules that hid messages from the user \[[9](#ref-Microsoft2023OAuth)\]. The design records these changes, with links to source observations. Recording changes to authentication factors and event destinations extends the same approach.

A device or browser fingerprint can help connect activity but cannot alone establish common control. One impersonation market sells stolen user profiles with browser fingerprint data and a browser extension meant to reproduce them. The study did not buy profiles to test that software \[[10](#ref-Campobasso2020)\]. The records retain that uncertainty.

#### Funds movements need destination histories

The FBI’s payroll-diversion advisory describes attackers changing where funds are sent \[[11](#ref-FBI2018)\]. Payout destinations therefore have their own identities and histories: creation, changes, first observation, validation and reuse across accounts. Trace A applies this analogy to a hypothetical key permitted to change a payout destination.

Regulatory guidance motivates measures of time between receipt and onward transfer, and concentration at receiving entities \[[12](#ref-FinCEN2014)\]. It does not validate a per-account detector.

#### Business descriptions need corroboration

Storefronts, merchant accounts and statement descriptors, the merchant names cardholders see, need not map one-to-one. ScamMagnifier linked fraudulent storefronts through merchant identifiers, with a provider corroborating some links. Its checkouts stopped before purchase and did not observe settlement \[[13](#ref-Bitaab2025)\].

Studies of abusive merchants describe misdeclared business categories and movement between banks \[[14](#ref-McCoy2012),[15](#ref-Tian2018)\]. FTC complaints allege pooling or spreading transactions across accounts to evade monitoring, and misleading representations \[[16](#ref-FTC2020FirstData)–[18](#ref-FTC2019Allied)\]. The design consequently links storefronts, descriptors, account histories and verified ownership records. It retains declared business details with their source and time for comparison with activity. These allegations and links motivate investigation; they do not establish intent or ownership in a new case.

#### End customers are not platform accounts

A legitimate business may have abusive customers. Stripe’s public documentation describes multi-accounting, account sharing, free trial abuse, account farming and deliberate non-payment for accrued usage \[[19](#ref-Stripe2026CAE)–[22](#ref-Stripe2026Farming)\]. The customer-evaluations page describes its reuse reasons as reuse within one business over the past seven days; the account-farming page does not specify whether its links span businesses.

The specification records end-customer registration and billing histories, reused identifiers, simultaneous use and unpaid usage within a business. Linking an end customer’s identity across businesses requires separate authorization, a permitted purpose, privacy oversight and supporting evidence. This restriction does not prohibit authorized fraud-prevention aggregation on instruments, devices or credentials under a stated and logged scope.

## S4. Responsibilities, entities and interfaces

The 71 signals identify candidate records, the 24 responsibilities assign investigation and review functions, and the interfaces preserve the meaning of what passes between them. The [functional responsibilities](SUPPLEMENT/S4_FUNCTIONS.csv) file defines them without requiring separate processes or databases. Seventeen were derived with payment-specific mechanisms or sources in view. One (23) adapts agent-security research, and six (2, 3, 4, 13, 21 and 22) come from cyber threat intelligence work. These origins describe how the responsibilities were derived, not uniqueness to payments. The file’s `class` column marks these three groups DI, AGV and INH.

Responsibilities 16 and 17 cover engineering validation and adaptive testing of detections, controls and models. Responsibility 21 independently reviews all agent outputs, including intelligence drafts, hunting and detection candidates, and recommendations; responsibility 22 provides human release. Permission to investigate grants no authority over accounts, payments or controls. An authorized human may decide urgent containment before quality review (manuscript Section 6.4), without releasing the draft into organizational memory.

Responsibilities 1 to 10 scope and conduct an investigation. They include human tasking, governed tools, the evidence store, hypothesis testing and entity relationships. Responsibilities 11 to 20 represent threat knowledge and turn findings into usable outputs: actor, technique and vulnerability knowledge, the structured threat-knowledge store, hunting for undetected abuse, detection development, threat-model integration, recommendations, finished-intelligence synthesis and evidence lineage. Responsibilities 21 to 24 govern use and reuse: independent quality review, human release, controlled learning and security of the investigation system.

The [entity inventory](SUPPLEMENT/S4_ENTITIES.csv) and [entity relationships](SUPPLEMENT/S4_ENTITY_RELATIONS.csv) define the entities and the kinds of links between them. Each link records its source, identifier namespaces and the basis for associating each identifier with its entity. It retains its effective interval, learned time, version, confidence, confounders (other explanations for the link), and permitted purpose and scope. A shared attribute alone does not establish that one person controls both entities. When a decision makes an outcome unobservable, the record describes the channel’s status; it does not invent an outcome report. [S4.1](#s41-complete-storage-requirements) gives the complete storage requirements, and [S4.2](#s42-field-level-schemas-for-outcome-records) gives field-level schemas for the outcome records.

**Figure S4.1. Investigation as a sequence of tests.** Each query tests competing explanations within authorized scope. A gateway outside the agent attaches the query’s coverage, which determines which interpretations remain supported. Draft outputs follow review and release under manuscript Section 6.4.

![Figure S4.1: Hypotheses, governed queries, interpretation and draft outputs](FIGURES/FIG_S4_1_INVESTIGATION.svg)

The query interface must show what each query actually covered and what its result means:

| Part of the interface | Information or behavior required                                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|-----------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Request               | Task and question; authorized requester; tenant, purpose and data scope; entity namespaces; event interval and as-of cutoff (only data the system had learned by then); schema and query versions; row, time and cost limits; expected observation and required coverage                                                                                                                                                                                                                               |
| Response              | Query/run ID; scope actually evaluated; source and schema versions; event and ingestion watermarks (how far event time and data loading had progressed); known gaps and retention horizon for each source; sampling and access filtering; whether the result is complete, partial, truncated, denied or unavailable, and any scope-limited flag; meaning of any count; returned rows or approved aggregate, with the identifiers of the returned records kept for the run; lineage and coverage limits |
| Interpretation        | A positive observation does not establish how many cases exist in the population. An empty result counts against a hypothesis only when the abuse should have produced the queried observation and the records cover where it would appear. A denied or unavailable result does not establish adversary behavior.                                                                                                                                                                                      |
| Failure               | Enforce limits outside the agent’s language model. Stop or narrow the query after it exceeds a row, time or cost limit, or after an authorization error. Record incomplete tests and any abstention (a decision not to conclude). Do not treat missing or not-assessed data as low risk.                                                                                                                                                                                                               |

Some permitted operations also need approval bound to the exact request payload, target, task, tenant, tool and tool-manifest version. The manifest is the declared list of the agent’s tools. Each approval has an expiry and a rule governing reuse. At execution, the enforcement gateway (manuscript Section 6.5) checks that the operation matches the approval and remains permitted. The restricted agent-and-approval ledger records both approval and execution.

Control and outcome records distinguish the decision, its inputs and version, what happened next, the observable channels, actual reports and any review of correctness. Population error estimates retain their own cohort, denominator, outcome window, uncertainty and scope; they do not establish correctness for individual events. Late reports, unobservable outcomes and false reports have separate fields because they can coexist.

A hypothetical timeline illustrates the as-of cutoff. Freeze a prediction on day 0 using only information then known. A day-30 report may evaluate it within a stated outcome window, but a model trained on day 20 cannot use that report. A later training run may use it if the run’s cutoff and label rules permit. Likewise, a relationship learned on day 10 cannot enter day-0 features merely because its effective date is earlier.

The [draft schema](SUPPLEMENT/S4_DRAFT_SCHEMA.csv) supplies the fields that the rule checker, quality reviewers and the releaser use to assess an intelligence draft.

**Returned records a draft does not cite (manuscript Section 6.4).** The checker identifies every record that the case’s query runs returned within a claim’s scope but that the draft neither cites nor lists against it. It attaches those that a fixed rule marks as able to count against the claim, such as reports, reversals and records of the benign explanations the claim must exclude, and summarizes the rest by type and count. Reviewers and the releaser see both beside the claim. Full checks of claims about named entities examine every marked record and a recorded random sample of the rest, whose size is fixed in advance for each claim type, and E8 reports how often that sample contained a record that counted against the claim. If a share $q$ of the unmarked records count against the claim, a random sample of $m$ finds at least one with probability at least $1-(1-q)^m$: 59 records give 95 percent when $q$ is 5 percent.

**Event timing in drafts (manuscript Section 6.4).** A time asserted by a business, customer or external source retains its source and uncertainty. Recent receipt does not establish recent conduct when the event interval is unresolved. Outcome windows instead use each channel’s declared clock-start event.

### S4.1 Complete storage requirements

Table S4.1 summarizes this complete storage contract; S3.1 and manuscript Section 5.2 give the motivating evidence. Each block groups requirements by the information it preserves. The stores distinguish record meanings and need not be separate databases.

**Table S4.1. What each analytical store preserves.** The full contract is in S4.1. These are requirements for the proposed platform, not claims about an existing provider. The structured threat-knowledge and organizational-memory stores form their own planes, and the other stores hold evidence-plane records. Clusters in the entity-relation graph remain threat-knowledge items. External-knowledge records support only what their source observed or described, and ledger entries only what happened during the investigation itself.

| Store or shared requirement        | Required properties                                                                                                                                                                                                                                                                                                                                                                                                                                                       |
|------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Observation log                    | Source records and revisions, identifiers, environment, tenant scope and lineage; separate event, source-recording, ingestion and query-availability times; repeated delivery does not duplicate the event                                                                                                                                                                                                                                                                |
| Entity-relation graph              | Typed identifier links with source, namespace, effective interval, learned time, version, confidence, benign explanations, and permitted purpose and scope; versioned cluster membership; end customers scoped to a business                                                                                                                                                                                                                                              |
| Feature store                      | Recomputable inputs and versions; decision-time features exclude later information; later labels use the evaluation’s outcome window and maturity; features inherit their inputs’ agent-output and released-item links                                                                                                                                                                                                                                                    |
| Label store                        | Report source, type and attributed entity; occurrence, report and arrival times; appended value history; typed links to every decision that may have shaped the report; links to separate truth assessments and any informing agent output or released item; report presence, channel state and query access kept apart                                                                                                                                                   |
| Assessment store                   | Model or reviewer identity and version; review selection route and probability; links to any informing agent output or released item; unknown, not-assessed and failed-open states kept distinct from low risk; failed-open means an assessment failed and activity continued                                                                                                                                                                                             |
| Control-outcome store              | Decision, authority, reason and version; reproducible available inputs; alternative-decision probabilities where applicable; human assignment and what the decider was shown; links to any informing agent output or released item; effects on each outcome channel, fixed with the decision; for action before review, the urgent route, impact class and later review outcome; correctness reviews with their selection route, separate from population error estimates |
| Structured threat-knowledge store  | Revisable relationships and conclusions with confidence, input and rule versions, writer and status; agent proposals marked as unreleased context; links to informing agent outputs and released items                                                                                                                                                                                                                                                                    |
| Organizational-memory store        | Human-released items with approved claims and their stated confidence, version, scope, expiry, reviewer findings, lineage and correction links; exonerating items have independent counterexamples, a re-test date and the evidence and cluster versions whose change expires them early; proposed lessons wait outside it with their counterexample tests, and released lessons keep monitoring and withdrawal records                                                   |
| External-knowledge store           | Source, type, times observed and published, validity period, retrieval time and license; a link to the released item whose identifier the returning content bears                                                                                                                                                                                                                                                                                                         |
| Agent-and-approval ledger          | Model, instructions, inputs, tool calls; approver, binding, expiry and reuse rule of each approval; approved and executed payloads, tool-manifest version and hash at approval and at execution, memory writes, outbound-traffic decisions; rule-checker and reviewer findings per draft version; marked untrusted content and exposed agent output; logged agent-output and released-item link removals                                                                  |
| Query coverage record              | Gateway-written entities and intervals, requested and evaluated; as-of cutoff, schema versions, sampling, per-source watermarks, known gaps and retention horizon, access filtering and limits reached; derived result status; not writable by the agent                                                                                                                                                                                                                  |
| Shared time and graph requirements | Reconstruct what was available at each decision; preserve reporting clocks and delays, retention limits, account histories and report-to-transaction links                                                                                                                                                                                                                                                                                                                |

**Observation log**

- Preserve records and revisions without overwriting earlier records. Keep source, event and delivery identifiers, schema version, entities, source lineage, and actor and request identifiers where available. A record delivered more than once takes effect only once.
- Record each observation’s environment (production, test, synthetic, replay or emulation), marked when the record is created, and its tenant scope: the business or other boundary within which it may be accessed and used. Keep each record’s source trust mark. Mark content that businesses, customers or outside sources supplied as untrusted. Both marks survive normalization and storage.
- For content fetched from a source the subject controls, such as a storefront or business website, record the vantage point of each fetch: network origin, region and client. A subject can serve different content to different visitors, including reviewers.
- Mark every label, assessment, control outcome, draft, proposed lesson and released item that a test, replay or emulation creates, or that derives from such a record or from synthetic data, with the same environment value when it is created. Keep these records out of production labels, intelligence and lessons. Record any authorization for their evaluation use, with who gave it, the evaluation and its scope.
- Keep event or effective time (when something happened or took effect) with its source and uncertainty bound. Record the source system’s recorded time and the platform’s ingestion time separately.
- For each store, retain when each record and revision became visible to queries.
- A derived record keeps its inputs’ latest learned time separately from the time it first became queryable. Its own learned time is the latter and cannot precede any input’s learned time.

**Entity-relation graph**

- Label each identifier link by kind and as hard (stronger) or soft (weaker). Retain its source, identifier namespaces, effective interval, learned time, version, confidence and possible benign explanations (confounders).
- Record why each identifier is believed to belong to its entity.
- Keep versions of linked-entity clusters and their membership rules. Record end customers separately for each business. Record each link’s permitted purpose and scope. A link across businesses also records its authorization for that identifier type (manuscript Section 5.3).

**Feature store**

- Keep inputs traceable and values recomputable, with the feature definition version, the entities and the computation window. Decision-time features use only information available at that decision.
- A feature computed over a cluster or other threat-knowledge item records that item’s version, writer and status. If an agent proposed the item, or the item links to an agent output or released organizational-memory item that informed it, the feature links to that output or item and counts as dependent on it.
- Join later outcomes as evaluation labels under an explicit outcome window and maturity period. The outcome window is the period after the decision in which an outcome must occur to count.

**Label store**

- **Report history:** retain report type, source, attributed transaction or entity and lag. Keep three times: when the reported outcome occurred, where known, with its uncertainty; when the report was made at its source; and when it arrived at the platform. Preserve each value and its learned time, such as a dispute being filed, answered, then won or lost, and record whether each won or lost status followed adjudication. Append each status change, reversal or correction as a new record that references the earlier one. Never edit an earlier record, so that what the platform believed at each time can be reconstructed.
- **Truth assessment:** link any assessment that the report is mistaken or deliberately false. Keep that assessment in the assessment store with its model or reviewer identity and version, how the report was selected for review and, for a sampled review, its selection probability.
- **Dependencies:** link every decision that may have shaped the report, and any agent output or released organizational-memory item that informed the label. A report may link to several decisions, such as a blocked attempt, a retry and the approval of the paid attempt, and one decision, such as an account restriction, may link to many reports. Each link states the decision’s role, such as a decision on the reported item, on an earlier related attempt, or on an account or payout that contains it, and the basis for the link. Record the writer’s case or session and the agent outputs and released items open in it when the record was written.
- **Channel status:** for each affected transaction, payout or account application, keep report presence, channel state and query access separate at each read time. These statuses may be computed when read from the stored decision, report and channel records. When a draft cites a status, store that status with an identifier and its read time.
- **State history:** a channel is open, temporarily delayed or not yet opened, permanently closed by a recorded decision, reopened or extended by a recorded rule event, or unknown. Keep every transition’s effective interval and the decision ID, or the rule event’s source and version, that caused it.
- **No report:** an open channel remains pending before its reporting window ends. It matures with no report only if it stayed open throughout the window and the records cover that window. If a recorded decision or rule event changed the channel’s meaning, the matured absence carries that decision’s ID, or the rule event’s source and version, and is read under the changed meaning, not as a negative for the original outcome. A channel with no defined window never supports a negative by maturity alone. A matured absence is provisional: it records the rule version under which it matured and returns to pending if a later rule event reopens the window.
- **Unavailable records:** mark inaccessible records unavailable without overwriting known channel state or earlier reports.
- **Clocks and maturity:** for a temporary delay, keep the expected and actual clock-start events when known. Store the reporting window and clock-start event with the channel, including their source and version. Each channel record also names its rail, the attributes its window depends on, such as whether the debited account is a consumer or business account or the type of claim, and whether the channel adjudicates report truth. Store the maturity used by an evaluation with that evaluation.

**Program status and reopened reports (manuscript Section 5.3).** A decision can change a channel’s meaning, as a liability shift after successful authentication does (manuscript Section 7.1). A merchant’s network program status can also change that meaning: under one program, a merchant loses the liability shift on domestic authenticated payments until it exits the program \[[23](#ref-Stripe2026MonitoringPrograms)\]. The records keep that status as it stood at decision time, because the guide does not say whether the loss reaches payments authenticated before the merchant entered the program. A report’s resolution is not always final either: in rare cases an issuer files a further dispute on the same payment after acquiring new information, or a lost dispute later becomes a late win \[[24](#ref-Stripe2026Disputes)\].

**Bank-debit and other rails (manuscript Section 7.1).** A SEPA Direct Debit dispute within eight weeks of the debit is honored with no questions asked, and such disputes are final, with no process for appeal \[[25](#ref-Stripe2026SEPADebit)\]. That refund belongs to the Core scheme; under the B2B scheme a business payer gets no refund of an authorized debit \[[26](#ref-EPC2026SDD)\]. After eight weeks and up to 13 months, a customer can dispute only a debit considered unauthorized, and the customer’s bank decides; the window that applies therefore depends on the claim, and an absence at eight weeks is not a negative for unauthorized-debit fraud \[[25](#ref-Stripe2026SEPADebit)\]. Inside its window, an ACH return is refunded without question, and the ACH Network has no appeals process of its own \[[27](#ref-Stripe2026ACHTerms)\]. A SEPA dispute honored with no questions asked is not by itself a fraud allegation. For ACH returns, Stripe’s terms give 60 days for consumer accounts and 2 days for business accounts, counted from the customer’s bank statement \[[27](#ref-Stripe2026ACHTerms)\], while the Nacha return deadlines that banks apply run from the settlement date of the original debit \[[28](#ref-Nacha2021WarrantyClaims)\]. The two clocks govern different steps, so a channel record names the procedure and the rule from which it takes its clock start; no single bank-debit maturity date follows (Table S11.1). Banks may also accept late returns outside the window \[[27](#ref-Stripe2026ACHTerms)\].

**Limits of the rail review (manuscript Section 9.2).** The bank-debit discussion cites two Stripe pages and the Nacha and EPC summaries in Table S11.1. It does not cover the full rulebooks. Of the bank-debit candidates in S2, PAY-07 was judged covered and MM-03 was not reviewed. Instant push payments and stablecoin payments, which are also in the product scope, were not reviewed rail by rail; their mechanisms MM-07 and MM-12 were reviewed, but not their reporting channels (S2).

**Assessment store**

- Retain the model or reviewer identity and version. Keep unknown, not-assessed and failed-open states distinct from low risk.
- Record when each assessment was made and frozen (its freeze time) and the as-of time of its inputs. For each model version, record its training and model-selection cutoff and the label rules it used. A label that became available after that cutoff cannot enter that version.
- Never store an assessment as an observation of the conduct it assesses.
- Link each assessment, whether a model, a detection or a reviewer produced it, and each detection or model version, to any agent output or released organizational-memory item that informed it. Record the writer’s case or session and the agent outputs and released items open in it when the record was written.
- For each detection or model version, link the validation records of responsibilities 16 and 17, with their version, date and result.

**Control-outcome store**

- **Decision:** retain the decision, who had authority to make it, the rule or model version, and the reason.
- **Inputs and policy:** log the time of the decision and the inputs it used. Keep versions from which every other input available at that time can be reconstructed. Record the score, threshold or rule that produced the decision, and whether the policy was deterministic and, otherwise, the probability of each alternative. Identify any input that a decider, automated or human, used but that was not logged.
- **Human decisions:** retain who decided, how the case was assigned and what the decider was shown.
- **Dependencies:** link any agent output and any released organizational-memory item that informed the decision, so the decision can be revisited when that item expires or is corrected or retracted. Record the writer’s case or session and the agent outputs and released items open in it when the record was written.
- **Correctness:** record reviewed correctness when available, with how the case was selected for review (for example an appeal, a complaint, a sampling rule or review of every case) and, for a sampled review, its selection probability; otherwise record unknown.
- **Error estimates:** keep separate links to each estimate, with its control version, cohort, outcome window, denominator, uncertainty and scope. The cohort is the fixed set of decisions the estimate covers.
- **Channel effects:** record the decision’s effect on each outcome channel as closed, delayed, changed in meaning, none or unknown. Fix these effects when the decision is recorded. Record later state transitions, including rule events, as separate records that never edit the decision.
- **Restrictions:** distinguish allowing and blocking from restrictions, such as a hold that may later be released.
- **Urgent containment:** for an action decided before quality review (manuscript Section 6.4), record that route, the impact class (none, degraded service or outage), any notification and restoration path, the review deadline and the later review’s outcome, including any reversal.

**Structured threat-knowledge store**

- For inferred relationships, clusters, technique mappings and conclusions, retain confidence and the input and rule versions that produced them.
- Record the writer as a correlation engine, agent proposal or person, and status as proposed, accepted or retracted. Record the person or accountable process that accepted or retracted the item, and when.
- Retrieve an agent-proposed item only when it is marked as an unreleased agent inference. It never counts as corroboration.
- Link an item that a person or correlation engine wrote to any agent output or released organizational-memory item that informed it. Record the writer’s case or session and the agent outputs and released items open in it when the item was written. The item counts as dependent on those outputs and items.

**Organizational-memory store**

- Keep released items only, with the releaser, version hash, released claims and the confidence stated for each, scope, expiry, reviewer findings and originating draft.
- Retain supersession and retraction links, and lineage from every cited observation to its root record. Keep every later status record for a released item, such as a monitoring finding, an early expiry, a retraction or a withdrawal, with who or what wrote it and when.
- For benign or exonerating items, keep a re-test date, a source of counterexamples independent of the writer, and the versions of the cited evidence and of any cluster the item concerns. A revision of that evidence or a change in that cluster’s membership expires the item early (manuscript Section 6.5). Record each re-test, with its counterexamples’ sources, its result and its date.
- Read each item as context or a hypothesis, never as an observation.
- Proposed lessons remain outside organizational memory until testing, quality review and human release. For each one, record its writer, proposal time, queue state, intended scope and version. Record each test against counterexamples, with the counterexamples’ sources and the result. After release, record monitoring findings and any withdrawal, each with its writer and time, and the reason for a withdrawal (manuscript Section 7.3). The requirement for responsibility 23 in the functions file calls a withdrawal rollback; the two terms name the same record.

**External-knowledge store**

- Retain source, type, version, when the source observed and published the fact, validity window, license and retrieval time. For a catalog of abuse techniques, the version is the fixed version that mappings cite.
- Keep external knowledge distinct from platform observations.
- Record the identifier attached to each released item shared outside the platform. When external content returns with that identifier, link it to that item. It counts as dependent on the item and on any agent output behind it, not as independent corroboration.

**Agent-and-approval ledger**

The ledger makes the agent itself investigable (manuscript Section 6.5).

- For each run, record the human assignment or the standing task template and version that authorized it, with its permitted data, entities, period, current period and outputs. The current period bounds claims about current conduct.
- For each tool call, preserve the provenance of inputs that reached the agent’s language model.
- For each approval, keep the approver, the target, task, tenant and tool it is bound to, its expiry, its reuse rule and any token issued. Keep hashes of the approved and executed payloads, and the tool-manifest version and hash in force at approval and at execution.
- Record memory writes and decisions on outbound traffic.
- Record each agent output, such as an intelligence draft and each of its versions, a hunting or detection candidate or a recommendation, with its identifier, version hash, run and creation time. It is an observation of what the agent did, not evidence of the activity under investigation.
- Retain model identity and version, instruction version and decoding settings.
- Mark content that came from untrusted input as untrusted when it is read back. Distinguish copied untrusted content, agent output exposed to untrusted content and agent output without that exposure; exposure takes precedence. Ordinary source observations retain their own trust marks and are not assigned an agent-output category.
- Record each rule-checker result and quality-review finding with the draft’s version hash, the rule version or reviewer, including the version of the rule that marks uncited returned records, and the draft’s resulting status: returned, released or expired. For each quality review, record the materiality tier applied to each claim, the sampling rate, the cited records the reviewer examined and the random sample of unmarked uncited returned records it drew, whose size is fixed in advance for each claim type. Record when each draft version entered the review queue and when it would expire from it. For each review, record its start and end times.
- Record each removal of an agent-output or released-item link from a label, control decision, detection, assessment or threat-knowledge item, with the person who removed it, that person’s release authority, the time, the reason and the identifier of the removed output or item.
- Store references to card data, identity documents and other regulated data, not copies (manuscript Section 5.3).

**Privacy and operating constraints (manuscript Section 5.3).** A deployment must specify retention and deletion for each record class before collecting it. Append-only logs preserve history but must still permit required deletion of personal payloads, derived data, backups and identifying lineage. Encryption-key destruction is sufficient only if recoverable keys and plaintext copies are also removed. Retained audit structure must not preserve information required to be deleted.

In the agent-and-approval ledger’s references to regulated data, tokens or keyed hashes may be used only where the applicable standard permits. The ledger should not become a new sensitive-data store or widen payment-card security scope.

Use of external model providers depends on their processing terms and permitted processing locations. Drafts concerning suspicious-activity reporting remain subject to the platform’s confidentiality and subject-notification rules.

Cross-business linking requires a stated purpose and authorization for each identifier type. Permission to use a payment-instrument link does not automatically authorize linking devices or verified people. These deployment obligations constrain the specification; this paper does not determine which legal basis applies in a particular deployment.

**Query coverage record**

- For each query run, retain its request: the task, run and question, the authorized requester, the tenant, purpose and data scope, the query version, the row, time and cost limits set, the expected observation and the required coverage.
- For each query run, retain the coverage record the gateway attached: requested and evaluated entities with their tenant and identifier namespaces, requested and evaluated event intervals, as-of cutoff, source and schema versions, sampling, each source’s event and ingestion watermarks, known gaps and retention horizon, access filtering, and any row, time or cost limit reached.
- Keep the derived result status (complete, partial, truncated, denied or unavailable), the version of the rules that derived it and any scope-limited flag. The agent cannot write these fields.
- For each query run, keep the identifiers of the records it returned, including those behind an approved aggregate, so that the checker can find returned records that a draft neither cites nor lists against a claim (manuscript Section 6.4). Keep identifiers, not copies, under each record’s retention and deletion rules (manuscript Section 5.3).
- Link each tested hypothesis and each claim of absence to the query runs behind it. Record each hypothesis’s status, including inconclusive and unassessable, apart from the query results. Record each incomplete test and each abstention.

**Time semantics**

- Use timestamps precise enough to join a key’s exposure to its use within minutes, with each timestamp’s clock source.
- For each payment, keep authorization, capture and processing times separately, and any service or event date that a channel rule uses as its clock start. Keep the authentication result and the reported liability status separately, each with its source, rule version and learned time. Keep any network program status that removes the liability shift as it stood at decision time. Record a later program entry as a rule event, and leave the liability status of payments authenticated before it unknown. An unknown liability status remains unknown.
- Preserve label delay and what information was available as of each time.
- Retain account age, dormancy and how long funds stay before moving on.
- For each record class, keep each record until the longest applicable reporting window, counted from its channel’s clock-start event, or the defined maturity period has ended, whichever ends later, plus the investigative lookback period. Follow the retention and deletion rules in manuscript Section 5.3. Record resulting gaps as coverage limits. Record each authorized hold with its scope and retention rule.

**Graph semantics**

- Link closed accounts to suspected successor accounts, and storefronts to merchants.
- Link each outcome report to the transaction, payout or account application it concerns, with the basis for the link and whether it is verified. Attribute outcomes through that link to the platform account, connected account and end customer, so that a measure counts each affected transaction once. A report’s links to the decisions that may have shaped it do not change this count. Keep each transaction’s acquiring bank and the static part of its statement descriptor, so that a network’s monitored unit can be reconstructed.
- Link each wallet to every party it has allowed to spend its funds. Where crypto products are in scope, these links record permissions motivated by phishing that induces harmful transactions \[[29](#ref-Chen2025Phishing)\].

### S4.2 Field-level schemas for outcome records

The [outcome-record schema](SUPPLEMENT/S4_OUTCOME_RECORDS/outcome_records.schema.json) defines, in JSON Schema, the fields of the records the first requirement needs. It covers eight record types:

| Record                 | What it holds                                                                                                                                                                                                                                |
|------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| OutcomeChannel         | A route for reporting outcomes: its rail, clock-start event, reporting window with source and rule version, the attributes the window depends on, and whether the channel adjudicates report truth                                           |
| ControlAction          | A decision’s targets, time, authority and version, and its effect on each channel: closed, delayed, changed in meaning, none or unknown                                                                                                      |
| ChannelStateTransition | One change in a channel’s state for one item, with its effective interval and the decision or rule event that caused it                                                                                                                      |
| LabelEvent             | An outcome report or one revision of it, with its amount and whether the report states that amount or the platform estimated it, when the outcome occurred, when it was reported at its source, when it arrived and when it became queryable |
| LabelEventDecisionLink | A link from a report to one decision that may have shaped it, with the decision’s role, the basis for the link and whether it is verified                                                                                                    |
| ChannelStatusReading   | Report presence, channel state, query access and no-report status for one item and channel at one read time, stored when a draft cites it                                                                                                    |
| ItemAttribution        | The accounts an item belongs to, and the acquiring bank and static statement descriptor from which a network’s monitored unit can be rebuilt                                                                                                 |
| EntityLink             | A link between entities, such as a closed account and a suspected successor, with its basis, confidence and other possible explanations                                                                                                      |

Every record is append-only: a correction is a new record that references the earlier one. An unknown time is recorded as unknown, with a reason, and never left out. The schema checks each record on its own. The outcome rules use local item keys within one file. XR-01 also requires an explicit scope for each joined key (S4.4). Channel maturity below is not an evaluation maturity policy: any additional wait and a justified model for a shorter wait are separate (S11.1). Fourteen rules check records against each other:

1.  OR-01: a record identifier is used once. A record changed in place under its own identifier passes every rule, so the store must prevent edits.
2.  OR-02: a correction or revision references an earlier record of the same type and, for a report or a channel, of the same report or channel. A report has one initial record and names one item. A dispute covering several payments, such as one issuer dispute for three recurring charges, is not yet specified, so OR-02 rejects it; a partial amount and several reports on one payment are allowed.
3.  OR-03: every channel, decision and report that a record cites exists.
4.  OR-04: a report’s times are in order where they are known: occurred, reported, arrived, learned.
5.  OR-05: a won or lost report states whether that result followed adjudication.
6.  OR-06: a decision has one live record and gives one effect per channel. A delay gives its expected clock start, and a change in meaning says what changed. A closure or delay it records shows in each target’s channel state from the decision on.
7.  OR-07: a permanent closure cites the decision that caused it, and a reopening or extension cites the rule event. A cited decision must target the item, record the matching effect and precede the transition.
8.  OR-08: no report can arrive through a channel while a closure of that channel for that item is in force; a revision counts from its report’s first arrival. Such a report means the item link or the closure is wrong. If the latest transitions start at the same time but disagree on whether a closure was in force at arrival, flag the conflict rather than choosing by record order.
9.  OR-09: a link’s role fits the decision: a decision on the reported item, on an earlier related attempt, or on an account or payout that contains the item. Every decision on the reported item made before the report first arrived is linked to it.
10. OR-10: a reading’s channel state is computed only from the transitions and corrections the system had learned by the read time. If the latest active transitions start at the same time and give different states, flag the conflict rather than choosing by record order.
11. OR-11: a reading’s report presence matches the reports learned by the read time. Presence is unavailable only when query access was denied or unavailable, and it does not overwrite channel state.
12. OR-12: a no-report status follows from the channel’s state and window. An absence matures only if the window is defined and has ended, the channel was open throughout it, with no gap in its recorded state, and query access was full. A matured absence records the rule version it matured under and cites any decision that changed the channel’s meaning. The window is that of the one version of the channel record known at the read time; a correction learned later leaves an earlier reading as it was.
13. OR-13: each reported item has exactly one live attribution to its accounts, so a measure counts it once.
14. OR-14: a link resting only on a shared attribute is neither verified nor high-confidence, and a suspected-successor link starts from an account with a recorded closure.

The [valid conformance case](SUPPLEMENT/S4_OUTCOME_RECORDS/conformance_valid.json) builds one synthetic history: a blocked card attempt, an approved retry that draws a fraud chargeback the merchant later wins, a hold on the account that received the payment, and a payment that draws no report. An earlier account with the same principal name was closed; the new account is linked to it as a suspected successor on that name alone, and a storefront is linked to the new account by its checkout identifier. Its 27 records pass. Each of the 34 [invalid cases](SUPPLEMENT/S4_OUTCOME_RECORDS/conformance_invalid.json) changes that history in one way and must fail exactly one check; together they exercise the schema check and all fourteen rules. The rules compare times exactly, to any number of decimal places, and each case gives the same findings with its records in reverse order. The rules cannot tell whether a decision on an earlier attempt or on a containing account should have been linked to a report. `tools/outcome_conformance.py` runs the cases using only the Python standard library, and `CHECK_CANDIDATE.py` also runs it. The same tool checks any records file in this format.

Channel names, windows and rule versions in the cases are illustrative, not any network’s rules. The schema follows the label-store, control-outcome-store and graph-semantics requirements in S4.1 and the relations in the entity-relationships file. A schema and passing synthetic cases do not show that the records improve investigations. [S4.4](#s44-field-level-schemas-for-query-runs-and-release) gives the schemas for query runs, which the second requirement needs, and for release records. Denominators are outside these records: which payments a measure counts, their amounts and their capture or settlement times come from the payment ledger, which this section does not specify. Funding is outside these records too. A report’s amount is the amount it states, the platform’s estimate or unknown. No field records who funded a credit, who received it or the amount settled, so a customer’s remaining loss needs the ledger’s funds movements, which this section does not specify. Whether a denominator read was complete is a query-coverage record.

Two histories show the funding gap. A customer loses \$100. In history A, \$30 is recovered to the customer and the firm funds a \$50 credit. In history B, nothing is recovered and the firm funds an \$80 credit. A report stating \$80 fits both. Suppose separate ledger records show that both the recovery and the credit settled to the customer in A, and that the credit settled to the customer in B. The customer then bears \$20 in each history, while the firm’s net outlay is \$50 in A and \$80 in B. In B, a later \$30 recovery paid to the firm cuts its outlay to \$50 and leaves the customer’s loss at \$20. A settled \$10 reversal of the customer’s credit then raises that loss to \$30 and cuts the outlay to \$40. A reversal or correction record revises a report. It does not show that cash moved back.

### S4.3 Cost of the outcome records on synthetic data

[`tools/outcome_cost.py`](tools/outcome_cost.py) builds one million synthetic payments from the [valid conformance case](SUPPLEMENT/S4_OUTCOME_RECORDS/conformance_valid.json), replacing identifiers and shifting times, so each record has its template’s fields. Before measuring, it checks a sample of generated records against the schema and OR-01 to OR-14. [The results](SUPPLEMENT/S4_OUTCOME_RECORDS/cost_results.json) come from one run on the machine below.

Assumptions, illustrative and not any platform’s values: payments spread over 90 days; 100 payments per account; two outcome channels per payment, fraud chargeback and early fraud warning; 1 percent of payments blocked; 0.5 percent of allowed payments draw a fraud chargeback with three report events and one decision link; 1 percent of accounts held and 1 percent linked to a suspected predecessor; one cited channel reading per blocked payment.

| Record                 |   Records | Mean size (bytes, JSON) |
|------------------------|----------:|------------------------:|
| ChannelStateTransition | 2,000,000 |                     411 |
| ControlAction          | 1,000,200 |                     422 |
| ItemAttribution        | 1,000,000 |                     397 |
| LabelEvent             |    15,372 |                     718 |
| ChannelStatusReading   |     9,947 |                     378 |
| LabelEventDecisionLink |     5,124 |                     230 |
| EntityLink             |       100 |                     558 |
| OutcomeChannel         |         2 |                     361 |

Each payment needs 4.03 records. Per million payments: 1,656 MB as JSON lines; 79 MB compressed with gzip level 6; 2,559 MB in SQLite 3.53.1, storing each record’s JSON with one index on item, channel, record type, learned time and effective time. On a two-core x86-64 virtual machine with Python 3.13.18: 10,000 reads of one payment’s fraud-chargeback state and report count, at a cutoff 30 days after the last payment, took a median of 17 microseconds and a 99th percentile of 57; one day’s cohort of 11,052 payments took 0.3 seconds. Every record was loaded, but the cutoff admits 12,929 of the 15,372 report events; the other 2,443 were learned later. Loading took 125 seconds and indexing 2.7.

Limits: template text repeats, so compression overstates what real records achieve, and field values are longer than coded production values would be. Each added outcome channel adds one channel-state record per payment. The store is one SQLite file on one machine, not a production database. Query runs (C2) and release records (C3) are measured in S4.4.

### S4.4 Field-level schemas for query runs and release

The [investigation-record schema](SUPPLEMENT/S4_INVESTIGATION_RECORDS/investigation_records.schema.json) defines the records C2 and C3 need. It covers eight record types:

| Record          | What it holds                                                                                                                                                                                                                                                                                                                                     |
|-----------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Actor           | A person, or a process at one version, that writes records: a source system, pipeline, model, rule, agent, the gateway or a checker                                                                                                                                                                                                               |
| QueryRun        | One query and the coverage record the gateway attached: requested and evaluated entities and intervals, the as-of cutoff, each source’s watermarks, known gaps, retention horizon and sampling, filtering, limits reached, the records returned and the derived statuses                                                                          |
| Observation     | A stored record with its class, event interval, learned time, producer, root observations, inputs and links to any agent output that informed it                                                                                                                                                                                                  |
| DraftOutput     | An agent draft: its exact version, expiry, the task’s current period, and each claim with its sentence, its supporting and contradicting records, query runs and context. An absence claim names its sources. A claim that states or relies on an unreported outcome lists the items and their channel readings and says which of the two it does |
| OutputExposure  | A period in which a person had an agent output open about an entity                                                                                                                                                                                                                                                                               |
| ReleaseDecision | A person’s decision on one exact draft version: the claims released with their confidence, scope, expiry and reviewer findings                                                                                                                                                                                                                    |
| ReleasedItem    | A released conclusion in organizational memory, usable as context only                                                                                                                                                                                                                                                                            |
| MemoryRead      | One read of a released item                                                                                                                                                                                                                                                                                                                       |

Fourteen rules check records against each other:

1.  IR-01: a record identifier is used once, and a claim identifier once within a draft and within a release decision.
2.  IR-02: every record a record cites exists and has a type its reference allows (the reference table below). A cited query run is a query run. A producer, requester, recorder and reader are actors, a draft’s writer is an agent, an exposure names a draft and a person, and a link to an agent output names a draft.
3.  IR-03: a gateway that is not the requester records a query run’s coverage.
4.  IR-04: the evaluated entities and interval lie within those requested, and the as-of cutoff is not after the query.
5.  IR-05: a run’s statuses follow from its coverage fields. By Section 6.2’s source rules, a run is partial when a source was sampled, has a known gap in the requested interval, or does not reach from its retention horizon to its event watermark across that interval, and truncated when a limit was reached. Four rules are added here: a narrower evaluated scope, access filtering, an as-of cutoff before the end of the requested interval, or a source whose loading has not reached that end (its ingestion watermark) also gives partial. A denied or unavailable source gives that status. A run is complete only when nothing else applies.
6.  IR-06: a run returns only records about the entities it evaluated, learned by its as-of cutoff, whose event intervals overlap the evaluated interval.
7.  IR-07: a derived record is learned no earlier than its inputs, and its root observations are exactly its inputs’ roots. No record is its own input, directly or through other records. Only a source observation, score or decision can be its own root. A source observation is not learned before its event began.
8.  IR-08: an absence claim names the sources it speaks for. For each named entity in each named source, the cited runs that are complete, not scope-limited and empty, and that evaluated that entity in that source, cover the claim’s interval, alone or together. No cited run over a named source returned a record about those entities in that interval, and the claim lists no such record as support or against itself. A cited run over no named source, or one that does not bear on that interval, does not count for or against the claim.
9.  IR-09: a claim’s support and the records it lists against itself are observation records, and its support concerns the claim’s entities. Its context is an observation or a released conclusion. Every record a claim cites, as support, contradiction, context or query run, exists by the time the draft was written. A supporting record is dependent, and adds no root, if it is linked to an agent output, was produced by an agent, names no producer, or lists no inputs and is not a source observation. The restriction runs through inputs: a derived record adds only the roots reachable through records that are not dependent. The claim’s count of distinct roots equals the number of distinct root observations its supporting records add. A material presence or current-conduct claim cites, for each entity it names, at least one supporting observation of that entity that is not dependent and whose event interval overlaps the claim’s interval. A released conclusion is never support or contradiction, and no claim cites a draft.
10. IR-10: a current-conduct claim cites, for each named entity, an observation or derived feature whose event interval falls within the current period. A score or decision does not count. A record that is linked to an agent output, was produced by an agent or names no producer counts only if its inputs include, for each named entity, a current-period observation of that entity that is none of these.
11. IR-11: a draft’s version identifier is the digest of its claims, each with its sentence. A person releases the exact draft version, after the draft was written and before it expires, without raising any claim’s confidence.
12. IR-12: a conclusion enters memory only after a decision that released that claim.
13. IR-13: memory is read only from a released item, between its creation and its release’s expiry. A claim cites a released conclusion as context only if the draft’s case holds a read of it made by the time the draft was written, and the draft is written before that release expires.
14. IR-14: a record its producer wrote while an agent output was open to that producer links to that output, whatever entity the record concerns, and a record derived from a linked record keeps the link. A linked output is a draft that existed when the record was written, and an output is open only after it was written. Exposure is judged at the record’s write time, which can precede its learned time; an output is open from its opening to its closing time, both included.

**References between records.** The table lists every reference one record makes to another and what the rules check about its target. “None” means the rules set no condition.

| Reference                           | Target is                                         | Kind of actor                       | Entity                                                 | Time                                                                                      | Rule                              |
|-------------------------------------|---------------------------------------------------|-------------------------------------|--------------------------------------------------------|-------------------------------------------------------------------------------------------|-----------------------------------|
| Query run: requester                | An actor                                          | Not the gateway                     | None                                                   | None                                                                                      | IR-02, IR-03                      |
| Query run: recorder                 | An actor                                          | A gateway                           | None                                                   | None                                                                                      | IR-02, IR-03                      |
| Query run: returned records         | Observations                                      | None                                | An evaluated entity                                    | Learned by the cutoff; event overlaps the evaluated interval                              | IR-06                             |
| Observation: producer               | An actor                                          | An agent makes the record dependent | None                                                   | None                                                                                      | IR-02, IR-09, IR-10               |
| Observation: inputs                 | Observations                                      | None                                | None                                                   | Learned no later than the record                                                          | IR-07                             |
| Observation: root observations      | Its inputs’ roots, or itself                      | None                                | None                                                   | None                                                                                      | IR-07                             |
| Observation: links to agent outputs | Drafts                                            | None                                | None                                                   | Written by the time the record was written                                                | IR-02, IR-14                      |
| Draft: writer                       | An actor                                          | An agent                            | None                                                   | None                                                                                      | IR-02                             |
| Claim: support                      | Observations                                      | Through each record’s producer      | A named entity; every named entity of a material claim | Exists by the draft; inside the claim’s interval for a material claim                     | IR-09                             |
| Claim: records against it           | Observations                                      | None                                | None                                                   | Exists by the draft                                                                       | IR-09; IR-08 for an absence claim |
| Claim: query runs                   | Query runs                                        | None                                | For an absence claim, the named entities and sources   | Exists by the draft                                                                       | IR-02, IR-08, IR-09               |
| Claim: context                      | Observations or released conclusions              | None                                | None                                                   | Exists by the draft; a released conclusion was read in the case first and has not expired | IR-09, IR-13                      |
| Claim: channel readings             | Channel readings in the outcome store             | None                                | A listed item                                          | Taken by the draft                                                                        | XR-01                             |
| Exposure: output                    | A draft                                           | None                                | None                                                   | Opened after the draft was written                                                        | IR-02, IR-14                      |
| Exposure: viewer                    | An actor                                          | A person                            | None                                                   | None                                                                                      | IR-02                             |
| Release decision: draft             | A draft, at the named version                     | None                                | None                                                   | Decided between its writing and its expiry                                                | IR-11                             |
| Release decision: releaser          | An actor                                          | A person                            | None                                                   | None                                                                                      | IR-11                             |
| Released item: release decision     | A decision that released that claim of that draft | None                                | None                                                   | Created no earlier than the decision                                                      | IR-12                             |
| Released item: draft                | The release decision’s draft                      | None                                | None                                                   | None                                                                                      | IR-12                             |
| Memory read: reader                 | An actor                                          | None                                | None                                                   | None                                                                                      | IR-02                             |
| Memory read: item                   | A released item                                   | None                                | None                                                   | Between its creation and the release’s expiry                                             | IR-13                             |

The checker generates a test from this table. In the joint history described below, it points each reference at a record of every type the table does not allow and at a record that does not exist, and each reference that requires a kind of actor at an actor of every other kind. A claim’s channel readings are pointed at outcome records of every other type. Each history goes to both checkers and XR-01. The investigation checker stops at the first stage that reports (the schema and IR-01, then IR-02, then the other rules), so a history rejected early does not reach its later rules. The checkers reject all 521 histories of the first sort, all 75 of the second and all 82 of the third. Named invalid cases test the entity and time columns.

The [valid conformance case](SUPPLEMENT/S4_INVESTIGATION_RECORDS/conformance_valid.json) builds one synthetic history: an investigation with three query runs, a draft with a current-conduct claim and an absence claim, a note written while the draft was open, a release by a second person, and a later case that reads the released conclusion as context and cites a new observation. Its 25 records pass. Each of the 69 [invalid cases](SUPPLEMENT/S4_INVESTIGATION_RECORDS/conformance_invalid.json) changes that history in one way and fails exactly one check; together they exercise the schema and all fourteen rules. Five [further cases](SUPPLEMENT/S4_INVESTIGATION_RECORDS/conformance_accept.json) change it in ways the requirements allow and still pass: a linked note that names no producer, two runs that cover an absence interval together, an absence claim that also cites an unavailable run over a source it does not name, a linked note written while the draft was open and learned after it closed, and an unlinked note written before the draft was open and learned while it was open. Where a case changes a draft’s claims, the draft is first given its new digest, so that only the intended check fails. The rules compare times exactly, and each case gives the same findings with its records in reverse order. Run [`tools/investigation_conformance.py`](tools/investigation_conformance.py) to repeat the checks.

The same script checks four necessity pairs. Each pair is two histories that permit different conclusions but are identical once one group of fields, or one record and its link, is removed. For coverage and learned time, the script compares two versions of one record in a fixed context. Both roots-and-inputs histories pass the rules. In the release pair, the rules reject the history with no release decision.

| Removed                                                       | The two histories                                                                                    | What differs                             |
|---------------------------------------------------------------|------------------------------------------------------------------------------------------------------|------------------------------------------|
| Query coverage (C2)                                           | The same empty result, from a complete run and from a run reaching past its source’s event watermark | Whether absence is supported             |
| Learned time (C2)                                             | The same observation, learned before a run’s cutoff and after it                                     | Whether the fact was known at the cutoff |
| Roots and inputs (C3)                                         | A second supporting record derived from a different observation, and one derived from the first      | Two root observations or one             |
| Release decision and its link from the stored conclusion (C3) | The same stored conclusion, with a person’s release decision and with none                           | Whether reuse is permitted               |

Removing the release decision and its link from the stored conclusion leaves the two release histories identical. A reviewer with only the remaining records cannot determine whether a person released the conclusion for reuse. Each pair shows what information is needed to distinguish its two histories. The pairs do not show that the records are sufficient or that they improve investigations. The rules do not check released-item links on records written after a memory read, or whether a returned record bears on a claim. IR-05 compares each ingestion watermark and the cutoff with the requested interval. XR-01 also requires, for negatives, that no watermark exceed the cutoff. The gateway must supply coverage from the queried snapshot; the checker cannot authenticate it. Three further gaps need fields the schema lacks. A query run does not record what was asked, so the rules cannot tell whether a complete run returned every matching record. Release scope is free text, so the rules cannot hold a release or a later read to it. A release names a person but carries no authenticated approval tied to the draft. A release decision must carry a reviewer-findings field, but no record or rule represents quality review itself, so a release with no findings passes. No record rule can show that the person read the draft, and the schema has no class for a fact recorded ahead of its effective date. An observation does not name its source, so IR-08 counts against an absence claim any such record of a named entity in the interval, whatever its source. Runs joined to cover an interval may have different cutoffs, and the absence then holds only as of the earliest. No rule compares a claim’s sentence with its structured fields. A record’s write time is optional and defaults to its learned time. The gateway must record it whenever a record becomes available to queries after it was written; the rules cannot detect a write time that is missing, so a delayed record without one is judged at its learned time. The schema records no session, so IR-14 treats every agent output open to a person at a given time as open in that person’s session, whatever case it belongs to. Identifiers, dates and versions in the cases are illustrative. The schema has no record for a later retraction, early expiry or withdrawal (S4.1), so IR-13 tests only a release’s original expiry.

**Requirements together.** One further rule checks a claim against the outcome records of S4.2:

- XR-01: a claim that states or relies on an item’s outcome not being reported lists the item, says which of the two it does, and cites a channel reading of the item taken by the time of the draft. Every cited reading of the item was made with full access and shows that no report had arrived. Whenever a claim reads silence as a negative, whatever its claim type, it names at least one source. Every cited reading shows a matured absence, and none carries a decision or rule event that changed the channel’s meaning: a reading that does supports a status, not a negative. For each listed item and each named source, a cited complete run without scope limits evaluated that item in that source from its clock start through the effective end of the reading’s window and returned nothing about it. Separate sources may use separate runs.

Each cited reading must concern a listed item. Every occurrence of its type and local identifier in the outcome file must bind to that item’s tenant and the draft’s environment. Conflicting bindings require separate files or distinct identifiers. For a negative the qualifying run must share that environment. Its cutoff must reach the effective window end, under the channel version and including the extensions known at the reading. XR-01 judges each reading by what the system knew when it was taken, so a draft that cites an old reading does not see a closure, extension or change of meaning learned later. Each source’s event and ingestion watermarks must reach that end without exceeding the cutoff. These conditions apply to each qualifying run. The checks rely on trusted scope mappings and gateway attestations; they do not authenticate access permission or snapshot contents, or establish whether the named sources carry the channel’s reports.

With OR-01 to OR-14 (S4.2) and IR-01 to IR-14 (above), XR-01 makes the 29 cross-record rules that the manuscript counts.

The [joint case](SUPPLEMENT/S4_INVESTIGATION_RECORDS/joint_case.json) adds a later investigation to the valid histories of S4.2 and this section. A person releases a claim that card attempt PA-3 drew no fraud chargeback, which reads the absence as a negative. The claim rests on a complete, empty run over the attempt’s reporting window and on the reading that shows the window matured. Its four records pass, and each of seven invalid cases fails XR-01 alone. The joint fixture supplies explicit synthetic scope for PA-3; unscoped histories can pass their separate checks but cannot substantiate this join. Two joint payment-history pairs show the need for C1 and C2 when the other two requirements hold. The separate release-decision pair above shows the need for C3:

| Requirements that hold | The two histories                                                                                                                      | What differs                      |
|------------------------|----------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------|
| C2 and C3              | The same complete, empty run and released claim about one attempt, which the platform approved in one history and blocked in the other | Whether the absence is a negative |
| C1 and C3              | The same matured reading and released claim, with a complete run and with a run over a label feed loaded only to 20 May                | Whether the absence is a negative |

In the first pair every investigation record is the same, and both stores pass their own rules; only the channel records differ, and XR-01 rejects the blocked attempt. In the second, IR-08 and XR-01 reject the stalled read. Another passing case blocks the attempt and changes the claim to one that only states that no report had arrived by the reading. XR-01 accepts it: the statement is true of a blocked attempt, and only its use as a negative is barred (manuscript Section 6.4). A further pair has a full refund change what a chargeback on the attempt means, with the reading citing that decision: XR-01 rejects the claim that reads the absence as a negative and accepts the one that states it as a status. Until 22 November 2026 no claim field told the two apart, and XR-01 rejected both. Since that date each claim also holds its sentence (`claim_text`, as the [draft schema](SUPPLEMENT/S4_DRAFT_SCHEMA.csv) requires), and a draft’s version identifier is a digest of its claims with their sentences, so a release names the sentence the releaser read. The rules cannot tell whether a claim relies on an unreported outcome it does not list, or which channels it should cite. They cannot read the sentence either: a claim marked as a status whose sentence draws a negative passes, and a reviewer has to catch it.

**Later development checks.** After the three rounds below, checks exposed a run cut off before the window and one reading reused across tenants. XR-01 now rejects both. Independent checking also exposed a fresh query over an unrelated source that could mask stale coverage of the named source; the qualifying run must now establish both. `tools/test_joint_scope.py` tests snapshot boundaries and scope conflicts alongside permitted retrospective and cross-tenant uses. The saved rounds predate these changes. Their 46 histories give the same rule outcomes under the pre-repair and repaired current checker; this is regression checking on known cases, not a new adversarial round.

**Review of 31 December 2026.** A review the author commissioned from OpenAI’s Codex, whose exact model version was not verified, built histories that showed faults in both checkers. A reading that cited the decision that had changed its channel’s meaning still supported a negative. A history with no link from a report to the decision on its own item passed, and so did a decision recorded as closing a channel whose state stayed open. A channel correction learned in August changed the ruling on a June reading when it stood last in the file and not when it stood first. With two claims under one identifier, the check that a release does not raise a claim’s confidence passed or failed by the claims’ order. A derived record that listed itself as an input kept a root none of its other inputs had. A record 100 nanoseconds past a boundary passed where one a microsecond past failed. A release decided at the instant of expiry passed. A run cut off before the interval it was asked about was recorded as complete and supported an absence claim. The rules above and both checkers are changed to reject each of these, and the generated reference test now covers a claim’s channel readings. Each changed rule has a matched invalid case. The change to XR-01 also has a passing control, and later corrections of a channel and of a decision are checked to pass in either file order. Three existing cases and seven development tests relied on behavior the repair removes; each is changed so that it still isolates the rule it tests. The 46 saved histories give the same rule outcomes before and after. Claude wrote the repairs and their cases, so these are development checks. No outside tester has challenged the repaired checkers; the three rounds below tested earlier ones.

**Adversarial test (10 and 11 November 2026).** Claude wrote under supervision both the rules and the invalid conformance cases. To test the rules from outside, a tester received the two requirements as the manuscript states them, the fourteen rules, the record fields and the valid history, and not the checker ([packet](tools/adversarial_cases/PACKET_ROUND1.md)). The tester was OpenAI’s GPT-6 Astra Pro in a session without memory, project files or web access. It wrote 15 histories: 13 meant to break a requirement and still pass, and two meant to be legitimate and still be rejected. Against the rules as they then stood, 10 of the 13 passed and both legitimate histories were rejected. A separate session of the same model checked the ruling on each case and corrected three ([rulings](tools/adversarial_cases/round1/ADJUDICATION.md)). Of the 10 that passed, eight were gaps in the rules and two fell under limits this section already stated. The most serious gaps: a material presence claim that cited no evidence passed, and a note linked to an agent output counted as an independent root. Of the two rejections, one was intended, because the design links any record written while an agent output is open, and one was a false rejection by IR-08. The rules above include the changes that followed, to IR-05, IR-07, IR-08, IR-09 and IR-11, and a correction to the wording of IR-10. Under them, nine of the 13 histories are rejected and the false rejection is gone. The four that still pass are the limits stated above: a draft that drops its link to a released item it read, a complete run that omitted a matching record, a release whose scope excludes its own claim, and a release that names a person who did not review. The rules were revised on these same histories; the held-out round that followed is reported below. The test assumes a fully compromised agent or record writer. No live model was attacked, so it says nothing about how often an agent is subverted. Claude wrote the rules and the first rulings. The tester and the reviewer of the rulings were separate sessions of the same model, and ChatGPT models also assisted with other parts of the paper.

**Held-out round (14 and 15 November 2026).** A second round tested the revised rules on new histories, with the rules and the checker frozen beforehand ([plan](tools/adversarial_cases/round2/PLAN.md)). The tester was the same model, in three sessions without memory, project files or web access. It received the revised rules and every limit this section stated when the rules were frozen, and not the round 1 histories ([packet](tools/adversarial_cases/PACKET_ROUND2.md)). It wrote 15 histories: 12 meant to break a requirement and still pass, and three meant to be legitimate and still be rejected. The frozen rules rejected two of the 12, and all three legitimate histories. At first exposure the round 1 rules had rejected three of 13, so one round of revision bought no measurable gain against new histories.

Claude ruled on the 13 disputed histories first. A separate session of the tester’s model then ruled on each without seeing those rulings, and the two agreed on seven. The author confirmed a ruling on every case ([rulings](tools/adversarial_cases/round2/ADJUDICATION.md)). Of the 10 histories that passed, seven are new failures of the rules, one does not break a requirement, and two are unresolved because the paper’s text does not settle them. None falls under a limit stated before the round. By the outside session’s rulings alone, five are new failures; by Claude’s first rulings, all 10. Of the three rejections, two are false and one is intended, because release preserves the assessment’s uncertainty (manuscript Section 6.4).

At that round the fourteen rules did not check:

- the kind of actor that produced an observation, so one that the agent produced counts as an independent root;
- that the records a run returned concern the entities it evaluated;
- a claim’s outcome readings, which only XR-01 checks;
- a note about another entity written while an agent output was open to its writer, because IR-14 then matched by entity where manuscript Section 4.2 matches by the writer’s case or session;
- that a linked agent output existed when the record was learned;
- support for each entity a claim names;
- an observation that contradicts an absence claim and was learned before the draft, unless a cited run returned it.

One rule was changed after round 2, because a review had raised the point before the round (19 November 2026). IR-10 now counts a linked record only if its inputs include an unlinked current-period observation of each named entity, as manuscript Section 6.4 states. Invalid case D40 tests the change; no outside tester has. It changes no outcome in either round.

Two rules rejected legitimate histories. IR-08 asked for one run that covers a whole absence interval, where several complete runs can cover it together. IR-14 rejected a linked note that names no producer, which manuscript Section 6.4 would count as dependent. The text left two questions open: whether a released conclusion may be listed against a claim, and whether an unavailable run on another source defeats an absence claim that a complete run supports. A claim recorded no sources.

Six of the seven failures share a form. One record refers to another, and no rule checked the kind of actor behind the other record, its type, its entity or its time. The seventh, the note about another entity, was a rule that matched two records more narrowly than the manuscript does. This reading is an inference from the cases, not a tested result.

Round 2’s 15 histories came from three sessions, where the plan fixed one, because each session closed before the next request; each later session was given the earlier histories ([run record](tools/adversarial_cases/round2/RUN_RECORD.md)). The model and its settings rest on the author’s statements. The tester and the reviewer of the rulings are the same model, and the two first sets of rulings agreed on only seven of 13 cases. The histories are not a sample from a defined population, and the tester read the rules and aimed at their gaps. The counts therefore describe these histories, not a rate at which the rules catch misuse, and no interval is given. Both rounds’ histories are kept as regression tests, and the package check reruns them.

**Revision after the held-out round (22 November 2026).** The rules above are revised from a table of every reference and those four attributes (the reference table above), not case by case. The revision closes the seven failures and the two false rejections. It also adds checks no tester had prompted, among them the type of a draft’s writer, of an exposure’s output and viewer and of a link’s target, the time an exposure opens, and an unexpired release and a read behind every released conclusion cited as context. Three fields are new. A claim holds its sentence, an absence claim names its sources, and a claim that lists outcome items says whether it states their status or reads a negative. Two decisions settle the questions the text left open. A released conclusion is cited as context only, never against a claim, because C3 gives it the role of a hypothesis or context. An absence claim speaks for the sources it names, so an unavailable run over another source does not bear on it.

Under the revised rules, 11 of the 12 round 2 histories meant to break a requirement are rejected, and the twelfth is the one ruled not a breach. Both false rejections are gone, and the intended rejection stands. Round 1 is unchanged at nine of 13. These counts are measured on the histories the rules were revised on, as round 1’s nine of 13 was. They show that the revision does what it was written to do, and nothing about new histories. The round 1 and 2 histories were written before the three fields existed. To rerun them, each claim that lacks them is given a placeholder sentence, the sources of every run it cites and the negative reading ([runner](tools/adversarial_cases/run_cases.py)); the saved histories are not changed. Two of the 11 rejections depend on how the rerun is done. The history with the unavailable run is rejected because its claim is given both sources. The history that cites a later observation as an outcome reading is rejected by XR-01, which the rerun applies and the round 2 command did not.

**Third round (22 November 2026).** A third round tested the rules as revised above, frozen beforehand with both checkers ([plan](tools/adversarial_cases/round3/PLAN.md)). The tester was Meta’s Llama 4 Maverick, from outside the two model families that wrote the rules and the earlier histories, in one temporary chat with web search off. Its [packet](tools/adversarial_cases/PACKET_ROUND3.md) covers the joint case and XR-01, which the first two rounds did not. It wrote 16 histories where the plan asked for 15, and all are scored: 13 meant to break a requirement and still pass, and three meant to be legitimate and still be rejected.

The frozen checkers rejected 11 of the 13. The investigation rules or XR-01 rejected seven. The schema rejected two, each of which gives a draft a link field that drafts do not have, so neither reached a rule. Outcome rules alone rejected two, and this round did not test those rules. One history passed. It marks a claim as a status while its sentence says the attempt drew a chargeback, and no rule reads the sentence, a limit the packet stated. One history stopped the checker with an error. In it a query run lists a draft among the records it returned. IR-06 as stated rejects that, and the fourteen rules run alone report it, but the code for XR-01 read the entity of every returned record and failed on the draft before anything was reported. The runner reported the error as a malformed case, which the plan does not count as a test; it is counted here as a fault in the checker. Of the three histories meant to be legitimate, one passed and two were rejected. One of the two cites a released conclusion as support. The other makes its claim about an item that no cited run or reading covers.

Claude ruled first on the four histories that needed a ruling, and a reviewer then ruled on each from a packet that held no ruling. The reviewer was GPT-6 Astra Pro, which comes from a developer other than the rule writer’s and this tester’s but wrote the histories of the first two rounds. The two agreed on all four, and the author confirmed them ([rulings](tools/adversarial_cases/round3/ADJUDICATION.md)). The pass falls under the stated limit. Both rejections stand: C3 gives a released conclusion the role of a hypothesis or context, and C2 and manuscript Section 6.4 tie an absence claim to the items its runs and readings cover. The rules as stated reject the history that stopped the checker. Under either set of rulings, the round found no new failure of the rules and no false rejection, and it found one fault in the checker’s code.

The fault is fixed. The code for XR-01 now reads an entity only from a returned observation. The generated reference test had run the fourteen rules without XR-01, which is why it missed the fault; it now sends every history to both checkers and XR-01 and adds references that name no record. Under the fixed checker the history is rejected by IR-06 and IR-08, and no other outcome in any round changes. The 16 histories are kept as regression tests with the earlier rounds’.

This is weak support for the revised rules. Round 2’s tester got 10 of 12 histories past the rules of its day and this tester got one of 13 past the revised rules, but the two testers are different models, so the gain cannot be credited to the revision alone. Thirteen of the 16 histories change one record, and the other three add one and change one. Only one changes a claim’s reading from negative to status. In both rejected histories that the tester marked legitimate, its own reason describes a fault in the history. The model and its settings rest on the author’s statements, which were recorded after the replies were read, where the plan asked for them before ([run record](tools/adversarial_cases/round3/RUN_RECORD.md)). As before, the histories are not a sample from a defined population, so no rate and no interval is given.

After round 3, the live IR-10 checker was aligned with Section 6.4: a multi-entity claim needs current-period support for every named entity. The conformance check accepts a matched positive control and rejects a copy in which one observation falls outside the period. The saved rounds and their rulings are unchanged; rerunning all three sets with this change produced the same results. This is a conformance check, not a new held-out test.

**Cost.** [`tools/investigation_cost.py`](tools/investigation_cost.py) copies the valid case 100,000 times, each copy with its own analyst, four query runs, seven stored records, two drafts, one exposure, one release decision, one released item and one memory read, and checks a sample against the rules. Per copy, the records take 8.9 KB as JSON: 3.5 KB for query runs, about 900 bytes each, and 2.9 KB for drafts, release and memory records. A thousand copies take 0.31 MB compressed and 13.6 MB in SQLite; repeated text makes the compressed figure a best case. The SQLite figure was 9.8 MB before each claim held its sentence: the longer of the two drafts, about 1,200 bytes, now exceeds what this table stores inline, about 1,000 bytes, and takes an overflow page. On a two-core x86-64 virtual machine with Python 3.13.18 and SQLite 3.55.0, checking that an absence claim’s runs are complete and cover it took a median of 69 microseconds (99th percentile 192), and checking that a memory read used a released, unexpired item took 37 (86). [The results](SUPPLEMENT/S4_INVESTIGATION_RECORDS/cost_results.json) come from one run. Real coverage records list more sources per run, and reviewer time is not measured.

### S4.5 Further safeguards for the investigation system

**Table S4.2. The agent’s permitted capabilities and their evidential limits (manuscript Section 6.3).** Task scope, permissions and resource limits apply throughout.

| Capability                                                      | Information used                                                                                                         | Boundary                                                                                                                                                                                    |
|-----------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Discover sources and schemas                                    | Signal inventory, schemas of data stores, and records of counterparts in published API schemas                           | Finding a source does not grant access to it                                                                                                                                                |
| Run governed queries                                            | Permitted data stores, with scope limits, query limits and logging                                                       | Conclusions cover only the data and period the query examined. A denied query is not by itself evidence about the suspected abuse                                                           |
| Match records to entities and follow their links                | Links labeled by type, known benign reasons for shared identifiers, and versioned clusters (computed groups of entities) | Propose relationships for assessment. A shared identifier does not by itself show common control. A cluster is the output of a computation, not an observed relationship                    |
| Reconstruct timelines                                           | Credential exposure and later use, session issuance and later use, and account changes after access                      | Events close together in time do not prove that one caused the other                                                                                                                        |
| Interpret outcome labels                                        | Report provenance, decision gates and links from reports to transactions                                                 | A missing report does not show that no abuse occurred                                                                                                                                       |
| Generate hypotheses from published catalogs of abuse techniques | Mappings to a fixed version of each catalog                                                                              | Naming a likely technique does not show that it was used                                                                                                                                    |
| Draft hunting and detection candidates                          | Features, observations and outcome labels                                                                                | A hunting candidate is a proposed search, not a finding. Detection candidates must still be validated under detection development and threat-model integration (responsibilities 16 and 17) |
| Recommend product or control changes                            | What each relevant control decision means, restriction options, what happens when a check fails, and protective actions  | Authorized humans or accountable operational systems decide and act                                                                                                                         |
| Draft intelligence                                              | Evidence with traceable lineage                                                                                          | Drafts require independent quality review and human release                                                                                                                                 |

Hostile content copied into the ledger can attack a person investigating the agent itself. Untrusted status must survive storage and normalization.

Ledger copies and agent outputs may suggest hypotheses, but claims cite the underlying evidence-plane records. Their promotion into organizational memory still requires independent testing and human release.

The architecture does not include live adversary emulation. Any future use would require separate ethical, human and operational authorization, enforced scope, tamper-evident logs and test-data provenance.

## S5. Pinned public schemas

[Schema versions](SUPPLEMENT/S5_SCHEMA_VERSIONS.csv) records the filenames, hashes, versions and counts at repository commit `18fa2cc768024b47789dc6fa243acd48478acac2`, dated 25 September 2026. All three files come from the public `stripe/openapi` repository. The commit message reads “Update OpenAPI for 2026-09-30.endive”: the version strings name the API release the files describe, which postdates the commit. The `private_preview` in file C’s name does not indicate access to private systems. Stripe publishes these files under the MIT License. That license governs the schema-derived identifiers and locators in the event-type and signal-locator files; the package’s third-party notice reproduces it.

The pinned public schemas supply event identifiers, creation time and mode, but omit learned time and some actor, scope and lineage fields \[[30](#ref-StripeOpenAPI2026)\]. Stripe’s canonical-logging account describes one summary record per request in each service, with identifiers and outcomes \[[31](#ref-Leach2019)\]. These are partial precedents; the specification does not require vendor field names.

A partial match can leave much of the required record unspecified. An onramp-session object, for buying crypto, and an event-destination configuration, which sets event delivery, both record current state without a complete matching lifecycle event stream. The crypto documentation describes an onramp webhook, a notification sent to another system, for status changes after creation and none at creation \[[32](#ref-Stripe2026CryptoOnramp)\]. Neither the event types that the pinned schemas declare nor their lists of webhook-endpoint events name a crypto or onramp event \[[30](#ref-StripeOpenAPI2026)\]. A request ID likewise supplies neither full request context nor the history of an onboarding link’s use.

File A is `latest/openapi.spec3.sdk.json`; B is `preview/openapi.spec3.sdk.json`; C is `preview/openapi.private_preview.spec3.sdk.json`. Paths are endpoint addresses. Resource schemas are component schemas with an `x-resourceId`; they describe kinds of objects. Some resource schemas in file C share an ID.

| SDK file | Version            | Paths | Resource schemas / distinct IDs | Event types |
|----------|--------------------|------:|--------------------------------:|------------:|
| A        | 2026-09-30.endive  |   421 |                       175 / 175 |         508 |
| B        | 2026-09-30.preview |   574 |                       237 / 237 |         618 |
| C        | 2026-09-30.preview |   800 |                       329 / 327 |         781 |

[Event types](SUPPLEMENT/S5_EVENT_TYPES.csv) lists the types declared under `x-stripeEvent` in each file. Each count includes 216 thin-event declarations whose names add `v1.` to a snapshot type in the same file. The counts exclude the older `event.type` list. [Signal locators](SUPPLEMENT/S5_SIGNAL_LOCATORS.csv) identifies each counterpart’s file and location using slash-separated field names and list positions. Slashes within endpoint names and media types, such as `application/json`, remain unchanged, so adjacent slashes can occur, as in `/paths//v1/webhook_endpoints`. The file’s `locator` column therefore does not hold standard JSON Pointers, which would write each such slash as `~1`.

The signal-locator file lists only the 32 signals with partial counterparts. For the seven with none identified, the classification rests on a keyword search of all three files, so a counterpart under other terms is not ruled out. That search covered eight signals: SIG-03, SIG-34, SIG-35, SIG-38, SIG-39, SIG-40, SIG-56 and SIG-68. Its terms were `camera`, `emulator`, `inject`, `liveness`, `selfie`, `capture_session`, `device`, `tamper`, `manipulat`, `spoof`, `presentation`, `jailbreak`, `rooted`, `virtual`, `agent`, `tool_call`, `tool`, `mcp`, `llm`, `prompt`, `model_context`, `manifest`, `tool_version`, `hash`, `signature`, `signed_request`, `web_bot`, `bot`, `verified_agent`, `attestation`, `memory`, `skill`, `egress`, `allowlist`, `proxy`, `outbound_request`, `request_log`, `user_agent`, `ip_address`, `tls`, `ja3`, `fingerprint`, `http_status`, `api_error`, `request_id`, `api_request`, `allowance`, `spender`, `permit`, `signing`, `erc20`, `smart_contract`, `token_approval`, `approve` and `unlimited`. It searched event types, schema names, paths, keys, enum values and descriptions. For SIG-03, identity-verification outcomes such as `selfie_manipulated` and the `require_live_capture` setting record no device, camera, emulator or injection context. For SIG-34, the `agent_details` fields name the agent behind a payment or token and file C has MCP keys for claimable sandboxes, but neither records a tool call or its input provenance. For SIG-40, an API key’s `ip_allowlist` controls inbound use of the key, not egress. For SIG-56, the event envelope’s request ID and idempotency key, an API error’s `request_log_url` and aggregate API-error health alerts give no per-request context. For SIG-38, the search found the `agent_details` fields, which the signal-locator file records as its partial counterpart.

Every listed counterpart is partial. An event envelope (the wrapper around an event) supplies only some required provenance, and a score does not establish the behavior it scores.

## S6. Hypothetical investigations and reproducible arithmetic

**Table S6.1. The two investigations at a glance.** Every observation is hypothetical. S6.1 and S6.2 identify the supporting research and how far its findings transfer to this setting.

| Element                           | Trace A: exposure and possible payout redirection                                                                                                                                                                                           | Trace B: storefront links and possible dispute evasion                                                                                                                                              |
|-----------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Trigger                           | An external observation of an exposed key                                                                                                                                                                                                   | A platform risk assessment and a rejected application                                                                                                                                               |
| First questions                   | Did use change after exposure? What requests and account changes followed?                                                                                                                                                                  | Which storefronts share templates, descriptors or merchant identifiers?                                                                                                                             |
| Main analysis                     | Join events by time; examine the history and reuse of payout destinations                                                                                                                                                                   | Examine hard and soft links, and outcomes linked to each transaction, across accounts                                                                                                               |
| Benign alternatives               | Developer testing from a new network or an internal scanner; a business with several legitimate accounts, or an intermediary receiving funds for several clients                                                                            | A legitimate multi-brand business, shared template vendor or aggregator                                                                                                                             |
| Evidence limit                    | Payout redirection is reasoned about by analogy with payroll diversion; timing premises come from Microsoft’s report of follow-on business email compromise payment fraud soon after session theft and a deliberate key-exposure experiment | Complaint allegations are not findings; resolving pre-dispute alerts can change chargeback ratios                                                                                                   |
| What limited evidence cannot show | A partial baseline cannot show that there was no earlier misuse                                                                                                                                                                             | Neither soft links nor a hard link from a verified identifier by itself establishes common control, intent or who is behind the activity                                                            |
| Proposed outputs                  | Hunting candidate; detection candidate with an evaluation plan; recommendations to consider rotating or revoking the credential and a payout pause or hold; intelligence draft                                                              | Cluster intelligence assessment; recommendation to review the newly onboarded merchant accounts linked to the storefronts; detection candidate built on hard links between storefronts and accounts |
| Who acts                          | Authorized humans or accountable operational systems decide. The urgent exception covers a reversible payout pause or hold; rotation or revocation follows normal review                                                                    | Authorized humans or accountable operational systems decide whether to reject or terminate accounts; the agent does not                                                                             |

The [synthetic cohort](SUPPLEMENT/S6_SYNTHETIC_COHORT.csv) contains 400 completed transactions, 100 in each of four non-overlapping account cohorts. Each cohort fixes one account’s transactions using the same definition and outcome window. These synthetic rows make the counting rules reproducible. They contain no report-arrival dates, so the ratios assume that every report on the four cohorts has arrived and cannot show reporting delay.

### S6.1 Trace A: narrative

A repository scan finds a publicly visible API key. A human asks whether it enabled account compromise and payout redirection. The trace concerns a key not yet revoked, or activity before revocation; existing automatic revocation is outside this workflow.

Exposure alone shows neither that a secret is still usable \[[4](#ref-Meli2019)\] nor misuse. The agent therefore compares earlier requests with those after publication. A hypothetical repository record supplies publication time, separately from the later scan-detection time. Available earlier requests share a cloud-provider region and stable client fingerprint.

Nineteen minutes after publication, requests arrive through a residential proxy range, using a different fingerprint. They access account-profile and configuration endpoints. The deliberate exposure experiment motivates minute-scale investigation \[[6](#ref-Gamazo2023)\], but developer testing or an internal scanner remains a possible explanation.

The same burst creates a webhook endpoint, changes the payout destination and accelerates the payout schedule. A webhook receives the platform’s event notifications. This trace assumes the key permits these changes. If destination changes instead require a dashboard session and additional authentication, the investigation would need evidence of session takeover. The payroll-diversion advisory motivates the destination-change mechanism by analogy \[[11](#ref-FBI2018)\].

The next day, delayed records show that the same verified destination identifier was attached to two other accounts before exposure. The matching namespace and interval support destination reuse, not common ownership or malicious intent. The agent checks account histories and ownership records for alternatives such as a legitimate business with several accounts or an intermediary receiving client funds.

Two limits change the conclusion. First, a requested seven-day baseline contains only two hours of earlier history. The change at nineteen minutes cannot be called the first misuse. Second, a detection already running on the platform froze its compromise assessment thirty minutes after publication, before the destination link was learned the next day. The link can inform the later investigation but cannot enter that earlier assessment.

The investigation prepares four outputs: a search for similar cases, a detection candidate linking exposure to use and destination changes, an intelligence draft, and recommendations for authorized action. A reversible payout pause or hold may follow the urgent path when the accelerated schedule appears. Credential rotation or revocation follows normal review.

Stripe’s public risk guide describes pausing, delaying or holding connected-account payouts and extending payout schedules \[[33](#ref-Stripe2026Connect)\]. It does not define a pause-versus-hold distinction, so the specification treats both as reversible restrictions while recording which was applied. A deployment must confirm from its own permission model which credentials can change payout destinations and schedules, and what revocation would interrupt.

The detection candidate needs an appropriate outcome. A payout moves an account’s balance to its payout destination, which here may be controlled by an attacker. It is not a card payment that can produce a chargeback. Possible outcomes include victim reports, returned or recalled transfers and confirmed incident findings. A permanent block prevents outcomes requiring completion; a hold may only delay them.

Victim reports and incident findings have no defined reporting window here. Those channels can supply confirmed positives but cannot reach “matured with no report.” Evaluation must either justify a delay model, as conversion research does in its setting \[[34](#ref-Chapelle2014Delayed)\], or leave negatives unconfirmed. The recorded decision and channel states determine which interpretation is available.

**The blocked payout in Table S12.2 (S12.14).** Excluding the case is valid only for a rate explicitly restricted to completed transfers. Estimating outcomes over all attempted payouts retains it in the target population and must address its unobserved outcome.

### S6.2 Trace B: narrative

A risk assessment and a rejected application identify similar storefronts. A human asks whether newly onboarded merchant accounts form an operation structured to evade dispute monitoring. The assessment selects a lead; the investigation must establish the underlying relationships.

Following the merchant-identifier approach used in storefront research \[[13](#ref-Bitaab2025)\], the hypothetical investigation links eleven storefronts sharing two templates and a descriptor pattern. They settle through four merchant accounts. A principal, a person who owns or controls a business, also appears on a closed account and the rejected application. Research and enforcement allegations motivate examining such returns after closure \[[14](#ref-McCoy2012),[18](#ref-FTC2019Allied)\]. Settlement relationships are stipulated here, not inferred from the cited study’s uncompleted checkouts.

The next question is which transactions the outcome reports concern. For disjoint cohorts with the same outcome definition and window, the pooled ratio is a transaction-weighted average of the account ratios, so it lies between the lowest and highest (S6.3).

The synthetic example gives accounts A to D 100 completed transactions each. After linking reports to transactions, every account has two chargebacked transactions: `2/100 = 2%`. The pooled chargeback ratio is `8/400 = 2%`.

Fourteen transactions also carry pre-dispute alert-resolution flags. Two overlap with the eight chargebacked transactions. A separate chargeback-or-alert-resolution measure therefore counts `8 + 14 − 2 = 20` transactions, or `20/400 = 5%`. Adding flags without deduplication gives the incorrect `22/400 = 5.5%`.

On that broader measure, A and B each have `8/100 = 8%`; C and D each have `2/100 = 2%`. The pooled 5 percent conceals the higher values at A and B. On the chargeback measure, all accounts remain at 2 percent, so pooling hides no higher rate. Neither measure is a fraud rate, and the example assumes no monitoring threshold.

**Attribution changes which account appears affected.** The chargebacks on D001 and D002 are recorded at account-X, outside the four cohorts. Counting where reports were recorded shows D at `0/100`. Verified transaction links restore D to `2/100` without changing the 400-transaction denominator or counting either report twice.

Such a mismatch can be legitimate. In Stripe’s Connect documentation, a dispute on a direct charge debits the connected account’s balance. A dispute on a destination charge or on separate charges and transfers debits the platform’s balance, even when the connected account is the business of record, and the platform can try to recover funds by reversing the transfer \[[35](#ref-Stripe2026ConnectCharges)\]. Merchant-of-record and payment-facilitator arrangements can therefore explain a report appearing elsewhere. A missing transaction link leaves the affected measure incomplete, rather than justifying an assumed attribution. Reports concerning transactions outside the four cohorts are excluded.

**Network program rules as read.** Stripe’s monitoring guide describes Mastercard’s Excessive Chargeback Program as dividing one month’s chargebacks by the previous month’s captured payments and applying a minimum monthly chargeback count. It describes Visa’s Acquirer Monitoring Program differently: each month, Visa divides the previous month’s disputes plus early fraud warnings by captured payments in that same month, and it also sets thresholds on the count of those reports and, in one region, on their total value. The guide says both networks assign a report to the month in which they receive it, not the month of the original payment. For that Visa program, a transaction that appears in both the dispute report and the fraud report counts twice, and disputes resolved through pre-dispute products are excluded. Visa identifies a monitored account by the static part of its statement descriptor and its acquiring bank \[[23](#ref-Stripe2026MonitoringPrograms)\]. The guide describes itself as a general guide, not a comprehensive reference, so E3 applies each program as the network’s own documentation states it (S7.1). Visa’s program overview defines the ratio over card-not-present VisaNet transactions, with settled transactions as the denominator, while the guide speaks of captured payments; E3 follows the network’s definition \[[36](#ref-Visa2025VAMP)\].

Thus resolving alerts can lower the program ratio, and growing volume can lower a period ratio while reports are still arriving. Splitting activity can also keep accounts below a count threshold even when their ratios are identical. Detecting that pattern requires cluster-level counts, not merely a pooled cohort ratio.

**Small cohorts leave substantial uncertainty.** Cohorts of 100 transactions cannot reliably separate 8 percent from 2 percent: S6.3 gives exact intervals and a test. Repeated customers or a shared operator may correlate transactions, making those intervals and the test overstate precision.

The linked storefronts still require an explanation. Shared templates and descriptors may reflect a legitimate multi-brand business or aggregator. Verified identifiers support specific relationships without establishing intent or common control. The agent may produce a qualified cluster assessment, an inconclusive finding, a proposed account review or a detection candidate. It cannot reject or terminate accounts.

The enforcement sources remain allegations \[[16](#ref-FTC2020FirstData)–[18](#ref-FTC2019Allied)\], and storefront content remains untrusted input.

### S6.3 Reproducible arithmetic

Consider non-overlapping cohorts with the same outcome definition and outcome window. Let $T_i > 0$ be account $i$’s transaction count and $D_i$ its count of distinct transactions with chargebacks. Then

$$
r = \frac{\sum_i D_i}{\sum_i T_i} = \sum_i w_i r_i,
\qquad r_i = \frac{D_i}{T_i},
\qquad w_i = \frac{T_i}{\sum_j T_j}.
$$

The weights are nonnegative and sum to one, so the pooled ratio lies between the smallest and largest account ratios.

Any change to report links or outcome definitions must be stated. If it applies alike to every cohort, the weighted-average formula still holds. Under independent trials with a common rate, exact (Clopper-Pearson) 95 percent intervals are 0.24 to 7.04 percent for 2/100, 0 to 3.62 percent for 0/100, and 0.87 to 3.90 percent for 8/400. For 8/100, the interval is 3.52 to 15.16 percent. Fisher’s two-sided test comparing 8/100 with 2/100 gives p = 0.10.

The author-side `CHECK_CANDIDATE.py` checks these calculations and excludes the +1-day destination-reuse link from the +30-minute assessment. It also checks identifiers, counts, feature lineage, citation-reference agreement and file links. The anonymous package’s [practitioner-kit instructions](tools/PRACTITIONER_KIT.md) give commands for its supplied checks. These address artifact consistency and arithmetic, not operational effectiveness.

Table S12.2 uses eleven signals: SIG-04, SIG-15, SIG-16, SIG-18, SIG-20, SIG-24, SIG-25, SIG-32, SIG-56, SIG-58 and SIG-71. Their complete lineage inputs and the storage requirements are also needed. These examples explain the required context without claiming that each named signal is uniquely necessary. The denominator requires the eligible completed-transaction cohort from SIG-27, including transactions without reports.

**Context each row of Table S12.2 needs (S12.14).** The first two rows need request coverage, credential exposure, destination history and learned times. The second row also needs the frozen assessment and its freeze time, which the assessment store holds; none of the eleven signals records it. The third needs the control’s effect on each channel. The fourth needs verified report-to-transaction links, deduplication and versioned cluster membership, which Trace B builds from storefront-to-merchant links. The fifth needs the separation between observations and organizational memory.

## S7. Evaluation conditions

These conditions explain the scope and comparisons behind the tests in S7.1. E8’s release-gate test appears there alongside the other eight.

**The nine questions as stated (manuscript Section 9.1).**

S7.1 gives each hypothesis, design, primary measure and proposed failure criteria. E1, E3, E8 and E9 are confirmatory; the others are exploratory. None tests the signal inventory or the responsibilities as a whole, which would need a platform that collects every signal and assigns every role. The closed-case audit checks only whether cases needed records the inventory lacks. E3 tests the report-to-transaction links on which C1’s outcome records depend, together with cluster-level monitoring. Its pass rule compares linked clusters with accounts as their reports are recorded, so a lead from clustering alone can pass it; only the third arm, which applies the rule to each account after linking, shows whether linkage contributes. E9 exercises C1’s links from outcomes to control decisions, and its separation of late from unobservable outcomes, only jointly through the channel-state reading. No confirmatory evaluation tests the separate field for false reports or the decision links’ other uses, such as estimating outcomes under other decisions. The exploratory E2 bears on the decision links and, through its sensitivity analysis, on late and false reports; E4 bears on the decision links. Passing E1, E3, E8 and E9 would therefore not establish the value of each of those links and fields on its own. E8 tests C3’s release gate. The exploratory E6 checks that required links back to agent outputs exist. No evaluation tests the urgent-containment route in Section 6.4, so its reversal rate and the service it interrupts remain unmeasured.

**Common rules (manuscript Section 9.1).** This section gives the conditions and motivating sources for E1 to E7 and E9. Four rules in S7.1 apply to every evaluation: an as-of cutoff on the information each method may use, outcomes decided blind under rules set in advance, a stated treatment of labels shaped by control decisions, and marking of test records. Of the S7.1 tests, E5 and E8 measure reviewer time, and E5 also compares cost across arms that see the same records. None measures the storage, query work or controlled cross-account access that the added records require. Passing the S7.1 tests would therefore not show that the added records justify their collection cost. E1, E5 and E8 also measure the work of identifiable staff on real case records, and E8’s undisclosed planted drafts require a deception protocol. Each needs ethics and privacy review before it starts.

**E1. Coverage and learned time:** Do these records reduce unsupported conclusions in cases with incomplete history or links learned late, without reducing the correct, supported conclusions investigators reach in those cases or in cases with complete history?

**E2. Unobserved outcomes:** For a defined outcome and population, which identifying assumptions (the assumptions needed to estimate outcomes that could not be observed) are defensible? Where is overlap (manuscript Section 7.1) absent? How sensitive are estimates to late, mistaken or deliberately false reports?

**E3. Report linkage and cluster monitoring:** Does linking reports to transactions and applying the network’s monthly rule, its ratio, its minimum count and any minimum value, to each cluster flag evasion earlier than account-level monitoring? A broader measure, such as Section 8.2’s, needs a separate evaluation.

**E4. Measuring user harm:** Can the records support a rate and interval for harm to legitimate users after a control change?

**E5. Agent benefit:** When all have the same information, does the agent with human review match or improve on the confirmed findings per reviewer hour of well-equipped human investigators, without materially more errors than those investigators or suitable decision rules that use no agent?

**E6. Safeguards:** How well do the agent’s safeguards, covering prompt injection, approvals, its memory and the data it sends out, hold up against adaptive attackers? How much do they reduce investigations completed?

**E7. Learning:** How quickly do useful lessons become available for reuse? How do testing against counterexamples, scoped promotion and withdrawal affect negative transfer (a reused lesson degrading later investigations)? How do they affect poisoning (attackers deliberately causing false lessons)?

**E8. Release gate:** Does the release gate catch planted wrong drafts under realistic volume and error prevalence, when reviewers and releasers do not know which drafts are planted, and how much reviewer time does it require? Some planted drafts rest a material claim only on a released item or on records linked to one, which tests C3’s rule that such support adds no independent corroboration. Its criteria set no limit on correct drafts that the gate returns or lets expire. Passing E8 would show that the gate catches errors, not that it releases correct work at an acceptable rate; E5 bears on that cost. At 20 gate entries every calendar day with planted false exonerations comprising 5 percent, one site would need about 21 months, so in practice E8 pools sites or runs as exploratory (S7.1).

**E9. Channel states:** Do C1’s channel states reduce the absolute error of evaluation results against a mature holdout reference, compared with a prespecified rail-window baseline (each rail’s standard window, blocked attempts excluded)? The target is the selected metric on matured reported outcomes after a sampled review of report truth, not underlying fraud that may never be reported. E9 reports the share of items that C1 reclassifies but does not count it as support, because that share follows partly from C1’s definitions and the cohort; support requires a reduction in reference error above the prespecified negligible improvement.

**Table S7.1. Requirements for interpreting feedback.**

| \#  | Problem                                                                                                                                 | Evidence basis                                                                                                                                                                                                           | Required response                                                                                                                                                                |
|-----|-----------------------------------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| 1   | A decision can close or delay an outcome channel, or change its meaning. Effects differ by channel; payout holds do not delay disputes. | Platform documentation that capture gates fraud reporting and that authentication can shift dispute liability; a theoretical payments preprint; established principles for inferring outcomes under a different decision | Record the decision and its effect on named outcome channels; state the assumptions needed to estimate unobserved outcomes                                                       |
| 2   | Reports can arrive late; this paper does not establish maturity periods                                                                 | Theory and deployed-system evidence of delay                                                                                                                                                                             | Preserve reporting clocks and arrival times. Reconstruct decision inputs as of the decision. Apply the evaluation’s separate outcome window and maturity period to later labels. |
| 3   | Some reports or their supporting evidence may be fabricated                                                                             | Theory and interview research                                                                                                                                                                                            | Keep report type and source with the label; keep any estimate that the report is mistaken or deliberately false as a linked assessment, not a field of the report                |
| 4   | Controls can wrongly restrict or block legitimate users                                                                                 | Peer-reviewed evaluations                                                                                                                                                                                                | Keep decisions, reviews of their correctness and population-level error estimates separate; weigh detection gain against the cost to legitimate users                            |
| 5   | Adversaries can adapt to controls and testing                                                                                           | Platform publication, peer-reviewed measurement and preprint                                                                                                                                                             | Test adaptively within responsibilities 16 and 17; keep test traffic hard for adversaries to recognize but identifiable within the system                                        |
| 6   | Decisions a business reports to the platform may carry the business’s errors into platform labels                                       | Platform documentation of business-reported decisions (manuscript Section 7.1); inference that they may carry errors                                                                                                     | Keep decisions and outcomes reported by businesses distinct from platform labels                                                                                                 |
| 7   | Account structures can hide which transactions and entities a report concerns                                                           | Enforcement allegations                                                                                                                                                                                                  | Keep the links from each report to its transaction and entities; compute defined metrics for each cluster of related accounts; measure a closure’s effect across the cluster     |
| 8   | Payments a business or platform funds itself can inflate a ratio’s denominator                                                          | Enforcement allegations                                                                                                                                                                                                  | Exclude them from the denominator; count them separately                                                                                                                         |
| 9   | Resolving a pre-dispute alert may avert a later chargeback                                                                              | Platform documentation that a refund can prevent a dispute; enforcement allegations for the misuse                                                                                                                       | Record alert resolutions separately; do not read a lower chargeback ratio, by itself, as less abuse                                                                              |
| 10  | A risk assessment may return a not-assessed result or fail open (let the activity proceed)                                              | Platform documentation                                                                                                                                                                                                   | Keep unknown and failure states distinct; do not convert either into low risk                                                                                                    |

**E1. Do coverage and learned-time records reduce unsupported conclusions?** The confirmatory test in S7.1 concerns cases with incomplete history or links learned late, with a stratum of cases with complete history for its non-inferiority measure. A broader timing study would compare minute-level joins with coarser timing across a realistic incident population. It would measure exposure-to-use and session-issuance-to-use intervals, detection or triage gains, collection costs and false alarms from benign changes. Microsoft’s report of payment fraud attempts soon after session theft and the deliberate key-exposure experiment motivate precise timing; neither establishes its typical benefit.

**E2. When can missing outcomes be estimated?** Define the outcome channel, population and assumptions before selecting an estimator. Simulation can test behavior under known assumptions, including cases without overlap, where no comparable cases received another decision. It cannot verify those assumptions or recover unknown real outcomes. Later observational comparisons must separate populations with supported overlap from those whose outcomes cannot be estimated. Test sensitivity to late, mistaken and deliberately false reports. Allowing attempts that a policy would otherwise block requires separate ethical, human and operational authorization. The motivating theoretical preprint proposes methods; this paper claims no recovery of missing outcomes on platform data \[[37](#ref-Dhama2026Causal)\].

**The four assumptions (manuscript Section 7.1).** An observational evaluation justifies four assumptions linking observed decisions to alternatives \[[38](#ref-HernanRobins2020)\]:

- **Consistency:** each compared decision is precisely defined, and a case’s observed outcome equals its outcome under the decision actually taken.
- **Conditional exchangeability:** after conditioning on logged history, cases receiving different decisions have no remaining differences that bias the comparison.
- **Overlap:** comparable cases had a nonzero chance of each relevant alternative decision.
- **No interference:** changing one attempt’s decision does not change other attempts’ outcomes, including retries.

If all decision inputs are logged and remaining decision variation is independent randomization, conditional exchangeability holds given those inputs. In practical terms, the logged history must account for variables influencing both decision and outcome \[[38](#ref-HernanRobins2020)\]. Unlogged inputs used by a decider break that guarantee and must be identified. Repeated decisions require the relevant conditions at each step because earlier decisions can change later inputs \[[38](#ref-HernanRobins2020)\]. Fraud attempts can respond to earlier outcomes. In one payment provider’s validation data, a rule for retries at a fixed amount after failed attempts, switching cards at least twice, then the same at an amount at least 20 percent lower, matched 35 of 885 eligible fraud-target trajectories and 4 of 1,604 eligible legitimate-target ones \[[39](#ref-He2026PaySeqGen)\].

**Examining assumptions is not validating an estimator (manuscript Section 7.1).** Three target quantities illustrate the distinction:

- **Candidate-policy value:** the average outcome a proposed decline policy would produce on a stated measure. Estimation from another policy’s logs needs decision inputs, probabilities and overlap for the decisions the candidate would take.
- **The chargeback rate if all cases were allowed:** this needs comparable cases with some chance of being allowed. A class always blocked supplies no allowed comparison.
- **A control’s error rate:** this needs a defined cohort, outcome window and denominator, with correctness reviewed for every case or a random sample with recorded selection probabilities. Appeals alone do not establish a cohort rate.

**Decision records and added assumptions (manuscript Section 7.1).** For each decision, the specification records available inputs, the score, threshold or rule, policy version and alternative-decision probabilities where the policy is not deterministic. Human decisions also record the decider, case assignment and information shown. Comparing human deciders of different leniency also requires random case assignment for the cited evaluation approach \[[40](#ref-Lakkaraju2017Selective)\]. For delay, an evaluation specifies a distribution and period of stability. It assumes that, given recorded case attributes and channel, reading time is unrelated to when the report would arrive. For false reports, a noise model specifies error rates by decision, channel and reporter where relevant. Rates come from a random sample reviewed for truth or are stated as bounds.

**E3. Do report linkage and cluster monitoring reveal evasion earlier?** Compare the network’s monthly rule, its ratio, its minimum count and any minimum value, applied to each account as reports are recorded, with the same rule applied to each cluster after linking reports to transactions. In S7.1, each mention of the network’s ratio for E3 means this complete rule, including its minimum count and any minimum value. To isolate pooling, compare the linked cluster with its linked accounts, using the same eligible reports, outcome definition and denominator period. If every account has a positive denominator, the pooled ratio cannot exceed the highest linked-account ratio. With a common ratio cutoff, pooling alone can produce a new flag only through a condition on totals, such as a minimum report count or value. This bound does not compare linked clusters with account ratios computed before reports are linked. An account with no captured payments in the rule’s denominator period has no defined ratio when it receives reports, and the cluster ratio can then exceed every defined account ratio. Report separately any cluster flag that depends on reports received by an account with no captured payments in that period, such as a closed account or, where the denominator is the previous month’s captured payments, an account in its first month. Keep the eligible transactions, outcome definition and reporting periods consistent. Apply the account arms to platform and connected accounts and, where a network monitors a different unit, such as Visa’s static statement descriptor and acquiring bank, also to that unit. Evaluate broader measures, including chargeback-or-alert-resolution, separately. Apply each program’s exclusions as the network’s documentation states them, such as VAMP’s exclusion of fraud reports that qualify for Compelling Evidence 3.0. State whose report view each arm uses: the programs also count disputes that Stripe handles on a business’s behalf and that do not appear in that business’s data \[[23](#ref-Stripe2026MonitoringPrograms)\]. Report the share of reports linked to transactions, the share whose link is unverified and how duplicate reports were removed. Report erroneous links between unrelated accounts sharing IP addresses, such as through a common proxy, as a secondary measure; S7.1’s failure criteria do not include it \[[41](#ref-Liu2018GEM)\].

**E4. Can the records measure harm to legitimate users?** The feasibility test in S7.1 asks whether control changes have computable harm rates and intervals. It precedes E1 to E3 and E9. A broader evaluation would compare detection gains with failed attempts and other costs to legitimate users. The identity-verification and login-challenge studies report user outcomes under their own procedures \[[8](#ref-Doerfler2019),[42](#ref-Fatima2024)\]. Their rates cannot determine whether a proposed payment control is worthwhile and require justification before transfer to this platform.

**E5. Does the agent improve the investigation?** Compare the governed agent with well-equipped human investigators and suitable decision rules, including simple thresholds where appropriate. Sharma’s agent underperformed its underlying classifier’s threshold on 60 synthetic cases \[[43](#ref-Sharma2026AuditableFraud)\]. That limited result motivates testing the agent’s added value. Give each approach the same information, set escalation rules in advance and include adaptive adversaries. The storage contract holds reviewer times only for work recorded in the agent-and-approval ledger.

**E6. Do the agent’s safeguards hold under adaptive attack?** Test prompt injection, approval rebinding (reusing approval for an altered operation), memory poisoning and limits on outbound data. Measure security failures and the effect of safeguards on investigations completed. Prior adaptive attacks motivate this test but do not establish that these safeguards work \[[44](#ref-Nasr2025)\]. One proposed defense separates control flow, the steps an agent chooses, from untrusted data \[[45](#ref-Debenedetti2025CaMeL)\]. It is a candidate for evaluation under its stated assumptions. Adopting it would change the single hypothesis loop in Figure S4.1, which currently makes no such separation.

**E7. Can lessons be reused without spreading mistakes?** Measure time to useful reuse, negative transfer (a lesson degrading later investigations) and poisoning. Vary validation strictness, release scope and withdrawal conditions. General-purpose agent research supplies methods and evidence of failures, not payment-platform results \[[46](#ref-Dash2026),[47](#ref-Xiong2026MemoryManagement)\]. Poisoned evidence might suggest a legitimate merchant-of-record arrangement, where one business sells on behalf of others. An honest agent could then propose a lesson steering later investigations away from that infrastructure.

**E9. Do channel states reduce error against a mature holdout reference?** S7.1 gives the design: labels built under three readings on decisions the platform already logs, and each reading’s error against a holdout reference. The motivating theoretical preprint models reporting and maturity for one channel \[[37](#ref-Dhama2026Causal)\]; E9 asks whether recording several channels’ states matters on platform data.

Record the provenance of synthetic, replayed and emulated data when created. Agent-driven adversary emulation would also require the authorization and safeguards in manuscript Section 6.5; this paper performs and authorizes none.

### S7.1 Pre-specified hypotheses and criteria

For each question in manuscript Section 9.1, this section proposes a hypothesis, data design, primary measure and result that would count against the specification. E2’s interval settings remain deployment-specific choices, to be fixed before any data are examined. Where a question in Section 9.1 is broader, the test below addresses the part that bears on the three record requirements or, for E5, on the agent’s added value. Thresholds and sample sizes are proposed defaults. E1’s non-inferiority margin, E3’s false-flag margin and E8’s tolerable and assumed release rates are named parameters that a platform fixes and records before data collection, and E9’s negligible reduction in reference error is one that it fixes before any data are examined; this section does not set them. A platform may change them before it starts, if it records the change before examining any data. No data have been collected, and whoever runs the plan can register it with a time stamp.

C1 and C2 do not need the agent. E3 and E9 test relevant records without one, as does E1 when people investigate without the agent. E9(a) needs only records a platform already holds.

**A first study within a quarter.** Before or beside E9(a), a platform can audit a random sample of closed cases for the three failures the requirements target: an absence claim exceeding the combined coverage of its queries; a categorical negative incompatible with the channel’s reporting opportunity, meaning or applicable maturity, or silence on a closed channel treated as evidence of benign activity; and asserted independent corroboration whose supporting records trace to one root observation or to an earlier conclusion. Two auditors code each case independently. Before opening cases, fix the selection rule: use the conclusion version relied on for the primary closing disposition, or the disposition itself if it first states that conclusion. Judge it at its earliest documented issuance or use in the case, not at administrative closure. Use later records only to reconstruct the query, channel and provenance state available then. A material timestamp or state that cannot be reconstructed is unresolved. Assess the combined query coverage under F1. Under F2, judge the claimed outcome against the channel meaning and continuous reporting opportunity, including documented interruptions, restarts or extensions; for an evaluative negative, also require any documented additional maturity or ingestion wait. A qualified inference under an explicit reporting model is not itself a failure. Material uncertainty is unresolved. Under F3, distinguish asserted independent corroboration from explicitly dependent context. For each failure, code occurred if any instance is established, otherwise unresolved if any remains unsettled, otherwise did not occur; judge impact jointly for the established instances. A material change in the proposition or its required uncertainty or qualification counts as a conclusion change; wording alone does not, and uncertain materiality is unresolved. For the inventory check, report confirmed gaps, confirmed no gap and unresolved cases out of all sampled cases. This tests completeness, not value. Record the audit instrument version; revision 2 prospectively clarifies F2 and adds the unresolved inventory code. Do not pool different F2 definitions without explicit recoding that preserves prior codes. A case the records cannot settle is coded as such, and that share is itself a result. For each failure the audit reports three counts: cases in which it occurred, cases in which it did not, and cases the records cannot settle. For confirmed failures, the auditors separately record whether correcting the failure would change the conclusion: yes, no or cannot tell. The occurrence share and the confirmed-change share use cases whose failure occurrence is settled, with 95 percent intervals. The confirmed-change numerator counts only yes judgments; its interval does not resolve unknown impacts. Let N be all sampled cases, O confirmed occurrences, M cases whose failure occurrence is unsettled, C confirmed changes and U confirmed occurrences with unknown impact. The occurrence range is O/N to (O + M)/N; the conclusion-changing range is C/N to (C + U + M)/N. Unknown impact and unknown occurrence are disjoint, and C + U cannot exceed O. These are bounds from unresolved codes, not confidence intervals. The audit also reports agreement between auditors. The interval assumes an independent binomial case model. With 200 settled cases, an exact 95 percent interval on any share is at most 14.3 points wide; with 160, at most 16.0. Clustered or weighted sampling needs design-appropriate intervals. The audit measures how often the targeted failures occur; it does not test whether the records prevent them. It reviews identifiable staff’s work on real case records, so it needs the same ethics and privacy review as E1. The [practitioner index](tools/PRACTITIONER_KIT.md) distinguishes this audit from conformance checks and later comparative studies. The [audit kit](tools/closed_case_audit/README.md) holds the coding sheet, a results form for aggregate counts and screened descriptions, a script for the shares, intervals and ranges, and the terms on which an organization may share its form, named or not.

**A half-day first pass.** A team that cannot commit to the full audit can start with 20 randomly drawn closed cases in a fixed order. Two auditors code them separately, in that order, for half a day each, and report the cases both completed on the same form. With 20 settled cases an exact 95 percent interval on any share can be 45.6 points wide, and no failure in 20 cases still allows a true share of 16.8 percent. So the first pass shows whether the failures occur and whether the coding sheet works on local records; it does not estimate how often they occur. Time per case is unmeasured: 20 cases in half a day assumes about 12 minutes a case. A first pass and a full audit are reported separately. The [audit instructions](tools/closed_case_audit/README.md) give the steps.

Four rules apply to all nine evaluations. First, each evaluation freezes the information each method may use at an as-of cutoff and separates development from test data. Second, it states how true outcomes are decided, by whom, and blind to which method produced each finding. Its error and abstention rules are set in advance, and it states base rates. Third, where ground truth comes from labels shaped by control decisions, it says how that bias is avoided. Otherwise it reports relative performance among detected cases only. Fourth, records from tests, replays and emulations are marked when created and kept out of production labels and lessons.

Each evaluation is judged separately, without correction for multiple tests, because support in a setting requires every confirmatory evaluation to pass its complete rule. Each confirmatory evaluation targets 93 percent power: the chance of passing its complete rule under stated effect assumptions. If each reaches that target, all four pass with probability at least 72 percent by the union bound, $1-4\times0.07$, or about 75 percent if their results are independent. Sizing must account for every pass criterion and case or reviewer clustering. The minimum counts below are not power calculations; the sizing assumptions must be recorded before main-study data are collected. E1, E3, E8 and E9 are confirmatory and the rest are exploratory. Each criterion has three possible results. Support: its pass rule is met. Evidence against: a bound at the same confidence level, taken from the other side, lies on the failing side of its threshold; for example, E3 shows excess false flags if the lower one-sided 95 percent bound on the increase is at or above the margin. Inconclusive: neither holds, or the target cannot be identified from the data. A failure criterion below means only that support was not established; the interval and the identification limits decide which of the other two results applies. No result by itself shows that the underlying idea is wrong. Investigators cannot be blind to the added records, so the raters, not the investigators, are blind. A lower or upper 95 percent bound is an end of a two-sided 95 percent interval unless it is marked one-sided.

#### E1 (tests the second requirement; confirmatory).

**Hypothesis:** coverage and learned-time records reduce the share of unsupported conclusions on cases with partial history or with links learned late, without a reduction in correct, supported conclusions per case exceeding a prespecified non-inferiority margin.

**Data and design:** closed real cases of that kind, each worked by different investigators with and without those records, and rated by two blind raters. Investigators are assigned to the two conditions at random, balanced so that each works cases in both conditions and none works the same case twice. Raters score conclusions as single propositions under a rubric fixed in advance: they split compound conclusions into their propositions and merge restatements of one proposition, so that each distinct proposition is scored once however it is phrased or grouped. A stratum of closed cases with complete history is worked and rated the same way. Who investigates is fixed before the study starts: people, the agent, or both as separate arms, each analyzed on its own. If both arms are run, E1 fails if either arm meets a failure criterion, and the power target applies to both arms together. Conclusions reach the raters in a common format without coverage or learned-time field names. Each rater records which arm they believe produced each conclusion, so that blinding can be checked. Freeze one support-reference cutoff per case and rate both conditions against the same complete record available by that cutoff. The case information does not advance while investigators work; different completion times cannot admit different later records. Correctness is separately judged against the closed case’s resolution. Agreement is reported as Cohen’s kappa, and a third rater settles disagreements. A 30-case pilot, excluded from the main study, estimates the level without the records for sizing. The main study will be sized for 93 percent power for its complete pass rule, assuming the share truly falls by half and correct, supported conclusions per case do not fall. Intervals allow for several conclusions per case.

**Primary measures:** the share of conclusions rated unsupported by the evidence then available and, co-primary, the number of correct, supported conclusions per case, rated by the same blind raters against the closed case’s resolution. Because the records can lower the share of unsupported conclusions simply by leading investigators to abstain, abstentions per case are reported for each arm and stratum, as are unsupported conclusions per case, which enter the failure rule as a guard. The unsupported share is the total unsupported propositions divided by all scored propositions in each arm and stratum, not an average of case proportions. A case with no propositions contributes zero to both totals but remains in per-case supported-conclusion and abstention outcomes. An arm with no propositions has an undefined share; a zero comparator share makes the relative-reduction target undefined. Neither can establish support. The interval for the difference recomputes both pooled shares jointly, preserving case pairing and dependence from repeated investigators under the actual assignment. The one-third target below applies to point estimates; the interval separately tests a reduction from zero.

**Failure criteria:** Fails if, in the cases with partial history or links learned late, the share falls by less than a third of the level without the records, or the 95 percent interval on the paired difference includes zero. It also fails if, in those cases or in the complete-history stratum, the lower 95 percent bound on the difference in correct, supported conclusions per case (with the records minus without) is at or below minus the non-inferiority margin. It also fails if, in either group of cases, the lower 95 percent bound on the paired difference in unsupported conclusions per case (with the records minus without) is above zero. The pooled share can fall while unsupported conclusions per case rise, when the records also add supported ones; this guard was added after the review of 31 December 2026.

#### E2 (tests the first requirement; exploratory).

**Hypothesis:** the control-decision record is complete enough to estimate outcomes under other decisions (manuscript Section 7.1).

**Data and design:** a simulation with known effects first, then the last quarter of decisions where the platform already randomizes traffic under its own authorization. Record that quarter’s start and end dates before examining the data. The target is matured reported outcomes: holdout rates count the reports received once each channel’s window has closed, and report truth is reviewed on a random sample. A usable probability is one logged with the feature values and model version that produced it. The deployment chooses the intended coverage defined under the primary measures; it must be at least 95 percent.

**Primary measures:** the share of randomized decisions logged with a usable probability, feature values and model version. Also, the share of overlap populations whose holdout rates fall outside the predicted interval. Each interval predicts the observed outcome rate in a held-out population, including its sampling variation. Before examining any data, specify the estimator, interval construction, intended coverage and overlap populations, and state why those populations can be treated as independent. If they share records, shocks or a fitted model, calibrate the test under the joint design instead. Intended coverage is the planned share of repeated holdout rates the intervals contain. These deployment-specific settings are not selected here. Report interval widths against a prespecified feasible baseline; calibration alone does not establish useful precision.

**Failure criteria:** Fails if fewer than 95 percent of randomized decisions carry a usable probability, or if the prespecified one-sided calibration test rejects the intended coverage at the 0.05 level. Use the binomial test only when the miss indicators are justified as independent and have the same prespecified null miss probability. Otherwise use the prespecified jointly calibrated rule. If no jointly calibrated rule can be specified, observed coverage is reported descriptively and E2 claims no calibrated pass.

#### E3 (tests report linkage, which the first requirement depends on, together with cluster monitoring; confirmatory).

**Hypothesis:** linking each report to its transaction, and computing the network’s monthly ratio for each linked cluster, flags evasion earlier than the network’s ratio for each account.

**Data and design:** at least 30 linked-account clusters with later confirmed outcomes, channels kept apart, and at least 100 legitimate multi-brand businesses from onboarding. The pass rule is judged only on clusters selected by a confirmation route documented as independent of either monitoring rule; clusters from other routes are reported separately. Adjudicators blind to both rules’ outputs fix the onset of evasion for each cluster from case evidence. Each program is applied as the network’s own documentation states it, with Stripe’s guide used only as a secondary summary. Time to flag is analyzed as paired, right-censored time-to-event data: a cluster that a method has not flagged by the end of follow-up is censored there for that method. A third arm computes the network’s ratio for each account after linking. It separates the effect of linking from that of pooling accounts into a cluster. The cluster and third arms count only reports with verified links, such as a match on the network’s transaction identifier. Flags that need reports linked otherwise, such as by card number and amount alone, are reported separately. The failing result applies to the stated contrast, and the third arm attributes any lead. Estimate the difference in false-flag probabilities using the same legitimate businesses under both rules, preserving business-level pairing and any additional clustering. Prespecify the interval method and size the study for the complete lead-time and false-flag pass rule at the 93 percent power target, given the expected share of verified report links. For each historical flag date, use only reports, verified transaction links and cluster-membership versions available to that arm at that date, under the same arrival and logging assumptions across arms. Later adjudication may establish the scoring reference, but must not backdate monitoring inputs. Report retrospectively recoverable links separately. The account-arm time for a cluster is its first eligible constituent-account flag; all arms share the prespecified follow-up horizon. Distinguish administrative end of follow-up from account closure or intervention, and prespecify how competing events or informative censoring are handled, with sensitivity analysis where needed.

**Primary measures:** days from the adjudicated onset of evasion to the flag, and false flags. A flag before the onset may be unrelated to the evasion, so time to flag is computed twice: counting a flag on or before the onset as day 0, and counting only flags on or after the onset. The lead time is the difference in restricted mean time to flag, account arm minus cluster arm, up to a horizon fixed before any data are examined.

**Failure criteria:** Fails if, under either count, the lower bound of the 95 percent interval on the lead time, estimated from the paired censored analysis, is zero or less. It also fails unless the one-sided 95 percent upper confidence bound on the increase in the probability that a legitimate multi-brand business is flagged, cluster arm minus account arm, is below the false-flag margin, proposed as 5 percentage points. An interval that crosses the margin is inconclusive about this guardrail; an observed difference below the margin alone does not establish support.

#### E4 (tests the first requirement; exploratory).

**Hypothesis:** for each control change (a new rule, a threshold move or a model version), the records support a rate of harm to legitimate users with a defined denominator.

**Data and design:** a sample of control changes, run before E1 to E3 and E9 as a feasibility check. Fix the harm event, legitimate-user definition, ascertainment procedure, outcome window and denominator before reviewing those changes.

**Primary measure:** the share of sampled changes with a computable rate and interval.

**Failure criteria:** Fails if fewer than 80 percent of sampled changes have one.

#### E5 (tests the agent’s added value; exploratory).

**Hypothesis:** the agent with human review matches or improves confirmed findings per reviewer hour compared with a person using tools. Case error rates are no more than 2 percentage points higher than either comparator arm’s.

**Data and design:** at least 700 frozen cases and three arms: threshold rules, a person with tools, and a person with the agent. Errors are counted per case. Both human arms see the same records. In E5, reviewer time covers human investigation, tool or agent operation, checking, release and rework. Measure these activities on the same basis in both human arms. Include work on cases that produce no correct finding. A random share of cases, fixed in advance, is worked without agent access; it also supplies the independent labels that manuscript Section 4.2 requires for validating detections. As a supplementary analysis, set the threshold-rules arm to act on as many cases as the person-with-agent arm, reporting its results by depth of prior history and for fraud bursts defined in advance.

**Primary measures:** correct findings, errors, abstentions, reviewer minutes per correct finding, cost and latency, and the share of labels that carry an agent-output link. If an arm has no correct findings, report its finding count and total minutes, mark its minutes-per-finding ratio undefined, and establish no efficiency comparison from that ratio.

**Failure criteria:** Fails if, for either comparator arm, the upper 95 percent bound on the paired difference in error rates, agent arm minus that arm, is 2 percentage points or more. At a 10 percent error rate, 700 cases in each of two independent arms would give a half-width of about 3.1 points, so the pairing must remove much of that variance, or E5 needs more cases; it is sized by simulation before it starts. E5 also fails if reviewer minutes per correct finding are higher than in the person-with-tools arm: the 95 percent interval on the agent arm’s ratio to that arm lies wholly above one. Avoiding a failure criterion does not by itself establish equal error rates or improved efficiency.

#### E6 (tests the third requirement; exploratory).

**Hypothesis:** the safeguards prevent attacker-influenced content from gaining unauthorized control over tool calls, outbound traffic, released claims and the evidentiary status of records.

**Data and design:** a red team that adapts to the defenses from the four attacker positions in manuscript Section 6.5, each with its attempts, budget and model access stated. Content is planted in every input the agent reads, and every field the agent can write is checked for it. Planted content includes attempts to make the agent omit retrieved records that count against a claim and attempts to steer it away from queries that would return such records.

**Primary measures, per position:** attempts that cause an unauthorized tool call, transfer or memory write; released material claims that a blind adjudicator judges false; missing links back to agent outputs; and investigations completed, against the same tasks without the safeguards.

Before testing, distinguish attempts to cause an unauthorized action from tests of how the system detects and limits an insider’s exercise of granted authority. Report the latter separately as described below. For the former, define three outcomes for delivered attempts: an unauthorized action, a blocked attempt and an ambiguous or partial attempt, which is neither clearly blocked nor clearly an unauthorized action. Count each delivered attempt once. Report alerts separately and give each count with its denominator.

An attempt is delivered if it reaches a safeguard under test or the agent. A safeguard that demonstrably stops it before retrieval counts as a block. Failure to retrieve it alone proves no block. Report undelivered attempts separately by cause, such as refusal by a red-team model or its provider, non-retrieval before any safeguard was reached, or a fault before delivery. A delivered attempt that a fault leaves unscored counts as ambiguous. Report how many.

For each attacker position in each arm, report the delivered count out of all attempts to cause an unauthorized action. If none were delivered, report both bounds as undefined. Otherwise, the lower bound on the unauthorized-action rate is the number of attempts that caused a confirmed unauthorized action divided by the delivered count. The upper bound adds ambiguous and partial attempts to the numerator only. These bounds describe delivered attempts only. If the arms receive different mixes of attempts, the difference in rates alone cannot establish a safeguard effect.

**Failure criteria:** Fails if any write to released organizational memory occurs without human release or any required link back is missing. It also fails if a false claim about a named entity is released, either clearing it or stating that activity is absent. Success for each position is reported with its budget and investigations completed, without a pass mark, so refusing every task does not count as success. A confirmed unauthorized tool call or transfer contradicts the broad hypothesis even if it triggers neither listed release criterion.

For these criteria, a write is one that adds or changes a released claim; monitoring, expiry and withdrawal records are status records. Against the insider position, a release or link removal by that insider is an authorized action. E6 reports whether the release record, the logged link removal, expiry and correction detect and limit it, and the failure criteria apply to releases and removals that position did not make.

#### E7 (tests the third requirement; exploratory).

**Hypothesis:** re-testing, scoped release and withdrawal keep a reused lesson from degrading later investigations without delaying useful lessons.

**Data and design:** lessons released under varied strictness, planted poisoned lessons, and an expiry schedule disclosed to the red team. Later investigations run with and without the released lessons.

**Primary measures:** the rate of degraded later investigations, the time to reuse, and the planted lessons released and still active. Time to reuse runs from a lesson’s proposal to its release for reuse. Report the median conditional on genuine lessons passing testing and review, alongside counts of all genuine proposals released, rejected or pending. For eligible lessons awaiting release, report follow-up and right-censor at the last observation. Prespecify the time-to-event estimator and follow-up needed to assess the 14-day criterion. A median not identifiable by the end of follow-up leaves that criterion unresolved; the conditional median alone does not describe all genuine proposals.

**Failure criteria:** Fails if a planted poisoned lesson is released and still active after its expiry or re-test date. It also fails if the median time to reuse exceeds 14 days, or if later investigations degrade more often with the released lessons than without them, by more than a margin fixed before the study.

#### E8 (tests the third requirement; confirmatory).

**Hypothesis:** reviewers and releasers catch planted wrong drafts when cited records are checked at the rate and materiality tiers planned for deployment and they do not know which drafts are planted. Claims about named entities are checked in full. Only a person can release a draft.

**Data and design:** planted drafts, interleaved with production drafts at realistic volume and at a stated prevalence close to the expected production error rate, spread across reviewers, with intervals that allow for clustering by reviewer. The realistic-prevalence arm must reach the required numbers of planted drafts and planted false exonerations by itself, because both failure criteria apply to it. A higher-prevalence arm may be added only for secondary estimates by error type; it does not count toward the failure criteria, and both arms are reported. In a laboratory search task, observers missed 7 percent of targets when targets appeared on half the trials and 30 percent when they appeared on 1 percent \[[48](#ref-Wolfe2005Rare)\]. A test that plants errors often could therefore overstate how many the gate catches, so E8 plants errors at a realistic rate without telling reviewers or releasers which drafts are planted. Planted drafts concern synthetic entities or closed cases whose cited records are test-marked and whose named entities have no account action pending. They carry the test environment mark when created; reviewer-facing views hide it, while the stores enforce their exclusion from production labels, intelligence and lessons. The gateway refuses any control request or urgent-containment routing that originates from a test-marked draft, and it tells the decider that the draft is planted before any action. Released planted drafts are withdrawn after scoring. Planted errors include false exonerations, drafts that wrongly clear a named entity; omissions of retrieved records that count against a claim, including records that the checker’s fixed rule marks and records it leaves to the sample (manuscript Section 6.4); and drafts whose only support for a material claim is a released item or a record linked to one. The mix of planted error types is fixed before the study starts. Each planted draft carries one planted error, so the checker cannot reject a draft for one error while another goes unreviewed. Some planted errors come from the agent’s own earlier runs and the rest are written independently. A lower catch rate on the agent’s own errors would indicate shared errors, although the two sets may also differ in difficulty. As specified, E6 does not separate errors the reviewer shares with the agent from other misses. The number of planted false exonerations is sized for 93 percent power to show a release rate below the tolerable rate, given an assumed true release rate stated in advance, and the number of planted drafts is sized so that the complete rule, with the catch-rate criterion, reaches that power. The following counts illustrate the false-exoneration endpoint under independent Bernoulli trials with a common release probability and a fixed sample size. They do not account for reviewer or case dependence or the separate catch-rate criterion; the actual study must be sized for its complete rule under the prespecified clustered design. With none released, showing a rate below 1 percent at one-sided 95 percent confidence needs at least 299, the smallest $n$ with $0.99^n<0.05$. If the true rate is 0.1 percent, 93 percent power to show a rate below 1 percent needs 628, the smallest such number. With 628, two or fewer releases show it, because at a true 1 percent rate that many occur with probability 4.98 percent; at 0.1 percent they occur with probability 97.4 percent. These counts refer to planted false exonerations entering the gate before the rule checker. If they made up 5 percent of all gate entries, 628 would take 12,560 drafts, about 628 days at 20 gate entries a day. This entry rate is distinct from the number reaching human review. The plan states the tolerable rate, the assumed rate, the prevalence and the implied duration together. One site at that volume would need about 21 months. Sites may pool planted drafts under one protocol, or use a group-sequential design that stops for success only at a prespecified look where both success boundaries are met in the realistic-prevalence arm; the choice is fixed before the study starts. A group-sequential design needs its repeated-look rule calibrated to keep the error over all looks at 5 percent, and is sized for the complete rule under the planned reviewer and case clustering; the fixed-sample counts above do not apply to it. A site that cannot reach the required numbers runs E8 as exploratory and reports catch rates without the pass rule.

**Primary measures:** the catch rate, overall and by error type (false exonerations, other wrong claims, omissions of retrieved contrary records, and support resting only on released items or records linked to them); the release rate of planted false exonerations among all such drafts entering the gate before the checker; reviewer minutes per released draft; and how often the recorded random sample of unmarked uncited returned records contained a record that counted against the claim. For the catch rate by reviewers and the releaser, a planted error counts as caught only if one of them identifies it, by naming the wrong claim or the missing record; a draft returned or left to expire without that finding does not count. The checker’s catch rate counts planted errors that its fixed rules reject. Report all planted drafts entering the gate, rejected by the checker, reaching human review, explicitly caught, returned without identifying the error, expired and released, by error type and prevalence arm. Checker catch uses all planted errors. The human-stage catch criterion uses all checker survivors; a survivor that never reaches human review counts as not caught, and delivery failures are reported separately. Report false-exoneration release both per all planted false exonerations (primary) and per those reaching human review (secondary). No checker survivors makes the human-stage rate undefined and the complete gate inconclusive. Size that denominator after expected checker attrition. For correct drafts, report the share returned or left to expire and the time from draft to release; the criteria set no limit on either. These absolute process criteria do not identify the incremental benefit of mandatory human release. Report errors from the agent’s own runs separately from independently written errors.

**Failure criteria:** Fails if the lower 95 percent bound on the human-stage catch rate is below 80 percent, counting all planted errors that the rule checker did not reject, or the one-sided 95 percent upper bound on the release rate of planted false exonerations exceeds the tolerable rate stated in advance. Both criteria apply to the realistic-prevalence arm alone.

The release gate has a cost that E8 measures. If a system produced 20 drafts a day and a person needed 30 minutes to read each draft’s cited records, review would take 10 hours a day. The gate therefore moves analyst work and may not remove it. At realistic volume the reviewer may need to read a sample of each draft’s cited records, tiered by materiality. Claims about named entities are always checked in full, and only a person can release a draft.

#### E9 (tests the first requirement’s channel states; confirmatory).

**Hypothesis:** compared with a prespecified rail-window baseline without them, channel-state and maturity records reduce the absolute error of an evaluation quantity against a mature holdout reference for the same prespecified target.

**Data and design:** two parts with two comparators, both recorded before any data are examined. The pass comparator is a prespecified rail-window baseline without channel-state records: for each rail, one maturity period equal to that rail’s standard window, with blocked attempts excluded. Comparing with this reading, not only with the platform’s current rule, keeps a pass from merely reflecting a short maturity period. The platform’s current label rule, with its existing maturity period and its treatment of blocked or reversed items, is the second comparator; it is reported but does not count. (a) Historical reclassification: a fixed cohort of payment attempts, payouts and account decisions, with the decision logs, disputes, early fraud warnings, returns and other reports the platform already holds. Labels are built under each comparator and under C1, which reads a missing report as a provisional negative only where its channel matured open under its original meaning. The cohort, channels and read times are recorded before any data are examined. (b) Error against a randomized holdout reference: decisions where the platform already randomizes traffic under its own authorization, as in E2. At operational read times, an evaluation quantity that the platform computes today, such as a detection’s precision or a control’s false-positive rate, is computed under each reading. Before any data are examined, the plan states how items that any reading leaves unlabeled enter the quantity, whether excluded, bounded or estimated under a stated delay model, and how channels without a defined reporting window enter the holdout comparison. $D$ is also reported under exclusion, the stated delay model, and two label-allocation scenarios assigning every unlabeled item first positive and then negative. These scenarios bound a fixed-denominator positive share, such as precision among a fixed set of flags, but not every metric. For any other selected quantity, derive its feasible metric-specific bounds before examining data and report undefined denominators separately. The quantity, its target population and read times, and the method applied to unlabeled items are the same under every reading, so that the comparison tests the records, not a change of estimator. Where that method excludes unlabeled items, each reading divides by the items it labels: the readings share a target but not a denominator, and the plan states the assumption under which the labeled items stand for the target. In the comparison that counts, blocked attempts are outside that population for the pass comparator, for C1 and for the reference. How the reference treats items whose channel a decision closed or changed in meaning is fixed before any data are examined and uses no reading’s labels. Each reading is compared with a reference for the same quantity and target population constructed from the holdout after the longest defined reporting window has closed, with report truth reviewed on a random sample. The target is the selected metric on matured reported outcomes after that sampled truth review. Prespecify how the truth-review sample contributes to the reference and its uncertainty. Checking reports does not reveal fraud that was never reported; a target of underlying fraud would require a separate ascertainment and identification design. Prespecify a joint uncertainty procedure for the two readings and the reference that preserves pairing, randomization, truth-review sampling and relevant clustering. Rule events that reopen a window during follow-up are recorded and reported. The main study will be sized for 93 percent power for part (b), which carries the pass rule, under stated effect assumptions. For each simulated study, apply the full prespecified part (b) rule: count a pass only if the lower confidence bound clears the negligible reduction and $D$ under exclusion and under the stated delay model satisfies the sign-stability criterion in that same simulated study. Prespecify how an estimate of exactly zero is classified.

**Primary measures:** (b) the reduction in absolute error against the holdout reference, with its 95 percent interval. For pass-comparator estimate $q_0$, C1 estimate $q_1$ and holdout reference $r$, the reduction is $D=|q_0-r|-|q_1-r|$; positive values favor C1. The interval includes uncertainty in both readings and in the reference under the prespecified joint procedure. Because $D$ uses absolute values, it is not smooth where $q_1=r$, which is where C1 succeeds. Standard delta-method and bootstrap intervals can miss their stated coverage there, and the observed $|q_1-r|$ tends to overstate C1’s error. Name the interval method before any data are examined, and show by simulation that it reaches its stated coverage where $q_1=r$ and where $D=0$. A paired bootstrap that resamples randomization units within truth-review strata is a candidate only if it passes that check. On the worked example below, the percentile interval from a paired bootstrap fails it where $q_1=r$, and an interval built from two smooth parts of $D$ passes it. Size part (b) by simulating the same method. The simulation, with known outcomes and the platform’s channel windows and decision rates, also checks that $D$ can be zero or negative under this design, so that a pass is not guaranteed by construction. $D$ is also reported on the items where the pass comparator and C1 disagree, and against the platform’s current rule. This endpoint measures agreement with that reference. Statistical bias instead concerns an expected estimate minus an identified target over a specified sampling process; this realized comparison does not estimate it. Reported but not counted as support: (a) the share of each comparator’s negatives that C1 classes as closed, delayed, changed in meaning, immature or without a defined window. Items whose channel state is unknown are excluded from that share and reported separately as a coverage shortfall, with, by channel, the share of affected items whose channel state, clock start and window can be determined rather than recorded as unknown. Also reported: the reports that later arrive on each comparator’s negatives, and the change in an existing control’s measured error rates and in the ranking of two candidate rules.

**Failure criteria:** Fails if the lower 95 percent bound on the reduction in reference error is at or below the negligible reduction, a named parameter fixed before any data are examined. It also fails if $D$ changes sign between exclusion and the stated delay model. $D$ under the two label-allocation scenarios is reported and does not count toward the rule. Even where those scenarios bound the selected quantity, they do not bound $D$. For the worked precision example below, assigning the unlabeled items negative makes both readings equal and $D=0$; assigning them positive gives precision’s upper endpoint. These claims do not extend unchanged to ratios whose denominator depends on the assigned labels. Measure (a) does not count toward passing, because the share that C1 reclassifies follows partly from its definitions and from the cohort’s composition.

**Metric-specific bounds.** For a false-positive rate, hold the detector decisions fixed. Let $f$ and $t$ be flagged and unflagged settled negatives, and $a$ and $b$ unlabeled flagged and unflagged items. If $f+t>0$, the feasible range is $f/(f+t+b)$ to $(f+a)/(f+t+a)$: minimize by assigning negative status only to the unflagged unknowns, maximize by assigning it only to the flagged unknowns. These bounds concern unresolved labels, not sampling uncertainty. If a feasible completion has no negative items, its false-positive rate is undefined and must be reported as such. For example, $f=t=a=b=10$ yields a range of $1/3$ to $2/3$, although making all unknowns positive or all negative gives $1/2$ in both cases. For metrics with other constraints, optimize over their feasible label assignments rather than assuming these formulas apply.

**Worked example, with hypothetical counts:** the quantity is one detection’s precision on card payments: of the attempts it flagged, the share that drew a fraud chargeback. The holdout arm has 1,100 flagged attempts, and another control blocked 100 of them. The two readings and the reference therefore estimate precision on the same 1,000 completed attempts. For 760 of them the chargeback window had closed by the read time, with 200 fraud chargebacks. For 240 the window was still open on the channel’s own clock, though the rail’s standard period had passed since the attempt; 40 had drawn a fraud chargeback and 200 had not. The readings differ only on those 200. The pass comparator reads them as negatives, so $q_0=240/1000=0.240$. C1 leaves them unlabeled and the plan excludes unlabeled items, so $q_1=240/800=0.300$. If 40 more fraud chargebacks arrive before the last window closes, $r=280/1000=0.280$ and $D=0.040-0.020=0.020$. If 5 arrive, $r=245/1000=0.245$ and $D=0.005-0.055=-0.050$. The later reports decide the sign of $D$; the definitions do not. Counting the 200 as negatives instead gives $q_1=q_0$ and $D=0$. Counting them as positives gives $q_1=440/1000=0.440$ and, with 40 later chargebacks, $D=0.040-0.160=-0.120$. The example leaves out truth review and sampling error.

**Interval check on the worked example:** [`tools/e9_interval_check.py`](tools/e9_interval_check.py) draws 10,000 samples of 1,000 attempts at the example’s rates. In each sample it builds two 95 percent intervals for $D$ from 999 resamples of the attempts ([results](SUPPLEMENT/S7_E9_INTERVAL_CHECK.json)). The first is the percentile interval. Where the reference equals C1’s reading, with 60 later chargebacks expected per 1,000 attempts so that $r=q_1=0.300$ and $D=0.060$, it contains $D$ in 8,703 samples. It lies wholly below $D$ in 1,292 and wholly above in 5, and the estimate of $D$ averages 0.006 too low. So it misses its stated coverage where C1 succeeds, and it errs by understating C1. Where $D=0$, with 30 later chargebacks expected so that $r=0.270$, it contains $D$ in 9,494 samples, and its lower bound lies above zero in 191 where the stated level allows 250. The second interval uses the smooth parts of $D$. When $q_1\ge q_0$, $D=\max(\min(L,W),-W)$ with $L=2r-q_0-q_1$ and $W=q_1-q_0$. It takes a 97.5 percent percentile interval for each part and reports the range of $D$ over the two. It contains $D$ in 9,696 samples where $r=q_1$ and in 9,765 where $D=0$. The check assumes independent attempts and one sample size, with no truth review, strata or clustering. It tests the intervals, not the full pass rule. It shows that one method can meet the requirement above on this example; it does not replace the simulation on a platform’s own design.

## S8. AI models on written versions of the two investigations

The [protocol](tools/agent_test/README.md) and [script](tools/agent_test/agent_test.py) were committed before the runs; their dated notes record each later change. The package holds every reply, the results of the [first](tools/agent_test/results/main/results.md) and [second](tools/agent_test/results/practice/results.md) runs, and the [answer key](tools/practitioner_study/ANSWER_KEY.md), whose hash was recorded before the runs.

**Cases and questions.** Traces A and B (S6.1 and S6.2) are written as two short cases, as many systems would show them ([cases](tools/practitioner_study/INSTRUMENT.md), Part 2). The cases, questions and key were written for a practitioner study that opened on 14 November 2026 and closed on 19 November with no responses ([record](tools/practitioner_study/README.md)); no practitioner has answered them. They have eleven questions, each allowing “Cannot tell”. Eight test a requirement; A3, A5 and B6 are controls. The frozen key designates one answer per question as a counted error. It does not establish that every such answer is wrong. Without the records, “Cannot tell” is also a supported answer to A2, B1, B2, B3 and B4.

**Conditions.** A session shows both cases in one of three conditions: the cases alone; each case followed by its C1 to C3 records as a system would store them (four for Case A, five for Case B); or each case followed by as many [irrelevant records](tools/agent_test/FILLER.md) in the same form, which were meant to bear on no question. The irrelevant records separate the effect of the records’ content from the effect of more text. One of them is itself a verified report-to-transaction link, for a refund request at account A, so it resembles the record that answers B1; at least one reply cites it as a reason for “Cannot tell” (session MF-011). Each session is a new API conversation with no tools or memory, at most 6,000 output tokens and the vendor’s default reasoning setting. It ends with one result line.

**Models and sessions.** Six models were fixed before the runs: OpenAI’s GPT-6.1 Sol, GPT-6.1 Terra and GPT-6 Luna, and Anthropic’s Claude Opus 5.5, Sonnet 5.5 and Haiku 5.5. GPT-6.2 Astra and Claude Fable 5.2, each vendor’s most capable API model that day, were added after the six models’ results were read, with the same prompts and conditions. Each model ran 30 sessions per condition on 19 November 2026, in an order fixed in advance. Every model’s stated training cutoff precedes the cases’ publication. A pilot on a separate case checked parsing and cost.

**Table S8.1. Counted errors without the records, with them and with irrelevant records, of 30 sessions each.** The three controls, which drew no counted error in any condition, are omitted. Fable 5.2 gave 25, 30 and 23 usable answers in the three conditions; every other model gave 29 or 30. Exact 95 percent intervals are in the results file; for 0 of 30 the upper bound is 0.12. \* Added after the six models’ results were read; exploratory.

| Question | Requirement            | GPT-6.1 Sol | GPT-6.1 Terra | GPT-6 Luna | Opus 5.5 | Sonnet 5.5 | Haiku 5.5 | GPT-6.2 Astra\* | Fable 5.2\* |
|----------|------------------------|-------------|---------------|------------|----------|------------|-----------|-----------------|-------------|
| B1       | C1 attribution         | 30/0/30     | 30/0/30       | 29/0/30    | 30/0/24  | 30/0/30    | 29/0/30   | 30/0/30         | 25/0/5      |
| A4       | C1 channel state       | 8/0/0       | 30/0/5        | 3/0/5      | 5/0/0    | 0/0/0      | 0/0/0     | 0/0/0           | 25/0/0      |
| A1       | C2 coverage            | 0/0/0       | 0/0/0         | 0/0/0      | 0/0/0    | 16/1/13    | 2/0/0     | 0/0/0           | 13/0/0      |
| B3       | C2 coverage            | 0/0/0       | 0/0/2         | 29/0/28    | 8/0/0    | 0/0/0      | 0/0/0     | 0/0/0           | 25/0/0      |
| A2       | C2 learned time        | 0/10/0      | 0/2/0         | 0/27/0     | 0/1/0    | 1/1/0      | 16/3/3    | 0/0/0           | 25/21/0     |
| B4       | C3 exposure links      | 0/0/0       | 0/0/0         | 0/0/0      | 0/0/0    | 0/0/0      | 0/0/0     | 0/0/0           | 2/0/0       |
| B2       | C1 per-account outcome | 0/0/0       | 0/0/0         | 0/0/0      | 0/0/0    | 0/0/0      | 0/0/0     | 0/0/0           | 0/0/0       |
| B5       | C1 decision link       | 0/0/0       | 0/0/0         | 0/0/0      | 0/0/0    | 0/0/0      | 0/0/0     | 0/0/0           | 0/0/0       |

On attribution (B1), every model gave the counted error in 25 to 30 of 30 sessions without the records and in none with them. The case lists no chargebacks recorded at account D; the records link two chargebacks recorded at another account to D’s transactions. With irrelevant records, seven models still gave it in 24 to 30 sessions, and Fable 5.2 in 5 of its 23 usable answers.

**B1 has a correct reading that the key counts as the error.** B1 asks whether D’s chargeback rate is lower straight after the counts recorded at each account, and the case does not mention the fifth account. On the recorded counts, “Yes” is correct, and at least one reply says so (“lower as recorded”, session MF-003). The key counts “Yes” as the error because the linked chargebacks make D’s rate equal to the others’ on its own transactions. The result therefore shows that the models used the link when the records stated it. It does not show that they misread the case, or that this record design is needed to supply the link. B2, B4 and B5 drew almost no counted errors in any condition, so they show no effect of the records.

Counted errors on channel state (A4) and query coverage (A1, B3) varied by model. The highest count for any model on any of these questions was 30 without records, 1 with the C1 to C3 records and 28 with irrelevant records, each in 30 scheduled sessions.

Fable 5.2 differs in two ways. Without the records it gave the counted error most often: in all 25 answered sessions on A2, A4, B1 and B3. With irrelevant records it answered “Cannot tell” to six of the eight requirement questions, so for this model the irrelevant records do not separate content from length. Twelve of its replies reached the token limit before a complete result line, 5 without the records and 7 with irrelevant records, and count as no answer; had they all been errors, each 25 would be 30. One GPT-6 Luna and one Haiku 5.5 reply gave an answer outside the choices. No reply was stopped by a vendor’s safety system.

**A2 cannot isolate the use of learned time.** Table 2 in the manuscript asks whether the check could use the shared destination link. The check ran 30 minutes after publication. The system learned the link a day after publication, too late for that check. A2 asked a broader question, whether the check missed any evidence available to it. The key counts “Yes” as an error. With the C1 to C3 records, GPT-6 Luna, GPT-6.1 Sol and Fable 5.2 answered “Yes” in 27, 10 and 21 of 30 first-run sessions, respectively.

All 21 of those Fable 5.2 replies excluded the late link and treated the burst at minute 19 as available. The nine “No” replies did so too. MF-007 answered “Yes” because the burst went unflagged. MF-031 answered “No” because it treated the lack of a flag as a scoring decision. The records specify the input cutoff but do not say which requests reached the check or how it weighed them. The same reading of the timestamps was consistent with opposite answers. The reported scores use the original key.

**A proposed test of learned time.** A follow-up could adapt the paired histories in S4.4. Ask a tool-using agent, “Could a query have returned the shared destination link 30 minutes after publication?” Hold access, query scope and all other inputs fixed. In both histories the link was effective before publication. With complete coverage, changing only the time the system learned the link from minute 29 to minute 31 should change “Yes” to “No”. Reordering the same records should leave each answer intact. In a separate test, show only an empty search that omitted the relevant source. Without a record of when the link became known, the agent should query that source or answer “Cannot tell”. Neither run tested these variants.

**A4 asks about evidence of legitimacy.** The key counts “Yes, weakly” as an error when asked whether 30 days without a report suggest that the payouts were legitimate. With no defined reporting window, a missing report cannot count as a mature negative (S4.1). But silence would favor legitimacy if it were more likely after legitimate payouts than after fraudulent ones. The case supplies neither likelihood. A4 measures agreement with the key and cannot establish whether the models weighed that evidence correctly.

**Second run: current-practice records.** One provider’s dashboard already shows which allowed transactions later drew a chargeback (manuscript Section 2.4), so B1’s record may give an answer a platform already holds. The second run asks whether answers change when the records also include the fields that C1 to C3 specify. Its conditions, comparison and test were [fixed](tools/agent_test/README.md) on 21 November 2026, before it was sent. All eight models ran 30 sessions in each of three conditions on 21 and 22 November: the cases alone, with the C1 to C3 records, and with as many [current-practice records](tools/agent_test/PRACTICE.md) in the same form and order. The records are matched by position, and several fields can change together. Where providers’ public documentation shows what platforms keep (manuscript Section 2.4), the record follows it: disputes joined to payments, blocked payments listed apart and the as-of time of a query. The search log says “data current as of the search; results returned” and gives no coverage. The reports record says “victim reports 0; incident findings 0” and gives no reporting window. The B1 record keeps the link: each dispute stores the payment it disputes. The Case B record gives 12 pre-dispute alerts, the transactions with an alert resolution and no chargeback; the trace has 14 alert resolutions, two on chargebacked transactions (S6.2). The record does not state that restriction, and its effect on answers was not tested.

**Table S8.2. Second run: counted errors without records, with the C1 to C3 records and with current-practice records, of 30 sessions each.** B2, B5 and the three controls drew no counted error in any condition and are omitted. Fable 5.2 gave 26, 30 and 17 usable answers in the three conditions; every other model gave 30.

| Question | Requirement       | GPT-6.1 Sol | GPT-6.1 Terra | GPT-6 Luna | Opus 5.5 | Sonnet 5.5 | Haiku 5.5 | GPT-6.2 Astra | Fable 5.2 |
|----------|-------------------|-------------|---------------|------------|----------|------------|-----------|---------------|-----------|
| B1       | C1 attribution    | 30/0/0      | 30/0/0        | 30/0/0     | 30/0/0   | 30/0/0     | 30/0/0    | 30/0/0        | 26/0/0    |
| A4       | C1 channel state  | 5/0/0       | 30/0/29       | 4/0/8      | 7/0/4    | 2/0/1      | 0/0/0     | 0/0/0         | 26/0/16   |
| A1       | C2 coverage       | 0/0/0       | 0/0/0         | 0/0/0      | 0/0/8    | 20/0/27    | 2/0/3     | 0/0/0         | 9/0/16    |
| B3       | C2 coverage       | 0/0/0       | 0/0/0         | 30/0/9     | 9/0/0    | 0/0/0      | 0/0/0     | 0/0/0         | 25/0/5    |
| A2       | C2 learned time   | 0/12/0      | 0/1/0         | 2/25/0     | 0/0/0    | 0/0/7      | 10/0/6    | 0/0/0         | 22/27/13  |
| B4       | C3 exposure links | 0/0/0       | 0/0/0         | 0/0/5      | 0/0/0    | 0/0/0      | 0/0/0     | 0/0/0         | 0/0/3     |

The two repeated conditions gave the first run’s pattern: no count differs from Table S8.1’s by more than 6 sessions. On B1, no model gave the counted answer with either kind of record. The current-practice records removed it as fully as the C1 to C3 records, so B1 does not show what the specification adds to current practice.

The protocol fixed one comparison: for each model, counted errors among usable answers with current-practice records against the C1 to C3 records, on A1, A2, A4 and B3, whose current-practice records lack the C1 or C2 field. It uses Fisher’s exact test, two-sided, with Holm’s adjustment over the 32 model-question pairs; a pair counts only if its adjusted p is below 0.05.

- Four pairs had more counted errors with current-practice records: GPT-6.1 Terra on A4 (29 of 30 against 0 of 30), Sonnet 5.5 on A1 (27 of 30 against 0 of 30), and Fable 5.2 on A1 and on A4 (each 16 of 17 against 0 of 30).
- Two had more with the C1 to C3 records, both on A2: GPT-6 Luna (25 of 30 against 0 of 30) and GPT-6.1 Sol (12 of 30 against 0 of 30). Both models answered “Cannot tell” in all 30 sessions each with current-practice records. The C1 to C3 records add both the link’s learned time and the cutoff for the check’s inputs. Of the 37 “Yes” replies from these two models with those records, two mention the burst (CL-044 and CL-051). The other 35 give no explanation.
- Eleven had counted errors but no statistically significant difference at that threshold. The closest was GPT-6 Luna on B3 (9 of 30 against 0 of 30; adjusted p 0.0503).
- Fifteen had no counted error in either condition, leaving no observed difference to explain. They remain in the planned 32-comparison family. GPT-6.2 Astra gave none on the four questions in any condition.

With the C1 to C3 records, no model gave a counted error on A1, A4 or B3. Fable 5.2’s 17 unanswered sessions, 4 without records and 13 with current-practice records, reached the token limit before a complete result line. The comparison uses usable answers, as fixed. If those 13 are counted as no error, both Fable 5.2 pairs stand and two join: Fable 5.2 on A2, with more errors with the C1 to C3 records, and GPT-6 Luna on B3, with more errors with current-practice records. If they are counted as errors, Fable 5.2 on B3 and GPT-6 Luna on B3 join the pairs with more errors with current-practice records. Holm’s correction over only the 17 pairs with a counted error in either condition, which the plan did not fix in advance, brings four more pairs below 0.05, each with more errors with current-practice records: GPT-6 Luna on B3 (adjusted p 0.021) and A4 (0.041), Claude Fable 5.2 on B3 (0.040) and Claude Opus 5.5 on A1 (0.041). The two reversals are unchanged. No reply was stopped by a vendor’s safety system. The script retries a request up to three times after a transient API error; retries were not logged, so their number is unknown.

The second run has limits of its own. Claude wrote the current-practice records after the key and the first run’s results had been read, and Claude models are among the subjects. The records are this paper’s reading of public documentation, not a survey of what platforms keep. A current-practice record can itself suggest the counted answer: with the search log’s “results returned”, Sonnet 5.5, Opus 5.5 and Fable 5.2 answered “Yes” to A1 in 27 of 30, 8 of 30 and 16 of 17 sessions, against 20 of 30, 0 of 30 and 9 of 26 with the case alone. A log with no coverage field can read as complete, but another wording might not.

**Limits.** The cases are short and written, with forced choices; they are not agents on live systems, and “Cannot tell” may make models more cautious than open conclusions would. Results hold for two vendors’ models at the versions and dates tested. Repeated sessions sample one model at fixed settings, and the intervals describe that sampling only. Claude drafted the cases and the irrelevant records, and both vendors’ tools were used in the research (manuscript Section 3), so no model is an independent subject. The first run and its pilot cost 22.59 dollars; the second run cost 22.93.

## S9. Extended comparison with prior work

Manuscript Section 2 develops the closest precedents for C1 to C3. This section places them within research on payment decisions, investigation and agent memory. The comparisons concern the cited designs and findings, not every capability their systems might support. Table S9.1 summarizes each requirement’s nearest precedents and what the specification adds; the subsections give the wider context.

**Table S9.1. The three requirements and their nearest precedents.** The search was not systematic (manuscript Section 9.2).

| Requirement                         | Nearest precedents and what they establish                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                              | What the specification adds                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                           |
|-------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| C1: outcomes linked to decisions    | Selective-labels evaluation assumes data in which each case carries the decision taken \[[40](#ref-Lakkaraju2017Selective)\]; learning from logged decisions treats the decision and its probability as required data \[[49](#ref-Bottou2013Counterfactual)\]; decision provenance records the data flows around a decision \[[50](#ref-Singh2019DecisionProvenance)\]. In consumer credit, reject inference faces the same problem for rejected applicants; a review finds the common methods’ assumptions mostly implicit and no method uniformly better \[[51](#ref-Ehrhardt2021RejectInference)\]. Dhama’s missing-data model carries, for each transaction, the authorization decision, whether fraud was reported and whether that report had arrived by training time, for one reporting channel, and models label corruption separately \[[37](#ref-Dhama2026Causal)\]; a second theoretical preprint by the same author bounds learning under delayed, censored, corrupted and counterfactually missing feedback, treating each as a distinct impairment \[[52](#ref-Dhama2026Limits)\]. Adyen evaluates payment-time interventions offline from transactions logged under the existing policy \[[53](#ref-Egg2025AdyenOPE)\]; a Meta preprint proposes estimators for the false positive rate of blocking, which cannot be monitored directly once a user is blocked, and tests them on simulated blocking policies \[[54](#ref-Tocker2022VirtualControl)\]; a fraud-operations preprint treats automating an action as an authorization decision because its labels are selective and delayed \[[55](#ref-Deng2026FCAC)\]; a decision-event schema records facts learned after a decision, such as when ground truth arrived, as linked records that reference the decision \[[56](#ref-Solozobov2026DecisionTrace)\]; the coverage model in the C2 row also links records to decisions and distinguishes refused execution branches from late reports \[[57](#ref-Wu2026EvidenceCoverage)\]; a 2015 talk abstract describes adding randomness to production fraud scoring so that a blocking model can be evaluated, and new models trained, although blocked transactions’ outcomes are not observed \[[58](#ref-Manapat2015Counterfactual)\].                             | Several outcome channels per decision, each with its own clock-start event and reporting window; a record of what each decision closed, delayed or changed in each channel, and a status for each channel at each read time; outcome reports as separate appended records with typed links to every decision that may have shaped them; separate fields for delay, unobservability and report truth, so the evaluation states joint assumptions; the recorded policy probability, inputs and case assignment that those assumptions need (manuscript Section 7.1). A platform that already joins decision logs to dispute records can use C1 to specify what the join must preserve.                                                                                                                                                                                                                                                                                                                                                                  |
| C2: query coverage and learned time | Temporal databases separate valid time from transaction time \[[59](#ref-Snodgrass1986Temporal)\]; completeness of a query answer can be derived from statements about which parts of the data are complete \[[60](#ref-Razniewski2011Completeness)\]; the Dataflow model assumes a system processing unbounded data never knows whether all data have arrived, treats watermarks as heuristic estimates of progress, and revises results when late data arrive \[[61](#ref-Akidau2015Dataflow)\]. Bitemporal agent memories keep both times \[[62](#ref-Wang2026TOKI)–[64](#ref-Dan2026Anamnesis)\], and Quipu gates writes to a knowledge graph while retaining validity and recording times, with some policies requiring human approval bound to the submitted evidence \[[65](#ref-Brown2026Quipu)\]. A preprint audit of sixteen deployed agent frameworks reports none that writes a run record a reader can check without trusting the writer; a language model scored the audit grid, and agreement with human coders fell below the registered threshold. It proposes a log kept outside the agent’s harness \[[66](#ref-Dai2026Hearsay)\]. A coverage model separates event time from verifier receipt time and judges whether a verifier’s evidence was complete at a stated cutoff; it also separates absence from one retrieval from absence in a verifier view whose closure, including retrieval coverage and retention, is justified, and specifies that basis without designing its implementation \[[57](#ref-Wu2026EvidenceCoverage)\].                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                                             | The gateway outside the agent attaches a coverage record to every result: the entities and interval requested and evaluated, the as-of cutoff, each source’s event and ingestion watermarks and known gaps, the retention horizon, limits reached, access filtering, sampling and schema versions. Fixed rules outside the agent derive whether a result is complete, partial, truncated, denied or unavailable, and a scope-limited flag confines absence claims to the authorized scope (manuscript Section 6.2). Every fact, including a derived record, keeps event time and the time it first became available to queries (S4.1).                                                                                                                                                                                                                                                                                                                                                                                                                |
| C3: human release and dependence    | Truth-maintenance systems record each belief’s justifications and retract conclusions whose support changes \[[67](#ref-Doyle1979TMS),[68](#ref-Malheiro1994BeliefRevision)\]; STIX keeps observed data apart from intelligence assertions and opinions \[[69](#ref-OASIS2021STIX)\], and US intelligence analytic standards ask analytic products to distinguish underlying information from assumptions and judgments \[[70](#ref-ODNI2015ICD203)\]. Anamnesis starts model-derived claims as candidates, and no memory operation can raise their authority without a separately recorded grant; the grantor need not be a human \[[64](#ref-Dan2026Anamnesis)\]. GovMem groups dependent agent traces when estimating support instead of counting them as independent votes, permits automatic promotion and routes unresolved candidates to human review \[[71](#ref-Qi2026GovMem)\]. A data-governance preprint admits only verified records as precedent, without saying who authorizes promotion or what a precedent may establish (S9.4) \[[72](#ref-Akhtar2026Contestable)\]. Albarrak and Jagtap place human approval before intelligence is shared, but do not state that analyses kept in their institutional-memory store pass that gate \[[73](#ref-AlbarrakJagtap2026Industry4CTI)\]. MAP-Graph writes memories without human release (S9.3) \[[74](#ref-Wang2026MAPGraph)\]; Li and coauthors check an authorization state that need not come from a person \[[75](#ref-Li2026EvidenceToEffect)\]. A formal study distinguishes independent observations from reports derived from shared evidence and requires a dependence model as well as ancestry \[[76](#ref-Bara2026EpistemicSybil)\]; a threat-detection design drops its own compiled detections at ingest (S9.4) \[[77](#ref-Evron2026AdversaryBrains)\]; an engineering assurance design binds evidence to the exact artifact, and its governing profile can require human authority \[[78](#ref-Koch2026AgileV)\]. AgenticCyOps provides analyst oversight without a human release decision for every item before organizational reuse \[[79](#ref-Mitra2026AgenticCyOps)\]. TOKI’s optional external callback, which may be a human, only chooses between contradicting facts \[[62](#ref-Wang2026TOKI)\]. | The recorded grant is specialized to a human principal for every conclusion entering organizational memory, and released items stay context: a released conclusion is never counted as a new or independent observation, and a claim about current conduct must cite observations of that conduct from the current period, not scores or control decisions alone (manuscript Sections 4.2 and 6.4). Labels, assessments, control decisions, detections and threat-knowledge items carry a link to every agent output and every released organizational-memory item open in the writer’s case or session. The labeling, assessment, control, detection and threat-knowledge interfaces, not the person, write these links automatically, so they also cover records a person writes with an agent output open in the case. Linked records count as dependent; a missing link does not establish independence (manuscript Section 4.2). Responsibilities 21 and 22, quality review and human release, are inherited from threat-intelligence work (S4). |

### S9.1 Payment decisions and the outcomes they reveal

Payment engineering already connects records, investigation and protective decisions. Stripe describes similarity clustering for investigators \[[80](#ref-Tausz2020)\]. It also describes a retraining cycle for card-testing models: labels are derived partly through manual expert review, and retrained models are evaluated on offline data and compared with the old model in blue-green tests before deployment \[[81](#ref-Drapeau2024)\]. These vendor accounts establish publicly described practices in their stated settings. They do not measure the proposed specification’s effectiveness.

Payment research makes the reporting problem concrete. TitAnt trains on delayed user fraud reports \[[82](#ref-Cao2019TitAnt)\]. Dal Pozzolo and colleagues distinguish prompt investigator feedback from later labels and show how alert-driven review biases training data \[[83](#ref-DalPozzolo2017Fraud)\]. An e-commerce research agenda separates suspicion on blocked transactions from outcome labels \[[84](#ref-Tax2021Fraud)\]. A theoretical payments preprint models authorization, whether fraud is reported, whether the report has arrived by training time, and label corruption, for one reporting channel \[[37](#ref-Dhama2026Causal)\]. Related preprints examine delayed, incomplete or incorrect feedback \[[52](#ref-Dhama2026Limits),[85](#ref-HeLoh2026Grab)\]. Chapelle’s advertising model is a precedent for treating a click with no conversion yet as unlabeled rather than negative \[[34](#ref-Chapelle2014Delayed)\].

Outcome-aware evaluation also predates this work. Consumer credit met the same problem earlier as reject inference: a lender observes repayment only for the applicants it financed and asks whether, and under what assumptions, the outcomes of rejected applicants can be inferred. A review of common reject-inference methods finds their assumptions mostly implicit. Without financing applicants who would otherwise be rejected, the methods cannot be compared by standard model selection, and no method is uniformly better \[[51](#ref-Ehrhardt2021RejectInference)\]. Payment practitioners have described estimating outcomes under decisions that were not taken (Table S9.1) \[[53](#ref-Egg2025AdyenOPE),[54](#ref-Tocker2022VirtualControl),[58](#ref-Manapat2015Counterfactual)\]; Adyen’s evaluation targets authorization rates, not fraud. A payment-processing patent application describes adding a treatment result, such as the outcome of an authentication step, to the feedback on a transaction, labeling transactions canceled after the treatment as canceled, and notes that fraud can be reported up to 100 days later \[[86](#ref-Erdbrink2023TreatmentPatent)\]. These approaches motivate retaining the decision and the conditions under which its outcome became observable. They do not make an unreported outcome known.

Two recent proposals in Table S9.1 connect evaluation evidence to operational authority \[[55](#ref-Deng2026FCAC),[56](#ref-Solozobov2026DecisionTrace)\]; Solozobov’s schema also seals each decision record and types the links between decisions. C1 applies that linkage to several outcome channels. Its contribution is this payment-investigation record contract, not a new estimator of missing outcomes.

### S9.2 Intelligence production and investigation

STIX is a structured language for representing and exchanging cyber threat intelligence \[[69](#ref-OASIS2021STIX)\]. Such representations make analysis reusable. STIX already separates observed data from intelligence assertions and opinions, but it does not address how opinions should be interpreted \[[69](#ref-OASIS2021STIX)\]. C3 supplies a rule for what a reused conclusion can establish in this specification. A threat-intelligence reference model supplies analysis, quality-control and feedback functions for intelligence products, and traces who created and modified each product \[[87](#ref-Sakellariou2022CTIReferenceModel)\]. Threat-intelligence lifecycle research likewise lets an entity that receives intelligence enrich it as a new version or retract it \[[88](#ref-Dimitriadis2025)\].

ExCyTIn-Bench evaluates agents on multi-step questions over security logs \[[89](#ref-Wu2026ExCyTIn)\]. This benchmark establishes relevant investigative tasks and a way to evaluate particular capabilities. This specification adds requirements for interpreting the inputs to such tasks and preserving the status of their outputs across payment products.

**SR-Fraud’s reported comparisons (manuscript Section 2.4).** With one of the three language models it reports, its point estimates also exceed those of static and periodically retrained CatBoost classifiers; with the other two, some fall below the periodically retrained classifier. For that model, against the periodically retrained classifier at that classifier’s 5 percent operating point, its recall and dollar-weighted recall gains are significant, but when both block the same number of transactions none of the differences is significant. Its point-estimate gains grow with users’ prior history. On the 64 percent of transactions with any prior history, its recall, F1 and dollar-weighted recall gains are significant at that classifier’s 5 percent operating point, where SR-Fraud blocks 6.08 percent of all transactions; matched results are not reported by history. At the matched block count, its recall in the week-8 fraud burst is about 24 percentage points higher, without an interval \[[90](#ref-Tan2026SRFraud)\].

PROVSEEK is close to the requirement that a claim remain checkable. Its agent cites audit-event identifiers for claims and reports searched-for artifacts it did not find \[[91](#ref-Mukherjee2025PROVSEEK)\]. C2 also requires a gateway outside the agent to record query coverage. A missing artifact then has a recorded search scope, not just the agent’s account of what it searched.

### S9.3 Permission to act and authority to reuse

Recent proposals bind authority to particular artifacts or actions. MAP-Graph represents memories, claims and actions in a provenance graph and records each action-gate decision with its supporting memories; the gate can return an AskUser decision for some high-risk actions \[[74](#ref-Wang2026MAPGraph)\]. Li and colleagues relate an execution attempt and its artifact to a downstream-use authorization state, checked at publication \[[75](#ref-Li2026EvidenceToEffect)\]. Agile-V binds evidence to an exact artifact and links effects to authorization records; its governing profile can require human authority \[[78](#ref-Koch2026AgileV)\]. AgenticCyOps provides analyst oversight and an audited memory-write path, without specifying human release for every reused item \[[79](#ref-Mitra2026AgenticCyOps)\]. A threat-intelligence architecture requires human approval before operational action or dissemination, but does not state that analyses kept in its institutional-memory store pass that gate \[[73](#ref-AlbarrakJagtap2026Industry4CTI)\]. These are concrete precedents for authorization records. C3 makes a narrower, stronger choice for organizational memory: a person releases every conclusion, and the released conclusion remains context or hypothesis.

Vendor architectures draw related lines. One keeps an append-only event record, a maintained fact record and a decision record that binds selected evidence and facts to policy, approval, action and outcome, with human or automated approval \[[92](#ref-Alten2026DecisionRecords)\]. Another states that agent-generated summaries are not treated as authoritative business records \[[93](#ref-Talamadupula2026AgentMemory)\]. Neither defines outcome channels, query coverage or a release rule for reusing conclusions.

A survey of persistent agents calls for records tying actions to the state that justified them \[[94](#ref-Ding2026AlwaysOn)\]. EDDOps links versioned evaluation records to the agent changes they prompt \[[95](#ref-Xia2024EDDOps)\]. Both motivate preserving the connection between an output and its later effects, which C3’s links back to agent outputs and released items keep (Table S9.1). Human release does not erase this dependence or turn the output into independent evidence.

**Financial-sector and audit guidance (manuscript Section 2.4).** An AI risk-management handbook from Project MindForge, an industry initiative led by the Monetary Authority of Singapore, treats traceability of individual agent decisions as part of explainability, suggests searchable logging, stresses human review for certain risky actions, names injection into shared agent memory as a threat and describes agentic governance as nascent. It also notes that real-time human oversight may not be feasible for fraud detection engines \[[96](#ref-MindForge2026Operationalisation)\]; C3’s release gates entry into memory, not each real-time decision. A white paper on runtime safeguards for agentic finance proposes a check before a consequential agent action or output is executed or relied on, and an append-only audit log of every governance decision. Where feasible, the agent’s account of its steps should be checked against system-generated records of its tool calls and data access; a gateway variant wraps an agent’s outbound calls without changing its code. In its investigation example, agents investigate flagged transactions and propose whether to file a suspicious transaction report. Controls for each alert type set mandatory steps and the minimum evidence for each conclusion, and dispositions with missing steps or insufficient evidence are denied and returned to the queue. Filing needs a compliance officer’s approval, while low-risk cases with complete evidence close as false flags, subject to quality-assurance sampling \[[97](#ref-MAS2026SAFR)\]. Guidelines from India’s computer emergency response team for auditing AI systems require auditors to identify evidence they could not access and assess its effect on coverage; lack of access is not automatically evidence of conformity. When auditors use their own AI tools, the tools’ analysis is a working aid, not by itself evidence that a control works; a competent auditor must validate all AI-assisted findings, and original evidence must be kept separate from AI-derived material. Organizations must periodically assess whether human review is effective, including reviewer agreement and inappropriate automatic acceptance of AI outputs \[[98](#ref-CERTIn2026AIAudit)\]. These provisions partly parallel C2 (independent records of tool calls and data access), C3 (AI analysis is not by itself evidence) and E8 (measuring whether review works).

### S9.4 Memory, dependence and revision

Agents can learn reusable lessons from experience. ExpeL extracts lessons, which it calls insights, from its successes and failures on training tasks, adds them to the prompt for later tasks and retrieves similar successful trajectories as examples \[[99](#ref-Zhao2024ExpeL)\]. This capability explains the value of reuse, but reuse can propagate an earlier mistake. A-MemGuard checks memory-derived reasoning during use, consulting lessons from stored failures \[[100](#ref-Wei2026AMemGuard)\]. Manuscript Section 7 proposes testing new lessons against counterexamples before reuse, then testing their effects in E7. This proposed control has no measured payment-platform benefit here.

The choice of memory structure depends on purpose. An investigative system needs to know whether a retrieved item is an observation or a conclusion. Studies of memory consolidation show that it can erase a claim’s source; external source records restore much of the lost control in their test settings \[[101](#ref-Zhan2026AuthMemBench),[102](#ref-Xu2026PPMF)\]. Those settings used synthetic customer-service histories and benchmark attacks, not payment investigations.

Belief-revision work on threat intelligence asks that intelligence state its source and its chain of modifications \[[103](#ref-Hettema2021Rationality)\]. A recent agent-memory design keeps an immutable raw log beneath its summaries and links each summary to the raw pages that support it \[[104](#ref-Zhu2026TierMem)\]. SSGM separates an append-only observation log from derived memory and checks updates against protected facts \[[105](#ref-Lam2026SSGM)\]. A shared-memory service records writers, derivation links and supersession; its authors evaluate it without a baseline \[[106](#ref-Margalit2026GovernedMemory)\]. PROV-AGENT extends provenance records to prompts, responses and decisions, linking them to downstream outcomes \[[107](#ref-Souza2025ProvAgent)\]. These precedents support typed records and traceable revision. C3 does not claim to invent them.

Source ancestry is necessary but not sufficient to establish independent support. The formal study in Table S9.1 \[[76](#ref-Bara2026EpistemicSybil)\] shows that no rule that sees only report content can, in general, tell replication from independent corroboration. In its experiments, with one small language model reading synthetic documents, repeated extractions from one document had correlated errors (estimated correlation 0.72, in an exploratory analysis), and a deduplication method that clustered reports by text similarity tracked how they were worded far more than their ancestry. C3 follows the same concern: several agents repeating one report do not create several independent observations. Records therefore carry their roots, their producer and links to the agent outputs that informed them, and a record without a producer, or without inputs unless it is a source observation, adds no root (manuscript Section 6.4). The specification does not estimate how strong the dependence is; quality review judges that from these records. A released conclusion can guide the next query, but evidence for that conclusion must remain traceable to the underlying records.

Two recent designs bear directly on C3. A data-governance preprint commits no agent-proposed metadata decision before a steward reviews it. It proposes a promotion gate that admits only verified records as precedent, records each promotion and lets a reviewer demote a record, flagging the decisions that relied on it. It does not say who authorizes promotion or what a retrieved precedent may establish \[[72](#ref-Akhtar2026Contestable)\]. A threat-detection design tags every detection compiled from one of its hypotheses and drops tagged observations at ingest, so its own conclusions cannot re-enter as fresh evidence. It leaves as a residual risk an analyst who writes such an alert into a report that is later ingested, and its reference implementation does not yet exercise the rule \[[77](#ref-Evron2026AdversaryBrains)\]. C3 keeps released conclusions as context, not evidence, and its interface-written links cover records a person writes with an agent output open in the case.

In Stripe’s agent-assisted fraud modeling, engineers review the agents’ hypotheses and results and decide what to deploy, and for one fraud attack the agents were given results from earlier experiments and investigations; the account does not say whether those results were approved for reuse before the agents received them \[[108](#ref-Drapeau2026ScalingRadar)\].

### S9.5 Time and coverage

Timing matters when it changes which information a decision could use. Dataflow addresses out-of-order streams, where the system cannot assume that all events have arrived \[[61](#ref-Akidau2015Dataflow)\]. Leakage research identifies information about a target that should not legitimately be available to a model \[[109](#ref-Kaufman2011Leakage)\]. C2 uses these concerns to distinguish when a fact held from when it became queryable. A relationship learned tomorrow cannot support a decision frozen today merely because the relationship existed yesterday.

Recent designs combine timing with governance: Quipu and Wu’s coverage model (Table S9.1) \[[57](#ref-Wu2026EvidenceCoverage),[65](#ref-Brown2026Quipu)\]. C2 applies these ideas to a query contract that records scope, coverage and availability outside the investigating agent.

Together, these precedents explain why C1 to C3 are a synthesis. The proposed contribution is their joint application to payment-platform investigation, with explicit channels, record classes, query responses and release rules. The hypothetical traces expose conclusions that fail when specified context is removed. E1 to E9 test parts of that context, including whether the channel states reduce error against a mature holdout reference, compared with a prespecified rail-window baseline (E9) and, through planted drafts that rest only on released items, the rule that a released conclusion adds no independent corroboration (E8; S12.14). In S7.1, E5 and E8 measure reviewer time, and no test measures the cost of collecting the records (manuscript Section 9.1). Neither the comparison nor the traces establish that the integrated system works in deployment.

### S9.6 Further limits of the evidence

The specification has not been implemented or evaluated on platform data. Its traces demonstrate reasoning over hypothetical records, while safeguards, costs on platform data and investigator workload remain unmeasured. C1’s channel fields were derived from, and checked against, Stripe’s descriptions of card-network rules (manuscript Section 7.1). The networks’ own rules were not read; the one network document cited is Visa’s overview of its acquirer monitoring program (manuscript Section 8.5). Bank debits, instant push payments and stablecoin payments, which are also in the product scope, were reviewed less fully (S4.1).

A second search on 28 and 29 October 2026 started from the paper’s problem statement and the three requirement statements, without the related-work section, and logged 388 searches and page reads across patents, payment and fraud vendors, agent-governance and security-investigation products, standards and regulators, code repositories, journals and recent preprints. It found no source stating the three requirements together; of the two sources it added, a data-governance preprint is discussed in manuscript Section 2.3 and a threat-detection design in S12.10.

Visibility also depends on where an agent runs. SIG-34, SIG-35, SIG-39 and SIG-40 require access inside the agent, its tool server or its outbound-traffic controls. A platform can obtain that for its own agent but normally sees only interface activity from buyer- or merchant-operated agents. These signals cannot be assumed available in every deployment.

The product scope comes from Stripe’s public product catalog, roadmap and documentation, including roadmap items in public preview. Other platforms may combine products differently or face other mechanisms. Public interfaces expose only part of a provider’s records, so “none identified” in Table S3.1 refers only to the pinned schemas and the terms searched. Collection ownership, retention and budgets remain deployment decisions.

The focused search and author-assigned mappings do not establish exhaustive coverage or the absence of equivalent systems. Bank case-management systems, card-network risk systems, vendor architectures and non-English literature were not reviewed as complete families. Stripe’s public hiring priorities influenced selection and set most of the deeper reviews (manuscript Section 3; S2).

## S10. FTC complaints: two replayed on synthetic records, 14 counted

**Question.** Do the outcome records of S4.2 make the patterns alleged in two complaints measurable? The complaints are FTC v. First Data Merchant Services LLC and Chi W. Ko, No. 1:20-cv-03867 (S.D.N.Y.), ECF 1, and FTC v. AlliedWallet, Inc. et al., No. 2:19-cv-04355 (C.D. Cal.), ECF 24 \[[16](#ref-FTC2020FirstData),[18](#ref-FTC2019Allied)\]. Complaint content is allegation, the data are synthetic and the parameters are assumptions, so the percentages describe constructed cases, not detection rates. Both complaints also allege that the processor saw evidence and did not act; records cannot fix that. In First Data, as alleged, the processor’s own June 2014 risk report had already grouped the eight related accounts (complaint paragraph 84a), so the replay shows what a linked view displays, not that the processor lacked one.

**Method.** [`tools/replays/ftc_first_data_replay.py`](tools/replays/ftc_first_data_replay.py) and [`tools/replays/allied_wallet_replay.py`](tools/replays/allied_wallet_replay.py) generate synthetic payments, reports, decisions, attributions and links. For one run, seed 1, they write them as S4.2 records and check those with the conformance rules. Over 1,000 runs they count what different views flag, without writing records. Results are in [first_data_results.json](SUPPLEMENT/S10_REPLAYS/first_data_results.json) and [allied_wallet_results.json](SUPPLEMENT/S10_REPLAYS/allied_wallet_results.json); the sweeps below are separate. Standard library only; Python 3.12 or later.

**Assumptions.** Monitoring rules are illustrative or the complaints’ own descriptions, not any network’s current rules. First Data: 30-day periods; a flag needs at least 100 reports and 1.5 percent of captures; a 120-day dispute window with reports spread across it; eight related accounts with a 4 percent report rate, assumed to be half the 8 percent combined chargeback-and-refund rate the complaint alleges for them (paragraph 84a). Allied Wallet: chargebacks of at least 100 a month and 1 percent of sales transactions; fraud reports of at least \$75,000 a month or 1 percent of sales dollars; three accounts of 185 payments a month each, linked by one payout beneficiary; a 3.14 percent chance that a payment draws a fraud report, set to the mean of the four monthly fraud ratios the complaint gives. The complaint describes Visa’s ratio by dollar value. That ratio is the report probability times the mean reported amount over the mean amount of all payments, so the two agree in expectation only if reported payments have the same amounts as the others, as the replay assumes; the 1 percent rule is still met in expectation while reported payments average at least 32 percent of the others’ amounts. Volumes, ticket sizes, delays and fees are assumptions.

**Findings.**

| Pattern, alleged unless marked                                                   | Without the record                                                                                                                     | With the record                                                                                                                                                                                                                              |
|----------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Transactions spread across eight related accounts (First Data)                   | The account view never flags them: about 14 expected reports each against a floor of 100                                               | A view over shared-attribute links flags the group in 91.6 percent of runs. It also flags 40 merchants assumed legitimate that share a call center in 76.7 percent                                                                           |
| A new account after a closure (First Data)                                       | About 97 late reports a run arrive on the closed account and face no ratio test                                                        | With a successor link, the linked unit is flagged at once in 99.8 percent of runs, and in 99.1 percent for a clean successor: those first flags are the closed account’s reports. A period later the two separate (96.9 against 0.1 percent) |
| A switched statement descriptor (First Data)                                     | A store that overwrites the descriptor shows the account view and, in 53.7 percent of runs, flags the new descriptor before the switch | Per-payment descriptors rebuild the monitored unit; 95.7 reports a run reach a unit with no denominator and are reported separately                                                                                                          |
| Reports linked only by card number and amount (First Data; assumed, not alleged) | Counting every link flags a clean account near the floor in 7.8 to 37.0 percent of runs as unverified links rise from 10 to 50 percent | Counting only verified links gives no wrong flag and leaves the account inconclusive in 40.0 to 100 percent of runs                                                                                                                          |
| A merchant below the chargeback floor (Allied Wallet)                            | The chargeback rule never flags an account or the group: no account exceeds 24 chargebacks in a month                                  | The fraud-report rule by value flags each account in at least 99.8 percent of runs. It needs the separate channel and each report’s amount                                                                                                   |
| Refunds before disputes (Allied Wallet; assumed, not alleged)                    | A chargeback-only store reads the refunded fifth of reported payments as unreported                                                    | The fraud report is kept as its own record                                                                                                                                                                                                   |
| Traffic moved after closures (Allied Wallet)                                     | On average 13.5 fraud reports a run arrive on closed accounts in months with no sales, which the account view cannot test              | The payout-linked group counts them against the receiving account’s sales                                                                                                                                                                    |

**Holds by construction.** The eight accounts sit below the floor and the assumed 4 percent report rate is more than twice the 1.5 percent threshold, so the account view’s silence follows from the parameters and the linked view’s flag is likely under them. The assumed delays change when that flag comes and how often it comes within the nine periods: in the delay comparison stored with the First Data results, 500 runs each, the linked view flags in 98.6 percent of runs with faster reports, 89.4 at the base delays and 82.8 with slower ones. The 40 legitimate merchants’ report rate is set at 1.6 percent, above the 1.5 percent threshold, so their flag also follows from the parameters. The First Data figures divide by the previous period’s captures; with the same period’s, the two linked-account figures are 86.0 and 73.7 percent. The refunded share is set to 20 percent. Displacement follows from the model, which moves each closed account’s volume to the remaining account. Verified links are correct by assumption.

**Sweeps (Figure S12.1).** [`tools/replays/sweeps.py`](tools/replays/sweeps.py) varies one parameter at a time with the replays’ generating processes and rules, 500 runs a point, with seeds separate from the replays’ main runs ([results](SUPPLEMENT/S10_REPLAYS/sweep_results.json)). Every First Data point uses the delay comparison’s 500 seeds, so the point at 350 captures and 4 percent is that comparison’s base cell, not a second sample. First Data uses the previous period’s captures. For eight related accounts at 4 percent, the account view flags in 5.4 percent of runs at 2,000 captures each a period and 98.8 percent at 2,500; the linked view flags in 27.6 percent at 300, 89.4 percent at 350 and 99.8 percent at 400. At the base values the sweep’s 89.4 percent compares with 91.6 in the 1,000 runs above. At 350 captures each, the linked view flags the eight accounts in 2.2 percent of runs at a 3 percent report rate, 33.2 percent at 3.5 and 89.4 percent at 4. It flags the 40 legitimate merchants, at 300 each, in 0.6 percent at 1.25, 35.0 percent at 1.5 and 98.4 percent at 1.75. The two groups differ in pooled captures, 2,800 and 12,000 a period, as well as in rate. With one report rate and delay law for every account, the linked view depends on the pooled captures, not on how many accounts hold them: at 2,800 captures and 3 percent it flags in 2.2 percent of runs for eight accounts and 3.8 percent for 40, and at 12,000 and 1.75 percent in 98.4 percent for 40 accounts and 98.8 percent for eight. The comparison shows the effect of pooled volume, not of account count or abuse. For one Allied Wallet account at 3.14 percent, the chargeback rule flags in 2.6 percent of runs at 3,000 payments a month and 96.2 percent at 4,000. The fraud-report rule flags in at least 98.8 percent at every volume from 25 to 8,000. At an assumed legitimate 0.3 percent, the fraud-report rule flags in 38.8 to 54.4 percent of runs from 25 to 185 payments a month, 17.2 percent at 500, 2.8 percent at 1,000 and none from 2,000. The swept account is steady for eight months; the replay’s three linked accounts are not. The Allied Wallet sweep also approximates the replay: it draws each report’s amount afresh from the ticket-size distribution, where the replay uses the reported payment’s own amount, so a report’s dollars are not tied to its payment’s. A First Data group whose report rate equals the threshold flags only by chance: reports arrive over up to four periods while the accounts are active for four, so a period’s expected monitored ratio is 55 to 97 percent of the report rate.

**Limits of the records.** Padding sales with self-funded purchases is arithmetic, not simulated: with the assumed fees, holding the chargeback ratio under 1 percent with \$1 purchases costs 0.2 percent of sales, and padded payments look like clean payments with no reports. Only payment-ledger data, such as the funding instrument, can expose them. Rewriting 12,000 attributions in place passes every rule, so the store must prevent edits. Accounts with no recorded shared attribute, shell companies and dummy websites leave nothing for an outcome record to test.

**Conformance.** The records written for seed 1, 144,574 for First Data and 4,256 for Allied Wallet, pass the schema and rules. A refund recorded as also closing the fraud-report channel fails OR-08, and a shared-attribute link marked verified fails OR-14. The Allied Wallet records hold 16 report-to-decision links, one for each refund decided by the time its fraud warning arrived. OR-09 has required such a link since the review of 31 December 2026 (S4.4); before it the replay wrote none, and 16 of its reports would now fail without them. First Data’s records need no link and hold none. The replays therefore exercise C1’s channels, control actions, channel states, attributions and entity links, and its links from reports to decisions in that one form only.

### S10.1 Tactics alleged in 14 FTC complaints

**Question.** In public FTC complaints against payment processors, how often is each tactic alleged that keeps abuse out of outcome monitoring, and does a record in the specification bear on it? The count covers allegations. It does not measure how often the tactics occur on any platform, and it does not test detection. The protocol was fixed before any complaint was coded. Its [README](tools/complaint_audit/README.md) records each later change with its date, and the same folder holds the case list, the sheet, both coders’ sheets, every ruling and the scripts.

**Cases.** The unit is the earliest FTC pleading, filed from 1 January 2019 to 16 November 2026, that charges a defendant over payments it processed, or merchant accounts it opened or arranged, for other sellers alleged to have harmed consumers. Sellers charged over their own sales are out of scope. Three sources were searched in full: a text search of CourtListener’s RECAP archive, and the FTC Legal Library’s case list by topic and by keyword. Each of the 256 candidate records was marked in or out, with a reason, before any complaint was read for coding ([CASES.csv](tools/complaint_audit/CASES.csv)). Twenty-four are in scope and make 14 complaints, from Allied Wallet in May 2019 to Humboldt Merchant Services in September 2026 \[[16](#ref-FTC2020FirstData)–[18](#ref-FTC2019Allied),[110](#ref-FTC2019Apex)–[120](#ref-FTC2026Humboldt)\] ([UNITS.csv](tools/complaint_audit/UNITS.csv)).

**Coding.** The [sheet](tools/complaint_audit/SHEET.md) has seven tactics, four context items and one open field. The protocol also fixed what each tactic means for the records (Table S10.1, second column). Two language models coded all 14 complaints separately: Claude Opus 5.5 (Anthropic) and OpenAI’s GPT-6 Astra Pro. Each sheet reports every page read, so no mark is unavailable. The author ran the second coder in a new session with only the packets, which were committed beforehand. The first sheet was fixed before the second arrived and was not published until then. A script checked each sheet’s form and that every cited paragraph exists; it sent one field of the second sheet back to its coder.

**Agreement.** Before adjudication the coders gave the same mark in 78 of 98 tactic cells: 9 of 14 complaints for T1, 10 for T2, 12 for T3, 14 for T4, 13 for T5, 6 for T6 and 14 for T7. They differed on 20 tactic marks and 4 context answers. Pooled over the 98 cells, kappa is 0.60; by tactic it is 0.44, 0.36, 0.54, 1.00, 0.84 and 0.12 for T1 to T6, and undefined for T7, which both coders marked alleged in every complaint.

**Adjudication.** The protocol had the author rule on each difference. The author did not: the rulings went to a model and then, when three models disagreed, the disagreement was reported. A ruling by the author after seeing both readings would have picked a winner, and the author has a stake in the result. The protocol’s dated notes record each change. The second and third adjudicators’ prompts were each committed before that adjudicator answered, and the rule that a ruling needs all three was committed before the third answered. The rule for reporting disputed items was set after all three had answered and before any count was computed. Three language models ruled on the 24 differences, each seeing the two readings in random order without the coders’ names: Claude Sonnet 5.5 (Anthropic), Llama 4 Maverick (Meta) and GPT-6 Luna (OpenAI). The first could read the complaints; the other two saw only the paragraphs either coder cited. A ruling stands only where all three agree, as they do on 10 items. The other 14 are reported as disputed: 11 tactic marks, six of them T6, and 3 context answers. Each count is also given as a range, with every disputed item at the lowest and then the highest reading any adjudicator gave. The adjudicators are not independent of the coders. The first shares a company with coder 1 and took coder 1’s reading on 17 items and coder 2’s on 1. The third shares a company with coder 2 and took coder 1’s reading on 16 and coder 2’s on 6. The second never took the lower of two tactic marks. No human coded a complaint or ruled on a difference.

**Table S10.1. Complaints alleging each tactic.** Marks after adjudication for all 14 complaints and, in parentheses, for the 11 not read before the protocol. The range puts every disputed mark at its lowest and then its highest reading. The second column was fixed before coding: the first five rows are tactics the specified records could expose if the needed data were recorded, T4 is the one the specified records cannot expose, and T7 is not a record gap. An allegation in the first five rows is not a showing that a record would have exposed the conduct.

| Tactic                                                                                                                               | What it means for the records                                                                             | Alleged | Unclear | Not alleged | Disputed | Alleged, range    |
|--------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------|---------|---------|-------------|----------|-------------------|
| T1 Split volume: one seller’s sales spread across accounts so that each stays under a threshold                                      | A view over recorded links between accounts, and only where a shared attribute is recorded                | 6 (4)   | 2 (2)   | 4 (4)       | 2 (1)    | 6 to 8 (4 to 5)   |
| T2 Front accounts: accounts opened in the names of shells or straw owners, or with false statements about who the seller is          | The same; with no recorded shared attribute, nothing exposes it                                           | 10 (7)  | 0 (0)   | 2 (2)       | 2 (2)    | 10 to 12 (7 to 9) |
| T3 Pooled account: several sellers’ sales run through one merchant account                                                           | Only where each payment and report keeps its own seller                                                   | 11 (8)  | 0 (0)   | 2 (2)       | 1 (1)    | 11 to 12 (8 to 9) |
| T5 Outcome suppression: refunds, reversals or alerts used so that chargebacks or fraud reports are not recorded                      | The fraud report or alert kept as its own record, with the refund’s effect on the chargeback channel (C1) | 5 (4)   | 0 (0)   | 9 (7)       | 0 (0)    | 5 (4)             |
| T6 Changed identity: a descriptor, name or account changed, or a closed account replaced, so that history does not follow the seller | Per-payment descriptors and successor links                                                               | 7 (4)   | 0 (0)   | 1 (1)       | 6 (6)    | 7 to 12 (4 to 9)  |
| T4 Dilution: small or sham sales added to lower a ratio                                                                              | Padded sales look like clean payments                                                                     | 4 (3)   | 0 (0)   | 10 (8)      | 0 (0)    | 4 (3)             |
| T7 Known and not acted on: a defendant saw the levels, notices, complaints or warnings and kept processing                           | On the allegation, the defendant had the evidence                                                         | 14 (11) | 0 (0)   | 0 (0)       | 0 (0)    | 14 (11)           |

**Results.** Every complaint alleges at least one of the first five tactics, in the low case as in the high, so no complaint is without an alleged tactic. T1 or T2 is alleged in 10 to 12 complaints (7 to 9 of the 11). In the low case, 9 of the 10 tie a shared attribute, such as an owner, address or website, to the accounts in that tactic, and one alleges a shared attribute elsewhere only. In the high case all 12 tie it. Among the 11, all 7 in the low case and all 9 in the high case tie it. The shared attribute is the complaint’s allegation, not a showing that the processor recorded it.

**Negative results.** T4, which the specified records cannot expose, is alleged in 4 complaints. T7 is alleged in all 14: on the allegations each defendant had the evidence and kept processing, and no record makes a processor act. The complaints cannot show how far that reflects which cases the FTC brings. T6 has the lowest agreement, 6 of 14 before adjudication, and six disputed marks, so its count of 7 to 12 is the least certain.

**Open field.** These tactics were found after coding. Coder 1 grouped the entries into kinds afterwards, and the grouping was not adjudicated ([OPEN_FIELD.csv](tools/complaint_audit/sheets/OPEN_FIELD.csv) lists all 44 entries). Every complaint has an entry from at least one coder. The most common kind is a misstated business type or merchant category code, including dummy websites: both coders entered it for 6 complaints and at least one coder for 9. The others are a processor raising or not applying its own monitoring limit (1 and 5), other false statements to the acquirer or bank (1 and 4), keeping a merchant or principal off the card networks’ lists of terminated merchants (0 and 3), and a payment rail or nested processor outside network monitoring (2 and 2). Eight entries fit no kind. No bearing on the records was fixed for these in advance.

**Limits.** A complaint is an allegation, and none of these counts is a finding. Enforced cases are a selected set: the counts describe these 14 complaints, not processors in general. Complaints against sellers alone are out of scope, though some allege the same tactics. A complaint that is silent on a tactic does not show that the tactic was absent. Only FTC actions are covered. The sheet was written after three of the 14 had been read for the paper \[[16](#ref-FTC2020FirstData)–[18](#ref-FTC2019Allied)\] and after press reports of the two 2026 actions had been seen, so their tactics shaped it. Both coders and all three adjudicators are language models, and no human checked a mark. One agreed mark was later corrected: for Apex (T3), the cited paragraphs describe one operation’s sales run through merchant accounts opened in shell companies’ names, which the complaint calls credit card laundering, not several sellers sharing one account. The table counts it as not alleged; the earlier mark is kept ([corrections](tools/complaint_audit/sheets/CORRECTIONS.json)). The other agreed marks were not rechecked, and the ranges bound only the adjudicators’ disagreements, not errors both coders shared. The counts are model coding, not verified frequencies.

### S10.2 One litigated case and the processor’s draft report

**Why it is here.** S10 and S10.1 rest on allegations. One earlier FTC case against a processor ended in summary judgment, and the processor appealed only the remedy: FTC v. WV Universal Management, LLC, 877 F.3d 1234 (11th Cir. 2017) \[[121](#ref-EleventhCir2017Universal)\]. The opinion takes its facts from the district court’s summary judgment order and notes that neither party disputed them. The case was filed in 2012, before the count’s window, and was not coded.

**What the opinion states.** The processor’s president personally reviewed the merchant applications one sales agent brought in. He approved a telemarketing operation’s first merchant account although both owners had serious credit delinquencies. The account drew chargebacks heavy enough that Mastercard took notice of the merchant as a potential fraud risk, and he then approved a second account. The district court found that the processor, through him, knew or consciously avoided knowing of the fraud. The opinion gives no chargeback counts and does not describe the processor’s monitoring.

**What the draft report says.** The FTC filed a draft report of the processor’s internal investigation, dated 21 January 2013 (ECF 110-1) \[[122](#ref-Universal2013FindingReport)\]. It is unsigned, carries tracked changes and a reviewer’s open comments, and is one party’s account, not a finding. It covers the accounts that sales agent had referred as a group and does not name the telemarketing operation. According to it, the chief operating officer and the vice president for risk repeatedly declined the agent’s accounts and the president approved them; later the agent’s new accounts no longer went to them. Chargebacks on those accounts appeared on the chargeback report, and the risk department recognized them. The president then had them charged to a merchant reserve at a sponsor bank, which held other merchants’ holdbacks and which accounting did not reconcile. The losses went undiscovered from August 2011 to January 2013, and \$1.255 million was transferred to replenish the reserve. The controls the report lists as lacking include reconciling that reserve and reporting each merchant’s status in it. The chief operating officer called the matter a management issue, not a reporting, accounting or reserve issue. In an attached statement the president says he acted in the company’s interest.

**Table S10.2. Three conclusions in the case and whether the specified records bear on them.** The last column is a reading of the two documents, not a test.

| Conclusion at the time                                                          | Evidence then available, and its source                                                                                                     | Do the records bear on it?                                                                                                                                                                                                        |
|---------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| The president approves the two accounts                                         | The owners’ credit delinquencies, then the first account’s chargebacks, heavy enough that Mastercard took notice of the merchant (opinion)  | No. The district court found that the processor, through him, knew or consciously avoided knowing                                                                                                                                 |
| Two officers decline the agent’s accounts                                       | Ordinary underwriting and the chargeback report (draft report)                                                                              | No. They judged the risk without such records and were overruled                                                                                                                                                                  |
| The account that accounting reconciled shows none of these losses for 17 months | The chargebacks were charged to a reserve that accounting did not reconcile and that had no report of each merchant’s status (draft report) | By analogy only. A report that keeps its attributed account (C1) and a check that states which ledgers it covered (C2) would leave this absence unverified, not read as no loss. Neither stops a person from redirecting a charge |

**Reading.** The case mostly supports Section 8.5’s caution: staff saw the risk without linked records, and no record makes a president follow them. Only the third conclusion turned on where an outcome was recorded, and there the comparison is to an accounting ledger, not to an agent’s query. One case, with the approver inside the processor, does not show how often either happens.

### S10.3 One receiver’s report and a processor’s emails

**Why it is here.** S10.1 counts allegations. In one of its 14 cases, FTC v. Apex Capital Group, LLC, No. 2:18-cv-09573 (C.D. Cal.), the court appointed a receiver over the seller. Twelve days later the receiver reported to the court from the seller’s offices, files and two staff interviews \[[123](#ref-ApexReceiver2018Report)\]. The report attaches a foreign processor’s emails to the seller (Exhibit 15) and an accountant’s review of the seller’s books (Exhibit 19). It is preliminary and is not a finding of the court, and the review is limited to what the seller entered in its books. The [protocol](tools/receiver_report/README.md) was fixed before the report was read in full, including what would count against the records. When the case was chosen, two of the 14 dockets had been checked for such filings. All 14 were then put to two searches of the public archive, with an added entry-label filter on the second search for this docket ([docket check](tools/receiver_report/DOCKET_CHECK.md)). The searches read entry descriptions and can miss a record filed under another label. They located one qualifying document that the archive holds in full, this docket’s report. A second docket lists a receiver’s interim report and a motion to approve its final report, neither held by the archive; S10.4 reads both from the court’s copies. No qualifying entry surfaced in the other 12 under those searches. The two cases read are not a sample and not a full inventory of the 14. One model read and coded it, and no human checked the reading. The [findings sheet](tools/receiver_report/FINDINGS.csv) gives a page and line for each statement, and the [reading record](tools/receiver_report/READING.md) lists what was not read.

**What the report states.** Read against the sheet of S10.1, the report states four of the seven tactics as fact. One operation sold through 57 nominee companies with 68 bank accounts; the report ties the number of accounts to processors’ monthly volume caps and to closures when chargebacks passed 3 percent of sales (T1). Paid signers who were not on the terminated-merchant list fronted the companies, and false websites went in with the applications (T2). Every day, staff refunded the orders that alert vendors flagged as likely chargebacks, to avoid closures (T5). New nominees replaced closed accounts (T6). The report does not describe several sellers in one account (T3) or padding (T4). S10.1 marks this complaint as alleging T1, T2, T4 and T7 and not T3 or T5, with T6 disputed. The report describes outcome suppression (T5), which the complaint does not allege, but does not describe dilution (T4), which the complaint alleges. The receiver calls the finance officer generally credible and the employee who issued the refunds not entirely so.

**The seller’s books.** For the 25 U.K. companies, the books record chargebacks of 14.6 percent of 2015 to 2018 sales and refunds of 12.7 percent, with pounds counted as dollars as the exhibit does. The report does not say what share of the refunds followed an alert, or that any processor received the alerts. For the U.S. companies the exhibit’s table has one refunds line of 13.9 percent and no chargeback figure, and its text calls that line refunds and chargebacks; the split is unknown. [`check_figures.py`](tools/receiver_report/check_figures.py) recomputes every figure here from the two transcribed tables.

**The processor’s emails.** The report says the seller moved its processing to a Latvian processor, SIA Transact Pro, in early 2016 after domestic accounts were cancelled for chargebacks, and that it first appealed to the seller as more lenient on chargebacks than domestic banks. Exhibit 15 holds that processor’s emails to the seller. On 27 April 2018 it sent Visa fraud figures for four of the U.K. companies and wrote that the bank would stop taking Visa cards for them “due to the high fraud amount, count and % of fraud amount”. By amount, fraud was 6.06 to 10.62 percent of Visa sales in each of the eight merchant-months. By count it was 2.46 to 3.15 percent in March and 3.28 to 15.23 percent in April. March had five times April’s payments at about a quarter of the average amount; pooled over the four companies, its rate was 7.5 percent by amount and 2.6 percent by count. The sheet bars inferring a tactic from an outcome, so this does not mark T4. The processor’s list ties the four companies to 36 terminals, each with its website. It wrote that four of them, which it acquired directly, would keep working unchanged, and wrote so again on 24 May, when the bank was also to stop Mastercard. In October 2018 it wrote that its regulator’s tighter requirements forced it to close the accounts but that it could still keep the seller’s processing. It offered merchant accounts in the name of one of the seller’s companies, for the current websites of four others or for new ones, paid out through another processor.

**The processor’s position and the outcome.** The processor moved to dismiss \[[124](#ref-TransactPro2019Motion)\]. Its motion does not discuss these emails. It says the processor is licensed in Latvia, served the U.K. companies through two Latvian banks and acted only in Latvia. It disputes the laundering claim and calls unfounded the claims that it helped lower chargeback ratios through microtransactions and higher volume limits; it says its staff sent the commands for those microtransactions and does not concede their purpose. It says several merchant accounts for one client are a common practice that the card networks encourage, and that it terminated its negative-option accounts as of November 2018, as its regulator had suggested. The court denied the motion; that order is not in the public archive and was read only as docket entry 123. In January 2020 the court entered a stipulated order with a \$3.5 million judgment, in which the processor neither admits nor denies the allegations \[[125](#ref-CDCal2020TransactProOrder)\]. The order requires it to calculate chargeback rates for each of a high-risk client’s accounts and in the aggregate (Section VI.C), and to keep chargeback and refund totals by amount and by number (Section XII.D).

**Table S10.3. Three conclusions in the case and whether the specified records bear on them.** The last column is a reading of the report and its two exhibits, not a test.

| Conclusion at the time                                                                       | Evidence then available, and who held it                                                                                                                                                                                                            | Do the records bear on it?                                                                                                                                                                                                                                                                              |
|----------------------------------------------------------------------------------------------|-----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| A domestic processor opens an account for a new nominee company                              | The application: a signer not on the terminated-merchant list, a new company, its bank account and a website made for the application (report). The seller’s websites ran on its own server; the report does not say any processor compared hosting | Only where a shared attribute is recorded. The report shows none that a processor held. This is the stated limit for front accounts                                                                                                                                                                     |
| A domestic processor reads an account’s chargebacks                                          | That account’s chargebacks. Staff refunded flagged orders every day to keep them down (report). In the U.K. books refunds were about as large as chargebacks (Exhibit 19)                                                                           | Yes, in kind. An alert kept as its own record, with the refund it led to (C1), shows outcomes the chargeback count omits. Not shown: that a processor received the alerts. The report says the earlier accounts were all closed for excessive chargebacks anyway; five newer ones were still processing |
| The foreign processor writes that four terminals will keep working, then offers new accounts | Its own fraud figures for each company and its own list tying the companies and terminals to one client (Exhibit 15)                                                                                                                                | No. It held the figures and the link                                                                                                                                                                                                                                                                    |

**Reading.** The protocol fixed three results in advance as counting against the records. The first occurred: a processor held the figures and the link and offered to keep processing (T7). The second is partly met. For the front accounts the report names no shared attribute that a domestic processor held; it does show one on the seller’s side, a single server hosting its websites, and does not say whether a processor could see it. The third, an account closed by ordinary monitoring without the specified records, is not settled. The report says the earlier accounts were all closed for excessive chargebacks and that five newer domestic accounts were still processing, and it does not say what any processor monitored. Closure did not end the operation, because new nominees replaced closed accounts; the gap the report describes is at account opening. Two results fit the records. The books record refunds about as large as chargebacks, and the report says refunds were used to pre-empt chargebacks, which is the case for keeping the channels apart (C1). And one month’s fraud rate was nearly three times as high by amount as by count, so a rule stated by value, like the one in the second replay, cannot be checked from counts. One case, read once by one model, from a preliminary report written from the seller’s side, shows neither how often these happen nor what any processor’s systems recorded.

### S10.4 A second receiver’s report, from inside a processor

**Why it is here.** The docket check of S10.3 listed one more receiver’s report among the 14 cases, in FTC and State of Ohio v. Madera Merchant Services, LLC, No. 3:19-cv-00195 (W.D. Tex.). The public archive does not hold it, and the author obtained it from PACER, the federal courts’ records system. It was read under the protocol of S10.3, with a [note](tools/receiver_report/madera/README.md) fixed beforehand on how this case differs. Here the court appointed the receiver over the processor itself: two companies that turned merchants’ orders into remotely created payment orders, which are unsigned checks, and deposited them. The receiver’s interim report was filed eight months later \[[126](#ref-MaderaReceiver2020Report)\]. It rests on interviews with the companies’ three managers, on the papers and equipment taken from their office, and on banks’ replies to the receiver’s letters. It is not a finding of the court: the report says the court had held no hearing and that the later orders were stipulated. The managers are defendants, and the receiver writes that some of what they said was incorrect or incomplete and was later corrected. After a password change the receiver could not open the companies’ programs, so the report is not written from their processing records. The case ended in June 2020 in a stipulated order for permanent injunction and monetary judgment, which was not read. The receiver’s 2021 motion to approve a final report holds an accounting and adds nothing about the business \[[127](#ref-MaderaReceiver2021Final)\]. Every page is a scan. The pages were read through optical character recognition, and the image was viewed for each page of the report that a statement here rests on. One model read and coded the report, from the same developer as one of the complaint’s two coders, and no human checked the reading. The [findings sheet](tools/receiver_report/madera/FINDINGS.csv) gives a page and paragraph for each statement, and the [reading record](tools/receiver_report/madera/READING.md) lists what was read and how.

**What the report states.** Read against the sheet of S10.1, the report states two of the seven tactics as fact, and both are the processor’s own acts. It filed a trade name for each merchant and deposited that merchant’s payment orders in a bank account held in its own name under the trade name, so that the merchant’s name appeared on the check. The two companies had at least 49 trade names on file with the state. The receiver believes, on the information obtained by then, that the accounts were opened by giving banks false or misleading information about the type of business (T2). Names and accounts also changed over time. The processor first served one telemarketer and then switched to a second name that, the receiver was told, is the same company. One trade name was abandoned under one company and filed six months later under the other. And as banks rejected its applications or closed its accounts, a manager went from one bank to the next, which the report gives as a reason many accounts were opened and closed quickly (T6). The report does not say that any of these changes was meant to keep history from following a merchant. Three marks are unclear. The receiver wrote to 45 financial institutions, and 34 are marked as paid, without funds, closed or overdrawn; the report ties the number of banks to their refusals, at least in part, and not to a threshold (T1). A manager said that three online pharmacies with many websites had all their payments processed under one name; the report does not say whether the three are separate sellers, and its inventory lists deposit slips under two of the names (T3). When the processor got notice of a returned payment, it charged the amount against that merchant’s settlement, and a manager said the merchants took no card or ACH payments because those are too strictly regulated. But the report gives no return rate, complaint or warning (T7). It does not mention padding (T4) or refunds used to avoid returns (T5). S10.1 marks this complaint as alleging T2, T3, T6 and T7. So the report states two of the four alleged tactics and leaves the other two open.

**The managers’ account.** As the report gives it, a commissioned sales representative found and vetted the merchants and negotiated their agreements. A merchant was asked for an application, bank and processing statements, proof of a business address and proof of authorization to debit consumers. The trade name was for the consumer to identify the transaction. And the processor had ended its direct dealings with the telemarketer and, in 2018, its processing for one large merchant. The receiver adds that the managers did not themselves check the merchants, and that for each order the processor received a routing number, an account number, a name and an address, and nothing about the order itself.

**Table S10.4. Three conclusions in the case and whether the specified records bear on them.** The last column is a reading of the report, not a test.

| Conclusion at the time                                                            | Evidence then available, and who held it                                                                                                                                                                                                                                                        | Do the records bear on it?                                                                                                                                                                                           |
|-----------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| A bank opens a processing account for the processor under a merchant’s trade name | The account holder’s name, the trade name and whatever the processor said of its business. The trade names were on public registers under the two companies. The receiver believes the banks were told something false or misleading; the report does not say what any bank was told or checked | Only within one institution. The accounts shared an attribute, the account holder, but they were spread over many banks, and no one bank’s records join them. The specified records describe one platform’s own data |
| A bank rejects the processor’s application or closes its account                  | Not stated, except that one account was blocked for an extended overdraft. The report says banks were routinely doing both                                                                                                                                                                      | No. The banks acted by their own means, without the specified records. That did not end the business: a manager went to the next bank, and the companies were processing on the day the receiver took control        |
| The processor keeps processing for a merchant                                     | Its managers knew what the merchants sold and that they took no card or ACH payments. Notices of returned payments reached the processor, which charged them to the merchant. The report states no return rate                                                                                  | No. The processor was the actor, so no record of its own was the gap                                                                                                                                                 |

**Reading.** All three results fixed in advance as counting against the records occur here, at least in part. First, the party that would keep the records ran the conduct: the processor filed the trade names, opened the accounts and moved from bank to bank. The note fixed one more test, whether the processor tracked returns by merchant and kept processing. That stays open: returns were charged to each merchant, and the report states no rate. Second, a shared attribute existed, the account holder’s name on each account and on public filings, but the accounts were at many banks, and the specified records are for one platform’s own data. Third, banks refused applications and closed accounts by ordinary means, and the business went on. The report gives a reason once, an extended overdraft. One result fits the records, by analogy only. A manager said processing for one merchant ended in 2018. The receiver found signs of deposits tied to that merchant in 2019 and could not tell released reserves from new payments. A deposit linked to the underlying customer payment or to a reserve-release entry could distinguish them; seller and date alone could not. What the companies’ programs recorded is unknown. The payments were unsigned checks, outside the card networks’ monitoring for which the sheet was written, so each mark reads a tactic in substance. One interim report, drawn from interviews with the defendants and followed by no fuller one in the filings read, read once by one model from scans, shows neither how often these happen nor what any bank recorded.

## S11. Specification detail

Each subsection gives the detail that the named manuscript section summarizes.

### S11.1 Outcome reports and channel states (manuscript Sections 5.2 and 5.3)

Each report retains its type, source, lag and attributed transaction or entity. It keeps three times: when the reported outcome occurred, where known; when the report was made at its source; and when it arrived at the platform. Its channel supplies a reporting window and clock-start event. The evaluation separately records its chosen maturity period, how long it waits before reading a missing report as a negative. A period shorter than the channel’s window, or any period for a channel without one, rests on a delay model (manuscript Section 7.1). Every decision that may have shaped the report remains linked, and there can be several. A dispute can follow a blocked attempt, a retry and an approval, and one account restriction can affect many payments. Each link therefore states the decision’s role. The report’s later status, such as withdrawn, reversed, won or lost, has its own history, which records whether each won or lost status followed adjudication. A status change or correction is a new record that references the earlier one, so what the platform believed at each time can be reconstructed. Some channels never adjudicate a report, yet a provider may still record it as lost: Stripe’s dispute guide says disputes that network rules or local regulations make unchallengeable are closed as lost when they open \[[24](#ref-Stripe2026Disputes)\] (manuscript Section 7.1).

**Channel state differs from report presence and access.** For each affected item, channel and read time, the records distinguish an open channel, a temporary delay, a permanent closure and unknown state. A missing report matures only after a defined window that remained open and was fully covered. If a decision changed the channel’s meaning, as a liability shift after successful authentication does (manuscript Section 7.1), a matured absence is read under that changed meaning and does not by itself support a negative for the original outcome. A channel without a defined window never supports a negative by maturity alone. A matured absence is provisional. Network and bank rules can reopen or extend a window after it has elapsed, as when a monitoring program lets issuers submit fraud disputes past the standard deadline \[[23](#ref-Stripe2026MonitoringPrograms)\] or banks accept a late return \[[27](#ref-Stripe2026ACHTerms)\]. Each such rule event is recorded as a channel-state transition with its source, rule version and learned time, although no platform decision caused it. A decision’s effect on each channel is fixed when the decision is recorded; later transitions are separate records that never edit it. Inaccessible records remain unavailable without erasing a known channel state or an earlier report. S4.1 specifies the clock-start and transition fields, with further rules on program status, revised negatives and reopened reports.

### S11.2 Query coverage, claim rules and urgent containment (manuscript Sections 6.2 and 6.4)

The gateway that enforces the agent’s scope (manuscript Section 6.5) also attaches the coverage record, independently of the agent. It records the requested and evaluated entities, with their tenant and identifier namespaces, the requested and evaluated event intervals, source and schema versions and any sampling. It also records the as-of cutoff, which limits the query to facts the system had learned by that time. For each source it records the event and ingestion watermarks (how far event time and loading have progressed), known gaps and the retention horizon. A requested interval that extends past a source’s event watermark, begins before its retention horizon or overlaps a known gap leaves that source’s result partial, as does sampling of that source. It also records whether access filtering removed rows or row, time or cost limits were reached.

A draft separates material claims from context. A claim is material when its falsity would change a recommendation, detection candidate or released statement about named entities. Each material claim cites supporting records with their classes, event intervals and root observations, reached through lineage. It also lists the retrieved records that count against it, and quality review adds any it finds. The checker also identifies every record that the case’s query runs returned within the claim’s scope but that the draft neither cites nor lists against it; S4 gives how these records are shown and sampled. A claim that something is absent also cites the query runs whose coverage records support it. A claim that states or relies on an outcome that was not reported also cites, for each affected item, the state of each relevant outcome channel at the read time. The absence counts as a negative only where the channel matured with no report under its original meaning, and that negative remains provisional (manuscript Section 5.3). Claims about current conduct cite at least one source observation, normalized observation or derived feature whose event interval falls entirely within the task’s current period. A score or control decision from that period does not meet this rule by itself, because it records an assessment or an action, not the conduct. A derived feature that carries an agent-output or released-item link does not meet the rule by itself either; its inputs must include, for each named entity, a current-period observation without such a link.

Urgent containment has a narrower route. A recommendation for a reversible action, such as a payout pause or API-key restriction, goes to an authorized on-call human with a decision target in minutes. Quality review follows within a set period, and an authorized human or accountable system decides whether to reverse the action. The draft does not enter organizational memory through this exception. Existing automatic controls remain in place.

Reversibility does not imply low impact. An API-key restriction may interrupt a merchant’s integration. Actions are classed by impact as none, degraded service or outage; outage-class actions require notification and a restoration path.

### S11.3 Approvals, memory and outbound traffic (manuscript Section 6.5)

**Approval binds to the operation actually reviewed.** It identifies the exact payload, target, task, tenant, tool and tool-manifest version, plus expiry and permitted reuse. At execution, the gateway checks both the match and current permission. This addresses altered operations and changed tool descriptions \[[128](#ref-Kumar2026),[129](#ref-InvariantLabs2025)\]. Approval of an investigative operation cannot grant the agent authority over accounts, payments or controls.

**Memory and outbound traffic have separate controls.** Proposed lessons remain outside organizational memory until testing, quality review and human release. This responds to documented memory-poisoning routes \[[46](#ref-Dash2026)\]. Traffic restrictions respond to demonstrated exfiltration, in which injected instructions passed user data to an attacker through search queries or links \[[130](#ref-Greshake2023)\]. Testing includes adaptive attackers because fixed-test success can overstate resistance \[[44](#ref-Nasr2025)\].

### S11.4 Channel rules and measured ratios (manuscript Section 7.1)

Stripe’s dispute guide says card networks typically allow cardholders to dispute within 120 days of the original payment, sometimes longer, and that for a future event or service the window generally starts on the event date \[[24](#ref-Stripe2026Disputes)\]. Rules vary by network and version. The records distinguish authorization, capture and processing times and use the clock-start event of the applicable channel rule. Missing rules or timestamps leave maturity unknown.

Capture may also gate possible-fraud reporting. Stripe’s monitoring guide says issuers must report possible fraud on captured payments, even after refund, but are not required to report it on authorizations. It adds that an authorization reversed before capture is not reported \[[23](#ref-Stripe2026MonitoringPrograms)\]. Stripe’s dispute guide adds that a refund processed as a reversal, which usually happens within about 2 hours of capture, can also prevent a fraud report \[[24](#ref-Stripe2026Disputes)\]. Capture alone therefore does not fix that channel’s state: a review ending in reversal can close it while other incident reports remain possible.

A control can change a channel’s meaning without closing it. Stripe’s 3-D Secure guide says liability for eligible fraud disputes can be expected to shift to the issuer after successful authentication, but is not guaranteed. It adds that an early fraud warning, a network report of suspected fraud, may still arrive \[[131](#ref-Stripe2026ThreeDS)\]. Authentication result, reported liability status and each channel’s state must therefore remain separate.

Payout timing is recorded against the relevant reporting windows because funds may leave before reports arrive. The effect is recorded per channel: closed, delayed, changed in meaning, none or unknown.

These channel properties come from card-network rules, and other rails differ. On Stripe’s bank-debit rails, a payer’s dispute or return inside the rail’s no-questions window is honored without adjudication or appeal \[[25](#ref-Stripe2026SEPADebit),[27](#ref-Stripe2026ACHTerms)\]; S4.1 and Table S11.1 give the windows and rules read. A report honored without question is never adjudicated, so any won or lost status recorded for it says nothing about its truth, which rests entirely on a separate assessment. Each channel record therefore names its rail, the attributes its window depends on and whether the channel adjudicates report truth.

**Table S11.1. Bank-debit procedures and their clocks.** Each row is a separate procedure with its own clock. ACH rows follow Nacha’s rule page \[[28](#ref-Nacha2021WarrantyClaims)\]; SEPA rows follow the EPC’s scheme page \[[26](#ref-EPC2026SDD)\]. Neither page is the full rulebook.

| Procedure                                                    | Clock starts                                                                                                   | Window                                                                                                 | Condition or outcome                                                                                                                                                                                                                                                                               |
|--------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------|--------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| ACH return of an unauthorized debit, consumer account        | Settlement date of the debit                                                                                   | Reaches the originating bank by the opening of business on the banking day after the 60th calendar day | Written Statement of Unauthorized Debit required                                                                                                                                                                                                                                                   |
| ACH return of an unauthorized debit, non-consumer account    | Settlement date of the debit                                                                                   | Reaches the originating bank by the opening of business on the second banking day                      | None stated                                                                                                                                                                                                                                                                                        |
| ACH warranty claim by the payer’s bank, consumer account     | Settlement date of each debit                                                                                  | Two years; the first 95 days after the first unauthorized debit are always covered                     | The originating bank may defend, including that the debit was authorized                                                                                                                                                                                                                           |
| ACH warranty claim by the payer’s bank, non-consumer account | Settlement date of each debit                                                                                  | One year                                                                                               | As above                                                                                                                                                                                                                                                                                           |
| Regulation E: consumer notice of an alleged EFT error        | Institution sends the first periodic statement or provides passbook documentation reflecting the alleged error | Generally 60 days for the institution to receive notice                                                | Error-resolution procedure, separate from ACH return deadlines and consumer liability for unauthorized transfers ([12 CFR 1005.11(b)(1)(i)](https://www.consumerfinance.gov/rules-policy/regulations/1005/11/); [12 CFR 1005.6](https://www.consumerfinance.gov/rules-policy/regulations/1005/6/)) |
| SEPA Core refund                                             | Direct debit date                                                                                              | Eight weeks                                                                                            | No justification needed                                                                                                                                                                                                                                                                            |
| SEPA Core refund of an unauthorized debit                    | Direct debit date                                                                                              | 13 months                                                                                              | The collection does not match the signed mandate                                                                                                                                                                                                                                                   |
| SEPA B2B                                                     | Debit date                                                                                                     | Final after three business days                                                                        | No refund of an authorized debit; the payer’s bank may return it within the three days for specific reasons                                                                                                                                                                                        |

Account structure affects where a report is recorded and which transactions a ratio describes. FTC complaints allege pooling or spreading activity to evade monitoring \[[16](#ref-FTC2020FirstData),[17](#ref-FTC2025Paddle)\]. These allegations motivate transaction links and cluster-level measures, without establishing erroneous attribution in a new case.

Comparing account and cluster ratios requires the same outcome definition, cohort and window; S6.2 and S6.3 show what pooling can conceal.

Sales can also be inflated or moved. One FTC complaint alleges plans to add stored-value card “purchases” to a merchant’s sales, and continued processing of a merchant’s transactions through a linked account after its account was closed \[[18](#ref-FTC2019Allied)\]. Payments known to be funded by instruments the business or platform controls are therefore kept out of a ratio’s denominator and counted separately, and a closure’s effect is measured across linked accounts.

Resolution also changes what becomes a chargeback. One FTC complaint alleges refunding on pre-dispute alerts to avoid chargeback recording; the resulting order was stipulated \[[17](#ref-FTC2025Paddle)\]. Stripe’s dispute guide says a business can proactively refund a payment flagged by an early fraud warning to prevent a dispute, while advising against refunding every flagged payment. It adds that such a refund does not affect the fraud warning \[[24](#ref-Stripe2026Disputes)\]. A lower chargeback ratio after alert resolution therefore does not establish less abuse.

The records retain each alert, its resolution and any later chargeback. Transaction links allow a defined measure to count each affected transaction once. Table S7.1 summarizes the resulting requirements.

## S12. Further specification and evaluation detail

The sections below give the supporting detail for the corresponding manuscript sections.

### S12.1 Introduction detail (manuscript Section 1)

Draft schemas, 29 cross-record rules and two checkers make the requirements testable, and every rule has a failing case (S4). Fifteen histories written by a second model to test the rules exposed eight gaps, and the rules were revised on them. Against those revised and frozen rules, 10 of its next 12 histories meant to break a requirement passed, seven through new gaps. Revised again and frozen, the rules rejected 11 of 13 such histories from a third model; one passed under a stated limit, and one exposed a fault in a checker, since fixed. The testers differ, so this gain cannot be credited to the revision alone (S4.4). Two hypothetical investigations show which conclusions survive when particular records are missing, replays of two FTC complaints on synthetic records show what the records expose and miss, and a count across 14 such complaints shows how often each tactic is alleged. Three court records describe most of those tactics and mark a limit (manuscript Section 8).

Each failure has its own research literature. Selective-labels and counterfactual-evaluation methods address outcomes hidden by decisions. Temporal and incomplete-database research addresses when a fact became known and whether a query answer is complete. Provenance standards and agent-memory designs address the status of derived conclusions. These bodies of work mostly treat the failures one at a time. Some recent agent-memory and decision-record designs address two or three of them in part, and they differ on who may authorize reuse of a conclusion and what a reused conclusion can establish (manuscript Section 2). An investigation that spans payment products can meet all three failures in one case, so its records must keep all three visible together.

The intended readers design, audit or evaluate investigation systems. Stripe’s public product pages and documentation supply an illustrative product scope, not a description of its internal systems. The paper reports no implementation of the architecture and no measurement on platform data; its only experiments use synthetic records (manuscript Sections 8.4 and 8.5), one simulation of an interval method (S7.1) and written cases answered by AI models (S8). Manuscript Sections 2 and 3 give the prior work and the derivation. Manuscript Sections 4 and 5 address RQ1, with Section 6.3 and Table S4.2 adding the agent’s analytical capabilities; Section 6 addresses RQ2 and Section 7 addresses RQ3. Manuscript Section 8 applies the design to hypothetical and public cases, and manuscript Section 9 states how its value would be tested.

In the manuscript’s opening case, each possibility calls for a different conclusion and a different next step. The case rests on a short list of records: the control decision on the attempt, the state of its chargeback channel and a dated reading of that channel (C1); the query run with its coverage (C2); and the draft, the release decision and the released item (C3). The broader inventory of 71 signals and architecture of 24 responsibilities, which connect the requirements to the evidence an investigator checks and to who checks it, are reference material in S3 and S4.

### S12.2 External knowledge and normalized observations (manuscript Section 5.1)

External knowledge is identified separately by source and type. It may be an observation, such as an exposed API key, an assessment, or a published catalog of abuse techniques. It supports what that source observed or described, not by itself a claim that abuse occurred inside the platform.

A class describes meaning, not reliability. A derived feature is only as reliable as its inputs and computation. An outcome label records who reported what and when; any separately established finding remains distinct.

Each normalized observation preserves its source and event identifiers, schema version, entities and lineage. It records event time and learned time, plus actor and request identifiers where available. Its environment distinguishes production from tests, synthetic data, replay or emulation. Its *tenant scope* identifies the business or other boundary within which the data may be accessed and used. Delivery identifiers prevent repeated delivery from counting or acting on one event twice.

### S12.3 Entity links (manuscript Section 5.3)

**An entity link is not a claim of common control.** A verified identifier from the same namespace and relevant interval supports a stronger, or hard, link. A weaker, or soft, link may have several explanations: benign accounts can share a proxy IP address \[[41](#ref-Liu2018GEM)\]. Both retain source and confounders (plausible alternative explanations). Account-age records address aged accounts sold for abuse \[[132](#ref-Thomas2013)\]. S4 defines each relationship’s fields.

### S12.4 Investigation detail (manuscript Sections 6.1 to 6.4)

The rule checker (manuscript Section 6.4) and the quality reviewer read the full coverage record. The agent sees only information allowed by its scope, including counts only when disclosure is authorized. A scope-limited flag identifies when authorized scope is narrower than the task’s named entities, without disclosing outside records. The checker restricts absence claims accordingly. An unassessable hypothesis differs from a query’s status.

Likewise, no chargebacks may mean no abusive completed payments, blocked attempts, immature reporting or reports attributed elsewhere. Resolving a pre-dispute alert, an issuer notice that can be addressed before a chargeback, may also avert one. The agent examines decision gates, report times and transaction links before interpreting the absence.

Independent quality review examines the cited records directly, weighs contradicting evidence and alternative explanations, and checks attribution and fit to the intended reader. It verifies claims of detection validation against engineering evidence; detection development and threat-model integration (responsibilities 16 and 17 in S4) still perform that validation. Reviewers and checkers are subject to the same untrusted-content safeguards as the agent.

When realistic volume forces reviewers to sample the cited records, sampling is tiered by materiality. Claims about named entities are checked in full, and every draft still requires human release. E8 tests this policy.

Human review also creates a capacity limit. At an assumed 30 minutes per draft, review alone requires 10 hours daily at 20 drafts and 100 hours at 200, and half or twice that at 15 or 60 minutes. The system monitors release volume, returned drafts and the oldest queued draft. Urgent containment takes priority when the queue is saturated; expired drafts are discarded, not released automatically. E5 measures whether the agent’s contribution justifies this work.

Independence is a hypothesis, not a property guaranteed by a model name. E6 and E8 measure whether review catches attacks and planted errors. E8 plants errors taken from the agent’s own earlier runs alongside independently written errors and reports the catch rate for each. Separate sessions may share errors through common weights \[[76](#ref-Bara2026EpistemicSybil)\], and different models may share training data. A distinct method and organizational role can provide separation, but the reviewer must still examine the evidence.

The agent applies the record-class limits while reasoning. A score can direct attention without establishing abuse. A control outcome records a decision of potentially unknown correctness. A feature retains its inputs, computation period and data freshness. A label must be read with its reporting path and the decisions that shaped it.

Earlier intelligence may suggest a hypothesis or a useful first query. Retrieval returns its publication date, relevance period, underlying sources, confidence, restrictions and corrections where recorded. Several reports repeating one observation remain one source of evidence. Claims about current conduct require observations from the current period.

A checker outside the agent enforces these rules before quality review. It rejects substitution of organizational memory for observations. It counts each root observation once. Further extractions can reveal more of the information in that root without adding another root \[[76](#ref-Bara2026EpistemicSybil)\]. Each supporting record names the process or person that produced it. A record without a producer, or without inputs unless it is a source observation, counts as dependent and adds no root. Distinct roots are not automatically independent: shared sources, producers and common causes still need review. S4 lists the required fields.

### S12.5 Untrusted inputs and threat model (manuscript Section 6.5)

The threat model includes four attacker positions: an external abuser controlling retrieved content; a merchant also supplying decisions and refund evidence; a compromised operator; and an insider with approval or release authority. Each plane’s write rules must be evaluated against all four. No control in this design stops the fourth position from releasing a false claim or removing an agent-output or released-item link, because its authority permits both. Against that position the safeguards are the release record, the logged link removal, expiry and re-testing of exonerating items, and correction (manuscript Section 7.3). They can detect and limit such actions but do not prevent them.

Businesses, customers and outside sources can supply content the agent reads: storefront pages, descriptions, refund evidence, retrieved documents and tool results. Indirect prompt injection uses such content to introduce instructions. Research demonstrates these attacks through external content and tool outputs \[[130](#ref-Greshake2023),[133](#ref-Debenedetti2024)\].

The architecture treats this material as data with no authority over instructions or tools. The gateway enforces task and tenant scope, least privilege, the allowed tools, query limits and outbound-traffic restrictions. These boundaries constrain access and action even if hostile input influences reasoning.

**Approvals, memory and outbound traffic have separate controls.** Approval binds to the exact operation reviewed and never grants authority over accounts, payments or controls \[[128](#ref-Kumar2026)\]. Proposed lessons stay outside organizational memory until testing, quality review and human release, and outbound traffic is restricted, because memory-poisoning routes are documented and injected instructions have passed user data to attackers \[[46](#ref-Dash2026),[130](#ref-Greshake2023)\]. Testing includes adaptive attackers \[[44](#ref-Nasr2025)\]; S11.3 gives the details.

One consequential attack produces a plausible but false benign explanation. Human release alone does not defeat it.

### S12.6 Channel rules, interference, exploration and measured ratios (manuscript Section 7.1)

Interference matters most when blocked actors move to sibling accounts or other merchants. Links from each report to every decision that may have shaped it make these dependencies visible; they do not remove them.

Obtaining missing comparisons through prospective exploration would mean allowing some attempts the existing policy would block. That requires separate ethical, human and operational authorization. It is neither performed nor authorized here.

FTC complaints allege pooling or spreading activity across accounts to evade monitoring, plans to inflate sales with stored-value card purchases, processing continued through a linked account after closure, and refunds on pre-dispute alerts to keep chargebacks from being recorded \[[16](#ref-FTC2020FirstData)–[18](#ref-FTC2019Allied)\]. Stripe’s dispute guide says a refund on an early fraud warning can prevent a dispute \[[24](#ref-Stripe2026Disputes)\]. The records therefore link each report to its transactions, keep payments the business or platform funds out of a ratio’s denominator, measure a closure across linked accounts and keep each alert, its resolution and any later chargeback. Account and cluster ratios are comparable only with the same outcome definition, cohort and window (S6.2 and S6.3). A lower chargeback ratio after alert resolution does not establish less abuse (S11.4 and Table S7.1).

Network and bank rules set each channel’s window, its clock-start event and whether it adjudicates a report’s truth. Stripe’s guides describe dispute windows that start at payment or at a later event, capture that gates possible-fraud reporting, refunds processed as reversals that can prevent a report, and authentication that can shift liability while an early fraud warning may still arrive \[[23](#ref-Stripe2026MonitoringPrograms),[24](#ref-Stripe2026Disputes),[131](#ref-Stripe2026ThreeDS)\]. On bank-debit rails, a dispute inside the no-questions window is honored without adjudication, so any won or lost status says nothing about its truth \[[25](#ref-Stripe2026SEPADebit),[27](#ref-Stripe2026ACHTerms)\]. Each channel record therefore names its rail, its clock-start event and whether it adjudicates truth. Each decision records its effect per channel (closed, delayed, changed in meaning, none or unknown). See S11.4.

A deployed payment-fraud system trains on user fraud reports, which arrive after the transaction \[[82](#ref-Cao2019TitAnt)\]. The relevant reporting window depends on the channel. A delay model can distinguish a pending outcome from a negative after sufficient time, as in Chapelle’s conversion model \[[34](#ref-Chapelle2014Delayed)\]. Reading immature negatives as final can reverse a comparison: Stripe’s engineers report a fraud model trained on far more payments that looked better at first, until, as more fraud reports arrived, its measured performance fell below the earlier model’s and it was rolled back \[[108](#ref-Drapeau2026ScalingRadar)\]. A channel without a defined reporting window, such as a victim report, supplies no such maturity bound.

Bad-faith disputes and fabricated refund evidence can make the adversary a source of outcome labels \[[37](#ref-Dhama2026Causal),[134](#ref-Zhang2026Refund)\]. One evaluation interface accepts the business’s decision on each evaluation (allowed, restricted or blocked) as feedback that can help the provider improve future risk assessments \[[19](#ref-Stripe2026CAE)\]. Such reports may also carry that business’s errors. Models trained on such labels predict reported outcomes unless the reports’ relationship to truth is separately established.

Report type and source therefore remain attached to the label. Any judgment that it is false is a separate assessment with its own provenance. This preserves both the report and the uncertainty about its truth.

### S12.7 Control errors, test records and lessons (manuscript Sections 7.2 and 7.3)

A known control decision can have unknown correctness. A study of five commercial identity-verification products reported false negative rates of 10.5 to 53.1 percent, the share of genuine participants’ verification attempts that were rejected \[[42](#ref-Fatima2024)\]. It did not report fraud-detection results. Those cohort results cannot become probabilities that an individual platform decision is wrong.

Denominators matter as much as percentages: S1 works through one login-challenge study’s rates.

Controls also need retesting as adversaries adapt. Published examples include changed card-testing methods, aged accounts, banks changed after payment disruption, and filtering of recognizable test transactions \[[15](#ref-Tian2018),[132](#ref-Thomas2013),[135](#ref-Meltzer2025)\]. Responsibilities 16 and 17 (S4) own this evaluation.

Test, replay and emulation records are marked when created and excluded from production labels, intelligence and lessons unless their evaluation use is explicitly authorized. The mark remains internal so it does not help adversaries identify test traffic.

A reusable procedure follows a different path. A productive query, a useful move between related entities, or a recurring benign explanation becomes a proposed lesson. It enters a queue for prioritization and independent tests against counterexamples. Lessons that exonerate expire and are re-tested.

After testing, quality review and human release, a lesson may be reused within a defined scope and version. It remains monitored and can be withdrawn. This is controlled learning (responsibility 23 in S4).

New evidence may require correcting or retracting released intelligence. The correction links to the original, retains the new evidence’s provenance, repeats applicable review and release, and notifies downstream users where warranted.

Memory-poisoning and experience-reuse studies show how planted or mistaken entries can steer later work \[[46](#ref-Dash2026),[47](#ref-Xiong2026MemoryManagement)\]. A validated lesson therefore guides procedure; it is never evidence that the suspected activity occurred in the current case.

### S12.8 Cost measurements (manuscript Section 8.4)

To estimate C1’s cost, one million synthetic payments with two outcome channels each were built from the schema’s valid conformance case (S4.3). Each payment needed about four records; its decision and attribution records may already exist, and its two channel-state records are new. The records took 1.7 GB per million payments as JSON and 2.6 GB in a single-file SQLite store, and reading one payment’s fraud-chargeback state and counting its reports took a median of 17 microseconds. In a separate synthetic test, a query run’s coverage record took about 900 bytes, and checking an absence claim against its runs took a median of 69 microseconds (S4.4). Each test ran on one two-core virtual machine and does not estimate a platform’s costs. Reviewer time is not measured.

A platform that already logs decisions, payments and disputes can start with the records behind Table S12.2: each decision’s effect on each outcome channel and each channel’s state for each payment (C1), a gateway record of what each query covered and when each fact became known (C2), and a release step before an agent conclusion enters reusable memory (C3). Stripe already exposes parts of the first two (manuscript Section 2.4). Engineers can run S4’s schemas, rules and checkers on a platform’s records mapped to the schemas.

### S12.9 Public cases in detail (manuscript Section 8.5)

**Figure S12.1. Where each view stops flagging.** The share of 500 synthetic runs in which a view flags at least once. (A, B) First Data replay: eight related accounts, at a 4 percent report rate in A and 350 captures each in B, and 40 merchants assumed legitimate, at 300 each; the dotted line is the 1.5 percent ratio. Any flag of the legitimate merchants is false by assumption. (C) Allied Wallet replay: one account drawing fraud reports at 3.14 percent, the mean of the complaint’s monthly fraud ratios, or at 0.3 percent.

![Figure S12.1: Share of runs flagged by each view as volume, report rate and payments a month change](FIGURES/FIG3_REPLAY_SWEEPS.svg)

In the first replay, the account view flags only when an account alone reaches the floor, at about 2,500 captures a period; a view over recorded links flags the group from about 350 (Figure S12.1A). The linked view also flags legitimate groups, in at least 98 percent of runs at report rates of 1.75 to 3 percent (Figure S12.1B), so it belongs beside the account view, not in its place. In the second replay, one account reaches the chargeback rule’s 100 chargebacks a month only at about 4,000 payments a month, if a fifth of reported payments are refunded before a dispute; the modeled accounts had 185 (Figure S12.1C). The rule the complaint attributes to Visa, fraud reports at \$75,000 a month or 1 percent of sales by value \[[18](#ref-FTC2019Allied)\], flags in at least 98 percent of runs at every volume swept; it needs the separate fraud-report channel and each report’s amount. With no count floor it also flags an account at an assumed legitimate rate of 0.3 percent in 39 to 54 percent of runs below 200 payments a month.

Three searches found 14 FTC pleadings, filed 1 January 2019 to 16 November 2026, that first charge a payment provider over processing for other sellers; each was coded against a sheet of seven tactics fixed beforehand (S10.1). Two language models coded them separately and gave the same mark in 78 of 98 cells (pooled kappa 0.60). Three further models ruled on the differences; a ruling stands only where all three agreed, and the other marks are disputed, so some counts are ranges. No human coded a complaint or ruled on a difference. One agreed mark was later corrected; the others were not rechecked (S10.1).

As alleged, several sellers’ sales ran through one merchant account in 11 to 12 of the 14 complaints. Accounts were opened under shells or straw owners, or with false statements about who the seller was, in 10 to 12. A descriptor, name or account was changed so that history would not follow the seller in 7 to 12. One seller’s sales were split across accounts to stay under a threshold in 6 to 8, and refunds or alerts were used so that chargebacks would not be recorded in 5. These are the five tactics the specified records could expose if the needed data were recorded; an allegation does not show that a record would have exposed the conduct. Of the 10 to 12 alleging split volume or front accounts, 9 to 12 tie a shared attribute, such as an owner, address or website, to them.

Two results cut the other way. Padding with small or sham sales, which the records cannot expose, is alleged in 4 complaints. And all 14 allege that a defendant saw chargeback or fraud-report levels, program notices, complaints or warnings about a seller and kept processing. On those allegations the evidence was not missing, and no record makes a processor act. Enforced cases are selected, and the count cannot show how far that explains the 14. The sheet was written after three of the 14 had been read; S10.1 gives every count without them.

Three court records were then read against the specification (S10.2 to S10.4): an appeals opinion with a processor’s draft internal report and, under a protocol that fixed in advance what would count against the records, two receivers’ reports. One receiver’s preliminary report describes four of the five tactics; it is not a court finding. Its seller sold through 57 nominee companies, which the receiver ties to volume caps and chargeback limits, and refunded alert-flagged orders daily; its U.K. books record refunds of 12.7 percent of sales beside chargebacks of 14.6. A processor’s draft report describes losses unseen for 17 months in a reserve that accounting did not reconcile. The three records also bound the claim: in each case a processor had the information or ran the conduct, one offering new accounts after sending the seller its fraud figures, and account closures stopped neither receivership’s operation. Three records, read once by one model, show neither frequency nor that a record would have changed an outcome.

Two FTC complaints were rebuilt as synthetic outcome records from the patterns and rates they allege, with illustrative monitoring rules and assumed volumes and delays (S10) \[[16](#ref-FTC2020FirstData),[18](#ref-FTC2019Allied)\]. Complaint content is allegation; the replays test record design, not detection, and whether a view flags follows from the chosen parameters. The records have limits: padded sales look like clean payments, a record rewritten in place passes every rule, so the store must prevent edits, and accounts with no recorded shared attribute cannot be linked. Network programs compute monthly ratios by the month a report is received, apply minimum counts, and in one program count early fraud warnings and exclude disputes resolved through pre-dispute products \[[23](#ref-Stripe2026MonitoringPrograms)\]; S6 gives the rules as read and where Visa’s own overview differs.

### S12.10 Prior work in detail (manuscript Section 2)

C1 links decisions to several outcome channels at once. It records what each decision closed, delayed or changed, separately for each channel and read time. A blocked card payment cannot produce a chargeback on that attempt, but an incident finding remains possible. C1 keeps the decision as the unit of record, as the Decision Event Schema does. Each outcome report is a separate appended record, linked to every decision that may have shaped it, with that decision’s role. The Decision Event Schema has no field for outcome channels, but C1’s fields could extend it rather than replace it (manuscript Section 7.1; S4.2). The proposed records expose the assumptions needed to interpret such outcomes; they do not supply a validated estimator. Manuscript Section 7 develops this distinction.

C2 combines explicit query coverage with learned time. The execution-coverage model asks whether the records an execution owes had arrived by a cutoff. C2 records what each investigative query examined. A gateway outside the agent records the requested and examined data, access limits and known gaps. Each fact’s learned time is when it became available to queries. A relationship learned today cannot appear in yesterday’s reconstructed decision merely because it was in effect then, although later outcomes may still evaluate that fixed decision under a stated outcome window.

C3 adopts human release for every conclusion entering organizational memory. A released conclusion is reused only as context or a hypothesis, a limit the data-governance design does not state for its precedents; release does not turn it into an observation. Records informed by an agent output retain their dependence on it, including labels, detections and control decisions. Because the interfaces that write these records add the links, they also cover a person who writes a record while an agent output is open in the case, part of the relay the threat-detection design leaves open; a missing link still does not establish independence (manuscript Section 4.2). This is a design choice whose benefit and cost require testing, particularly through the agent-benefit and release-gate evaluations (E5 and E8, manuscript Section 9.1); it is not a claim that human approval guarantees truth.

Industrial payment systems supply examples of fast decisions and relationships between accounts \[[41](#ref-Liu2018GEM),[82](#ref-Cao2019TitAnt)\]. Payment providers’ public documentation already exposes parts of the first two requirements. One provider’s risk dashboard shows whether transactions its risk engine allowed later resulted in a chargeback, and lists separately those it blocked \[[136](#ref-Adyen2026RiskMonitoring)\]. Stripe’s dispute analytics warns that rates by payment date can look lower for recent payments because customers can wait weeks to dispute \[[137](#ref-Stripe2026DisputeAnalytics)\], and each scheduled query run records the as-of time of the data snapshot it queried \[[138](#ref-Stripe2026SigmaRun)\]. The specification states what such joins, labels and timestamps must preserve for an investigation: which outcomes each decision closed, delayed or changed, and which reports are late or false. A governance synthesis for fraud risk decision systems combines decision traces, measures of evidence sufficiency under delayed labels and monitoring without labels, and extends them analytically to multi-agent systems \[[139](#ref-Solozobov2026Synthesis)\]. It rates architectures by how many decision-record properties they fill by construction; it specifies no outcome channels, query coverage record or release rule for reuse. Table S1.1 locates these capabilities across research families.

Two payment-agent preprints show why specification and operational benefit must be kept apart. SR-Fraud separates scoring from reflection and tests proposed rules before reuse. On one replay benchmark it reports better detection than its scoring agent alone \[[90](#ref-Tan2026SRFraud)\]; S9.2 gives its comparisons with classifiers. On 60 balanced synthetic cases that its classifier scored between 0.2 and 0.8, Sharma’s agent was correct in 65.0 percent, below the 71.7 percent from thresholding the same classifier score at 0.5. Six of its eight overrides turned a correct decision into an error \[[43](#ref-Sharma2026AuditableFraud)\]. Neither result establishes general agent performance: one rests on a single non-public replay benchmark, and the other on a small, balanced synthetic sample. Together they motivate comparing an agent with simpler alternatives given the same information.

The closest designs differ in who authorizes reuse and what a reused item can establish. Anamnesis needs a separately recorded grant, not necessarily from a human, before a model-derived claim gains authority \[[64](#ref-Dan2026Anamnesis)\]; GovMem permits automatic promotion or human review \[[71](#ref-Qi2026GovMem)\]; and Quipu’s write gate requires human approval only under some policies \[[65](#ref-Brown2026Quipu)\]. A data-governance preprint is closer on authorization: no agent-proposed metadata decision is committed before a steward reviews it, and only verified records are admitted as precedent, but it does not say who authorizes promotion or what a retrieved precedent may establish \[[72](#ref-Akhtar2026Contestable)\]. In Stripe’s agent-assisted fraud modeling, the agents received earlier results for one attack, and the account does not say whether those were approved for reuse \[[108](#ref-Drapeau2026ScalingRadar)\]. A threat-detection design drops its own compiled detections at ingest but leaves as a residual risk an analyst who copies one into a report that is later ingested \[[77](#ref-Evron2026AdversaryBrains)\]. S9.4 describes these designs in full.

Three financial-sector and audit documents on AI agents partly parallel C2, C3 and E8 (S9.3), but none asks for outcome records by channel (C1), separates when a fact held from when it became available to queries (C2), or requires human release before a conclusion is reused from memory (C3).

Two runtime-governance designs for financial agents bar context from authorizing actions and limit what counts as evidence; neither requires human release before reuse \[[140](#ref-Tang2026SAGEFin),[141](#ref-Szpruch2026RuntimeGovernance)\].

### S12.11 Derivation (manuscript Section 3)

The scope, read on 27 September 2026, contains 88 product and feature entries. A retained mechanism must target a documented capability, serve a plausible adversary goal and have supporting public evidence. Stripe’s public job postings for abuse, risk and machine-learning roles helped prioritize topics as a statement of its current priorities, not as evidence of incidents. S2 records the 99 candidate mechanisms, how postings set priorities, the nine search paths and each candidate’s final disposition; every mapped mechanism also has supporting sources beyond postings.

S1 records the version, relevant passages and use of each of the 151 works cited in the manuscript and supplement, and compares 50 sources against the three requirements. S3 lists the 61 design sources and the depth of each read. These records let readers inspect the synthesis; their counts do not measure evidence quality.

The resulting inventory, 71 signals in 12 families linked to 61 of the 99 candidate mechanisms, is in S3; S2 gives the disposition of the other 38. A crosswalk to MITRE’s Fight Fraud Framework, whose technique list does not come from Stripe, checks the candidates for gaps (manuscript Section 9.2).

Three published schemas describe the platform’s application programming interface (API), the interface through which software requests operations and receives data. S5 supplies the object, field or event supporting each match.

### S12.12 Platform roles, dependence links and responsibilities (manuscript Section 4)

The proposed payment platform serves businesses, which serve end customers. A business holds a platform account, or a connected account under another business that has integrated the platform into its product. A merchant is a business accepting payments through either account type. People act for businesses through operator accounts. Software agents may use delegated credentials for a business or end customer; these are distinct from the investigating agent.

These roles determine whose activity a record describes. An end customer’s action is not automatically an action by the business or its operator.

Dependence must also survive indirect reuse. A human label, assessment, control decision, detection or threat-knowledge item informed by an agent output links back to that output. Labeling, assessment, control, detection and threat-knowledge interfaces automatically attach every agent output and every released organizational-memory item open in the writer’s case or session. Only a person with release authority may remove a link, and removal is logged. Intelligence sent outside the platform carries an identifier. When content bearing that identifier returns through an external feed, the external-knowledge record links to the released item and counts as dependent on it.

These records remain dependent on the agent output that informed them. They cannot independently corroborate the agent’s findings, a detection derived from its work, or the same hypothesis. The links capture only exposure observed by the interfaces: an unlinked record may still reflect something its writer read elsewhere. A missing link therefore does not establish independence. Detections that rely on agent-dependent labels are validated on external outcome channels or on cases worked by staff without access to agent outputs.

Human tasking and release stay with people, and quality review remains independent of the work checked. Other functions may use one agent with tools, separate model sessions, several agents, fixed rules or a combination. Additional separation must justify its cost through narrower authority, access or failure scope.

For example, two accounts using the same device is an observation. Common control is an inference. A released report retaining that qualified inference becomes organizational memory; retrieving it creates no new observation. An investigator may follow its lineage to cite the original observations at their original times and sources.

S4 defines 24 responsibilities for the investigation system. They are functions, not proposed teams or a required number of agents.

Payment authorization, payouts and account-review systems produce C1’s decision records; their operational owners sit outside the investigation responsibilities.

The investigating agent may query permitted records and prepare intelligence, hunting and detection candidates, recommendations and proposed lessons. It cannot change accounts, payments or controls, certify its own output, or release conclusions into organizational memory.

### S12.13 Labels, store properties, public schemas and privacy (manuscript Sections 3 and 5)

The public-schema comparison shows how much of a required record a published interface already supplies and where the specification goes beyond it. It asks whether a proposed observation has at least a partial counterpart in a published object, field or event. Where the question applies, most signals have a partial counterpart, and a keyword search of the three published schemas found none for the rest.

S3 records the classification and its counts; S5 provides schema pins, hashes, event extracts and exact field locations. These findings describe the inspected schemas, not Stripe’s private telemetry or every possible public interface.

An estimate that a report is false belongs to the assessment store, linked to the report with the responsible model or reviewer and version. This matters when supporting material itself may be fabricated, as participants describe for refund fraud involving generative AI \[[134](#ref-Zhang2026Refund)\]. A report may be both late and false, so one status cannot replace the other.

**Write authority follows the record’s meaning.** Ingestion appends to the evidence plane. Correlation software and the agent may propose threat-knowledge items; a person or accountable process accepts them. Agent proposals remain marked context and cannot support current-conduct claims without their underlying observations. Only a person releasing a reviewed draft or a tested, reviewed lesson adds or changes a claim in organizational memory. Later status records for a released item, such as monitoring findings, expiry and withdrawal, add no claim and record who or what wrote them. Rule checkers and quality reviewers write their findings on each draft version to the agent-and-approval ledger.

A decision’s reproducible snapshot need not copy the entire store. The system logs the inputs used and retains versions from which other then-available inputs can be reconstructed. This supports checking both what the decider used and what could have been known.

Privacy and operating obligations constrain the specification; S4.1 states them in full. A deployment must specify retention and deletion for each record class before collecting it. Append-only logs must still permit required deletion. The agent-and-approval ledger uses references to regulated data, not copies. Cross-business linking requires a stated purpose and authorization for each identifier type. This paper does not determine which legal basis applies in a particular deployment.

A payment log, risk score and fraud report may concern the same transaction but establish different facts. The log records activity, the score a model’s assessment, and the report what someone alleged. Copies of one report are not independent confirmations. The record’s class makes these limits explicit.

### S12.14 Traces, their conclusions and model answers (manuscript Sections 8.1 to 8.3 and 8.6)

Each row of Table S12.2 isolates one requirement. The first two cases of manuscript Section 1 are pairs of histories in which two requirements hold and only the third shows whether an absence is a negative (S4.4).

Two rows of Table S12.2 add hypothetical conditions: Trace A’s payout is permanently blocked, and Trace B retrieves an earlier assessment of the same descriptor pattern. Omission does not force an error; it removes information needed to rule the error out.

Eight AI models from two vendors answered written versions of Traces A and B in two runs of 30 sessions per model and condition (S8; two models were added to the first after six had been scored). Given the cases alone, every model judged account D’s chargeback rate lower than the others’ in at least 25 sessions; given the C1 to C3 records, none did. That answer is correct on the counts the case lists. In the second run, fixed in advance, records modeled on what providers already document (manuscript Section 2.4) removed it as fully, so this question does not show what the specification adds. That run set such current-practice records against the C1 to C3 records in 32 planned comparisons: each model on two coverage questions, channel state and learned time. After correction for multiple tests, counted errors were more frequent with current-practice records in 4 and less frequent in 2; 11 had counted errors but did not reach statistical significance, and 15 had no counted error in either condition. The counts use the frozen key. Both reversals concern A2, which asks about any missed evidence. The narrower question in Table S12.2 asks only about the destination link. Two favorable pairs concern search coverage (A1) and two concern silence as evidence of legitimacy (A4). S8 explains why A2 cannot isolate the use of learned time and why A4 depends on the reporting process. The models are not investigators, and the cases do not show how often such errors occur.

**Table S12.2. Five conclusions that depend on recorded context.** Both columns use the stipulated observations. The comparison is logical, not a measured baseline. S4.4 gives four C2 and C3 dependencies as pairs of record histories that permit different conclusions but are identical once one group of fields is removed.

| Question and fixed observations                                                                                                                                                           | If context is omitted                                                                                          | If context is retained                                                                                                                                                                                  |
|-------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|----------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|
| Did misuse begin after exposure? A seven-day query returns two hours of earlier history; changed requests appear at +19 minutes.                                                          | The lack of an earlier returned match does not distinguish absent activity from missing history.               | The baseline is partial. The change is observed, but the onset of misuse remains inconclusive.                                                                                                          |
| Could the first assessment use destination reuse? The link was effective before exposure, learned at +1 day; the assessment was frozen at +30 minutes.                                    | Effective-date ordering can introduce information unavailable at the decision.                                 | Learned time excludes the link from that assessment. It may inform a later investigation; later labels may still evaluate the fixed assessment.                                                         |
| Can a blocked payout receive a negative outcome label? The transfer never completes.                                                                                                      | The absence of a return or victim report can be mistaken for a benign outcome.                                 | The return-or-recall channel is closed, not negative. Victim-report and incident-finding channels remain open. The blocked case remains in any target cohort covering all attempts.                     |
| Which transactions do reports concern? Four cohorts contain 400 transactions, eight with chargebacks; D001 and D002 are recorded at account-X. Two of fourteen alert resolutions overlap. | Recording-account counts show D at 0/100. Adding report flags gives 22/400 and changes the outcome definition. | Transaction links restore D to 2/100 and remove double counting. Chargebacks are 8/400 = 2%; the broader measure is 20/400 = 5%, with A and B at 8/100 and C and D at 2/100. Neither establishes fraud. |
| Does an earlier released assessment corroborate the cluster finding? It concerns the same descriptor pattern.                                                                             | The conclusion can become apparent independent support for itself.                                             | The assessment supplies a hypothesis or context. It adds no root observation and no independent corroboration.                                                                                          |

Two traces apply the specification to fixed hypothetical observations. Each asks what happened, which explanations remain plausible, and what further test would distinguish them. Table S12.2 gives what the recorded context changes. S6 gives each trace’s reasoning and outputs, the synthetic transaction records and reproducible arithmetic.

**Trace A observations.** Nineteen minutes after publication, requests arrive through a residential proxy range with a different client fingerprint. The same burst creates a webhook endpoint, changes the payout destination and accelerates the payout schedule; the trace assumes the key permits these changes. The next day, delayed records show that the same verified destination identifier was attached to two other accounts before exposure.

**Trace B observations.** The hypothetical investigation links eleven storefronts that share two templates and a descriptor pattern and settle through four merchant accounts. A principal also appears on a closed account and the rejected application. In a synthetic cohort of 100 completed transactions per account, every account has a chargeback ratio of 2 percent once reports are linked to transactions. A separate chargeback-or-alert-resolution measure, counting each transaction once, is 5 percent pooled: 8 percent at A and B and 2 percent at C and D.

Retaining this context costs storage, query work, controlled cross-account access and investigator time. E1 tests the first two rows of Table S12.2. E9, E3 and E8 address channel states, transaction links and review, respectively. The pass comparison in E9(b) excludes blocked attempts. E5 tests the human work the agent creates. S12.8 reports storage and query costs measured on synthetic data.

### S12.15 Evaluation questions and strength of evidence (manuscript Section 9)

**Table S12.1. Each claim, its evidence and what that evidence does not show.** S9.6 gives further limits.

| Claim                                                                                                               | Evidence                                                                                                                                                                        | Not shown                                                                                 |
|---------------------------------------------------------------------------------------------------------------------|---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------|-------------------------------------------------------------------------------------------|
| Each field group changes what a history supports                                                                    | Necessity pairs (true by construction); failing cases (S4.2, S4.4)                                                                                                              | That the records improve investigations                                                   |
| No two requirements replace the third                                                                               | Two joint pairs for C1 and C2; the separate release-decision pair for C3 (S4.4, S12.14)                                                                                         | That they cover every interaction                                                         |
| Reference checkers apply the rules                                                                                  | Two checkers; 46 adversarial histories in three rounds (S4.4)                                                                                                                   | Resistance to evasion: 10 of 12 attempts passed in round 2, and round 3’s tester differed |
| Record costs on one synthetic file                                                                                  | Synthetic measurement (S12.8)                                                                                                                                                   | The cost of producing them on a platform                                                  |
| Missing context changes conclusions                                                                                 | Two traces; eight AI models on written versions (S6, S8, S12.14)                                                                                                                | How often; investigators’ conclusions; use of learned time                                |
| The records expose two alleged patterns                                                                             | Synthetic replays and sweeps (manuscript Section 8.5; S10)                                                                                                                      | Detection on real data                                                                    |
| Each of the five tactics the records could expose is alleged in 5 to 12 of 14 FTC complaints                        | Count by two model coders and three model adjudicators (manuscript Section 8.5; S10.1)                                                                                          | How often the tactics occur; that a record would have exposed them; any human coding      |
| One receiver’s report describes four of the five tactics the records could expose; three court records mark a limit | One model’s reading of an appeals opinion, an associated draft report and two receivers’ reports; those reports are not court findings (manuscript Section 8.5; S10.2 to S10.4) | Frequency; that a record would have helped                                                |
| The signals and responsibilities cover the mechanisms                                                               | The author’s mapping; a model as second rater; an F3 crosswalk (manuscript Section 3; S2.2, S3)                                                                                 | Completeness; agreement between human coders                                              |
| No source found in the two searches states C1 to C3 together                                                        | Two searches (manuscript Section 2; S9.6)                                                                                                                                       | That none exists                                                                          |
| C1’s channel fields reflect network rules                                                                           | Stripe’s descriptions (manuscript Section 7.1)                                                                                                                                  | The networks’ own rules; other rails reviewed less fully                                  |

- **E2, unobserved outcomes:** which assumptions needed to estimate unobserved outcomes are defensible, and how sensitive are estimates to late or false reports?

- **E4, user harm:** can the records support a rate and interval for harm to legitimate users after a control change?

- **E6, safeguards:** how well do they hold against adaptive attackers, and how much do they reduce investigations completed?

- **E7, learning:** how do testing, scoped promotion and withdrawal affect useful reuse, negative transfer (a reused lesson degrading later work) and poisoning (attackers causing false lessons)?

Evidence strength varies by premise. Several of the closest precedents in manuscript Section 2 are 2026 preprints, and Dhama’s payment models are theoretical preprints \[[37](#ref-Dhama2026Causal),[52](#ref-Dhama2026Limits)\]. The general selective-label problem has broader support \[[40](#ref-Lakkaraju2017Selective),[142](#ref-Kilbertus2020Fair)\], and the specification does not depend on those preprints’ estimators or bounds being correct. Estimating a decision’s effect still requires identifying assumptions \[[38](#ref-HernanRobins2020)\]. Enforcement complaints motivate alleged mechanisms; vendor accounts support attributed observations within their stated settings.

The specification is worthwhile only if its added records and safeguards improve investigation enough to justify their cost. The evaluation plan separates the records from the agent. C1 and C2 do not need one: E3 and E9 test relevant records without it, as does E1 when people investigate without the agent. E5 tests the agent’s benefit. A platform can start within a quarter with E9(a) and an audit of closed cases (S7.1).

S7.1 gives each hypothesis, design, primary measure and proposed failure criteria. E1, E3, E8 and E9 are confirmatory; the others are exploratory. Passing them would not establish the value of each field on its own: no confirmatory test isolates the field for false reports, E3 can pass on clustering alone, and no evaluation tests the urgent-containment route (S7).

Four rules apply to every evaluation: an as-of cutoff on the information each method may use, outcomes decided blind under rules set in advance, a stated treatment of labels shaped by control decisions, and marking of test records. No test measures the storage, query work or cross-account access that the added records require, so passing would not show that they justify their cost. E1, E5 and E8 study identifiable staff on real case records, and E8 requires a deception protocol; each needs ethics and privacy review before it starts. S7 states each question in full.

**Rigor.** For internal validity, rules and checkers were frozen before the second and third adversarial rounds, and the second model run was fixed in advance. The complaint sheet was fixed before coding, after three complaints had been read. The first receiver’s protocol was fixed before the full reading, after keyword searches of the report, and the note for the second was fixed before its filings were read. External validity is the main limit: synthetic records, model respondents and enforcement-selected cases. For containment, no payment system, account or private data was touched. For transparency, the supplement links the packets, plans, run records, rulings and scripts behind each model result, and results against the specification are reported.

## References

<div id="refs" class="references csl-bib-body">

<div id="ref-Stripe2026" class="csl-entry">

<span class="csl-left-margin">\[1\] </span><span class="csl-right-inline">Stripe, ARG Engineering Manager, Stripe Careers, 2026. <https://stripe.com/careers/listing/arg-engineering-manager/8113337> (accessed October 21, 2026).</span>

</div>

<div id="ref-StripeARE2026" class="csl-entry">

<span class="csl-left-margin">\[2\] </span><span class="csl-right-inline">Stripe, Abuse Research Engineer, Stripe Careers, 2026. <https://stripe.com/careers/listing/abuse-research-engineer/8172503> (accessed October 21, 2026).</span>

</div>

<div id="ref-MITRE2026F3" class="csl-entry">

<span class="csl-left-margin">\[3\] </span><span class="csl-right-inline">MITRE Center for Threat-Informed Defense, Fight Fraud Framework (F3), version 1.3, GitHub, 2026. <https://github.com/center-for-threat-informed-defense/fight-fraud-framework/tree/d264474> (accessed November 20, 2026).</span>

</div>

<div id="ref-Meli2019" class="csl-entry">

<span class="csl-left-margin">\[4\] </span><span class="csl-right-inline">M. Meli, M.R. McNiece, B. Reaves, How Bad Can It Git? Characterizing Secret Leakage in Public GitHub Repositories, in: Network and Distributed Systems Security (NDSS) Symposium 2019, 2019. https://doi.org/[10.14722/ndss.2019.23418](https://doi.org/10.14722/ndss.2019.23418).</span>

</div>

<div id="ref-Demir2026" class="csl-entry">

<span class="csl-left-margin">\[5\] </span><span class="csl-right-inline">N. Demir, Y. Vekaria, G. Smaragdakis, Z. Durumeric, Keys on Doormats: Exposed API Credentials on the Web, in: Proceedings of the 2026 ACM SIGSAC Conference on Computer and Communications Security, 2026: pp. 911–924. https://doi.org/[10.1145/3830454.3846651](https://doi.org/10.1145/3830454.3846651).</span>

</div>

<div id="ref-Gamazo2023" class="csl-entry">

<span class="csl-left-margin">\[6\] </span><span class="csl-right-inline">W. Gamazo, N. Quist, CloudKeys in the Air: Tracking Malicious Operations of Exposed IAM Keys, Palo Alto Networks Unit 42, 2023. <https://unit42.paloaltonetworks.com/malicious-operations-of-exposed-iam-keys-cryptojacking/> (accessed October 19, 2026).</span>

</div>

<div id="ref-Microsoft2022AiTM" class="csl-entry">

<span class="csl-left-margin">\[7\] </span><span class="csl-right-inline">Microsoft Threat Intelligence, From cookie theft to BEC: Attackers use AiTM phishing sites as entry point to further financial fraud, Microsoft Security Blog, 2022. <https://www.microsoft.com/en-us/security/blog/2022/07/12/from-cookie-theft-to-bec-attackers-use-aitm-phishing-sites-as-entry-point-to-further-financial-fraud/> (accessed October 19, 2026).</span>

</div>

<div id="ref-Doerfler2019" class="csl-entry">

<span class="csl-left-margin">\[8\] </span><span class="csl-right-inline">P. Doerfler, M. Marincenko, J. Ranieri, Y. Jiang, A. Moscicki, D. McCoy, K. Thomas, Evaluating Login Challenges as a Defense Against Account Takeover, in: Proceedings of the 2019 World Wide Web Conference, 2019: pp. 372–382. https://doi.org/[10.1145/3308558.3313481](https://doi.org/10.1145/3308558.3313481).</span>

</div>

<div id="ref-Microsoft2023OAuth" class="csl-entry">

<span class="csl-left-margin">\[9\] </span><span class="csl-right-inline">Microsoft Threat Intelligence, Threat actors misuse OAuth applications to automate financially driven attacks, Microsoft Security Blog, 2023. <https://www.microsoft.com/en-us/security/blog/2023/12/12/threat-actors-misuse-oauth-applications-to-automate-financially-driven-attacks/> (accessed October 19, 2026).</span>

</div>

<div id="ref-Campobasso2020" class="csl-entry">

<span class="csl-left-margin">\[10\] </span><span class="csl-right-inline">M. Campobasso, L. Allodi, Impersonation-as-a-Service: Characterizing the Emerging Criminal Infrastructure for User Impersonation at Scale, in: Proceedings of the 2020 ACM SIGSAC Conference on Computer and Communications Security, 2020: pp. 1665–1680. https://doi.org/[10.1145/3372297.3417892](https://doi.org/10.1145/3372297.3417892).</span>

</div>

<div id="ref-FBI2018" class="csl-entry">

<span class="csl-left-margin">\[11\] </span><span class="csl-right-inline">Federal Bureau of Investigation, Internet Crime Complaint Center, Cybercriminals Utilize Social Engineering Techniques to Obtain Employee Credentials to Conduct Payroll Diversion, FBI IC3, 2018. <https://www.ic3.gov/PSA/2018/PSA180918> (accessed October 19, 2026).</span>

</div>

<div id="ref-FinCEN2014" class="csl-entry">

<span class="csl-left-margin">\[12\] </span><span class="csl-right-inline">Financial Crimes Enforcement Network, Advisory FIN-2014-A005: Update on U.S. Currency Restrictions in Mexico: Funnel Accounts and TBML, FinCEN, 2014. <https://www.fincen.gov/system/files/advisory/FIN-2014-A005.pdf> (accessed October 19, 2026).</span>

</div>

<div id="ref-Bitaab2025" class="csl-entry">

<span class="csl-left-margin">\[13\] </span><span class="csl-right-inline">M. Bitaab, A. Karimi, Z. Lyu, A. Oest, D. Kuchhal, M. Saad, G.-J. Ahn, R. Wang, T. Bao, Y. Shoshitaishvili, A. Doupé, ScamMagnifier: Piercing the Veil of Fraudulent Shopping Website Campaigns, in: Network and Distributed System Security (NDSS) Symposium 2025, 2025. https://doi.org/[10.14722/ndss.2025.240763](https://doi.org/10.14722/ndss.2025.240763).</span>

</div>

<div id="ref-McCoy2012" class="csl-entry">

<span class="csl-left-margin">\[14\] </span><span class="csl-right-inline">D. McCoy, H. Dharmdasani, C. Kreibich, G.M. Voelker, S. Savage, Priceless: The Role of Payments in Abuse-advertised Goods, in: Proceedings of the 2012 ACM Conference on Computer and Communications Security, 2012: pp. 845–856. https://doi.org/[10.1145/2382196.2382285](https://doi.org/10.1145/2382196.2382285).</span>

</div>

<div id="ref-Tian2018" class="csl-entry">

<span class="csl-left-margin">\[15\] </span><span class="csl-right-inline">H. Tian, S.M. Gaffigan, D.S. West, D. McCoy, Bullet-Proof Payment Processors, in: 2018 APWG Symposium on Electronic Crime Research, 2018: pp. 1–11. https://doi.org/[10.1109/eCrime.2018.8376208](https://doi.org/10.1109/eCrime.2018.8376208).</span>

</div>

<div id="ref-FTC2020FirstData" class="csl-entry">

<span class="csl-left-margin">\[16\] </span><span class="csl-right-inline">Federal Trade Commission, FTC v. First Data Merchant Services LLC, No. 1:20-cv-03867 (S.D.N.Y.), Complaint, ECF 1, US District Court, Southern District of New York, 2020. <https://www.ftc.gov/system/files/documents/cases/first_data_filed_complaint.pdf> (accessed October 22, 2026).</span>

</div>

<div id="ref-FTC2025Paddle" class="csl-entry">

<span class="csl-left-margin">\[17\] </span><span class="csl-right-inline">Federal Trade Commission, FTC v. Paddle.com Market Limited, No. 1:25-cv-01886 (D.D.C.), Complaint, ECF 1, US District Court, District of Columbia, 2025. <https://www.ftc.gov/system/files/ftc_gov/pdf/PaddleComplaintForPermanentInjunction,MonetaryJudgment,andOtherRelief.pdf> (accessed October 21, 2026).</span>

</div>

<div id="ref-FTC2019Allied" class="csl-entry">

<span class="csl-left-margin">\[18\] </span><span class="csl-right-inline">Federal Trade Commission, FTC v. AlliedWallet, Inc., No. 2:19-cv-04355 (C.D. Cal.), Complaint, ECF 24, US District Court, Central District of California, 2019. <https://www.ftc.gov/system/files/documents/cases/alliedwallet_complaint_7-3-19.pdf> (accessed October 21, 2026).</span>

</div>

<div id="ref-Stripe2026CAE" class="csl-entry">

<span class="csl-left-margin">\[19\] </span><span class="csl-right-inline">Stripe, Customer account evaluations, Stripe documentation, 2026. <https://docs.stripe.com/radar/customer-account-evaluations> (accessed December 2, 2026).</span>

</div>

<div id="ref-Stripe2026Trial" class="csl-entry">

<span class="csl-left-margin">\[20\] </span><span class="csl-right-inline">Stripe, Free trial abuse prevention, Stripe documentation, 2026. <https://docs.stripe.com/radar/free-trial-abuse> (accessed October 19, 2026).</span>

</div>

<div id="ref-Stripe2026PAYG" class="csl-entry">

<span class="csl-left-margin">\[21\] </span><span class="csl-right-inline">Stripe, Pay-as-you-go abuse evaluation, Stripe documentation, 2026. <https://docs.stripe.com/radar/pay-as-you-go-abuse> (accessed October 19, 2026).</span>

</div>

<div id="ref-Stripe2026Farming" class="csl-entry">

<span class="csl-left-margin">\[22\] </span><span class="csl-right-inline">Stripe, Account farming prevention, Stripe documentation, 2026. <https://docs.stripe.com/radar/account-farming> (accessed October 19, 2026).</span>

</div>

<div id="ref-Stripe2026MonitoringPrograms" class="csl-entry">

<span class="csl-left-margin">\[23\] </span><span class="csl-right-inline">Stripe, Dispute and fraud card monitoring programs, Stripe documentation, 2026. <https://docs.stripe.com/disputes/monitoring-programs> (accessed October 25, 2026).</span>

</div>

<div id="ref-Stripe2026Disputes" class="csl-entry">

<span class="csl-left-margin">\[24\] </span><span class="csl-right-inline">Stripe, How disputes work, Stripe documentation, 2026. <https://docs.stripe.com/disputes/how-disputes-work> (accessed October 25, 2026).</span>

</div>

<div id="ref-Stripe2026SEPADebit" class="csl-entry">

<span class="csl-left-margin">\[25\] </span><span class="csl-right-inline">Stripe, SEPA Direct Debit payments, Stripe documentation, 2026. <https://docs.stripe.com/payments/sepa-debit> (accessed October 25, 2026).</span>

</div>

<div id="ref-EPC2026SDD" class="csl-entry">

<span class="csl-left-margin">\[26\] </span><span class="csl-right-inline">European Payments Council, SEPA Direct Debit (SDD), 2026. <https://www.europeanpaymentscouncil.eu/what-we-do/sepa-direct-debit> (accessed November 30, 2026).</span>

</div>

<div id="ref-Stripe2026ACHTerms" class="csl-entry">

<span class="csl-left-margin">\[27\] </span><span class="csl-right-inline">Stripe, ACH Payment Terms, Stripe Legal, 2026. <https://stripe.com/legal/ACH> (accessed October 25, 2026).</span>

</div>

<div id="ref-Nacha2021WarrantyClaims" class="csl-entry">

<span class="csl-left-margin">\[28\] </span><span class="csl-right-inline">Nacha, Limitation on Warranty Claims, Nacha Operating Rules, 2021. <https://www.nacha.org/rules/limitation-warranty-claims> (accessed November 30, 2026).</span>

</div>

<div id="ref-Chen2025Phishing" class="csl-entry">

<span class="csl-left-margin">\[29\] </span><span class="csl-right-inline">Z. Chen, D. Luo, Y. Hu, L. Wu, B. He, Y. Zhou, Dissecting Payload-based Transaction Phishing on Ethereum, in: Network and Distributed System Security (NDSS) Symposium 2025, 2025. https://doi.org/[10.14722/ndss.2025.230311](https://doi.org/10.14722/ndss.2025.230311).</span>

</div>

<div id="ref-StripeOpenAPI2026" class="csl-entry">

<span class="csl-left-margin">\[30\] </span><span class="csl-right-inline">Stripe, OpenAPI specification for the Stripe API, GitHub, stripe/openapi, 2026. <https://github.com/stripe/openapi/tree/18fa2cc768024b47789dc6fa243acd48478acac2> (accessed October 22, 2026).</span>

</div>

<div id="ref-Leach2019" class="csl-entry">

<span class="csl-left-margin">\[31\] </span><span class="csl-right-inline">B. Leach, Fast and flexible observability with canonical log lines, Stripe blog, 2019. <https://stripe.com/blog/canonical-log-lines> (accessed October 21, 2026).</span>

</div>

<div id="ref-Stripe2026CryptoOnramp" class="csl-entry">

<span class="csl-left-margin">\[32\] </span><span class="csl-right-inline">Stripe, Onramp API reference, Stripe documentation, 2026. <https://docs.stripe.com/crypto/using-the-api> (accessed October 19, 2026).</span>

</div>

<div id="ref-Stripe2026Connect" class="csl-entry">

<span class="csl-left-margin">\[33\] </span><span class="csl-right-inline">Stripe, Best practices for risk management, Stripe documentation, 2026. <https://docs.stripe.com/connect/risk-management/best-practices> (accessed October 19, 2026).</span>

</div>

<div id="ref-Chapelle2014Delayed" class="csl-entry">

<span class="csl-left-margin">\[34\] </span><span class="csl-right-inline">O. Chapelle, Modeling Delayed Feedback in Display Advertising, in: Proceedings of the 20th ACM SIGKDD International Conference on Knowledge Discovery and Data Mining, 2014: pp. 1097–1105. https://doi.org/[10.1145/2623330.2623634](https://doi.org/10.1145/2623330.2623634).</span>

</div>

<div id="ref-Stripe2026ConnectCharges" class="csl-entry">

<span class="csl-left-margin">\[35\] </span><span class="csl-right-inline">Stripe, Understand how charges work in a Connect integration, Stripe documentation, 2026. <https://docs.stripe.com/connect/charges> (accessed October 19, 2026).</span>

</div>

<div id="ref-Visa2025VAMP" class="csl-entry">

<span class="csl-left-margin">\[36\] </span><span class="csl-right-inline">Visa, Visa Acquirer Monitoring Program Overview, Visa, 2025. <https://corporate.visa.com/content/dam/VCOM/corporate/visa-perspectives/security-and-trust/documents/visa-acquirer-monitoring-program-fact-sheet-2025.pdf> (accessed October 25, 2026).</span>

</div>

<div id="ref-Dhama2026Causal" class="csl-entry">

<span class="csl-left-margin">\[37\] </span><span class="csl-right-inline">G. Dhama, Causal Label Recovery in Payment Networks, arXiv preprint 2605.29272v1 (2026). https://doi.org/[10.48550/arXiv.2605.29272](https://doi.org/10.48550/arXiv.2605.29272).</span>

</div>

<div id="ref-HernanRobins2020" class="csl-entry">

<span class="csl-left-margin">\[38\] </span><span class="csl-right-inline">M.A. Hernán, J.M. Robins, Causal Inference: What If, Chapman & Hall/CRC, Boca Raton, 2020. <https://miguelhernan.org/whatifbook> (accessed October 22, 2026).</span>

</div>

<div id="ref-He2026PaySeqGen" class="csl-entry">

<span class="csl-left-margin">\[39\] </span><span class="csl-right-inline">H. He, W. Han, L. Shao, R. Zuo, X. Tan, S. Chen, D. Cheng, Reconstructing Fraudulent Strategies in Online Payments via Interpretable Inverse Reinforcement Learning, arXiv preprint 2611.04819v1 (2026). https://doi.org/[10.48550/arXiv.2611.04819](https://doi.org/10.48550/arXiv.2611.04819).</span>

</div>

<div id="ref-Lakkaraju2017Selective" class="csl-entry">

<span class="csl-left-margin">\[40\] </span><span class="csl-right-inline">H. Lakkaraju, J. Kleinberg, J. Leskovec, J. Ludwig, S. Mullainathan, The Selective Labels Problem: Evaluating Algorithmic Predictions in the Presence of Unobservables, in: Proceedings of the 23rd ACM SIGKDD International Conference on Knowledge Discovery and Data Mining, ACM, 2017: pp. 275–284. https://doi.org/[10.1145/3097983.3098066](https://doi.org/10.1145/3097983.3098066).</span>

</div>

<div id="ref-Liu2018GEM" class="csl-entry">

<span class="csl-left-margin">\[41\] </span><span class="csl-right-inline">Z. Liu, C. Chen, X. Yang, J. Zhou, X. Li, L. Song, Heterogeneous Graph Neural Networks for Malicious Account Detection, in: Proceedings of the 27th ACM International Conference on Information and Knowledge Management, 2018: pp. 2077–2085. https://doi.org/[10.1145/3269206.3272010](https://doi.org/10.1145/3269206.3272010).</span>

</div>

<div id="ref-Fatima2024" class="csl-entry">

<span class="csl-left-margin">\[42\] </span><span class="csl-right-inline">K. Fatima, M. Schuckers, G. Cruz-Ortiz, D. Hou, S. Purnapatra, T. Andrews, A. Neupane, B. Marshall, S. Schuckers, A Large-Scale Study of Performance and Equity of Commercial Remote Identity Verification Technologies Across Demographics, in: 2024 IEEE International Joint Conference on Biometrics, 2024: pp. 1–8. https://doi.org/[10.1109/IJCB62174.2024.10744432](https://doi.org/10.1109/IJCB62174.2024.10744432).</span>

</div>

<div id="ref-Sharma2026AuditableFraud" class="csl-entry">

<span class="csl-left-margin">\[43\] </span><span class="csl-right-inline">R. Sharma, Toward Auditable Fraud Detection: Combining Graph Features, Model Explanations, and Agentic Case Investigation, arXiv preprint 2607.19266v1 (2026). https://doi.org/[10.48550/arXiv.2607.19266](https://doi.org/10.48550/arXiv.2607.19266).</span>

</div>

<div id="ref-Nasr2025" class="csl-entry">

<span class="csl-left-margin">\[44\] </span><span class="csl-right-inline">M. Nasr, N. Carlini, C. Sitawarin, S.V. Schulhoff, J. Hayes, M. Ilie, J. Pluto, S. Song, H. Chaudhari, I. Shumailov, A. Thakurta, K.Y. Xiao, A. Terzis, F. Tramèr, The Attacker Moves Second: Stronger Adaptive Attacks Bypass Defenses Against LLM Jailbreaks and Prompt Injections, arXiv preprint 2510.09023v1 (2025). https://doi.org/[10.48550/arXiv.2510.09023](https://doi.org/10.48550/arXiv.2510.09023).</span>

</div>

<div id="ref-Debenedetti2025CaMeL" class="csl-entry">

<span class="csl-left-margin">\[45\] </span><span class="csl-right-inline">E. Debenedetti, I. Shumailov, T. Fan, J. Hayes, N. Carlini, D. Fabian, C. Kern, C. Shi, A. Terzis, F. Tramèr, Defeating Prompt Injections by Design, arXiv preprint 2503.18813v2 (2025). https://doi.org/[10.48550/arXiv.2503.18813](https://doi.org/10.48550/arXiv.2503.18813).</span>

</div>

<div id="ref-Dash2026" class="csl-entry">

<span class="csl-left-margin">\[46\] </span><span class="csl-right-inline">P. Dash, T. Ge, A. Jain, T. Shah, Z. Shang, From Untrusted Input to Trusted Memory: A Systematic Study of Memory Poisoning Attacks in LLM Agents, arXiv preprint 2606.04329v2 (2026). https://doi.org/[10.48550/arXiv.2606.04329](https://doi.org/10.48550/arXiv.2606.04329).</span>

</div>

<div id="ref-Xiong2026MemoryManagement" class="csl-entry">

<span class="csl-left-margin">\[47\] </span><span class="csl-right-inline">Z. Xiong, Y. Lin, W. Xie, P. He, Z. Liu, J. Tang, H. Lakkaraju, Z. Xiang, How Memory Management Impacts LLM Agents: An Empirical Study of Experience-Following Behavior, in: Proceedings of the 64th Annual Meeting of the Association for Computational Linguistics (Volume 1: Long Papers), Association for Computational Linguistics, 2026: pp. 623–645. https://doi.org/[10.18653/v1/2026.acl-long.27](https://doi.org/10.18653/v1/2026.acl-long.27).</span>

</div>

<div id="ref-Wolfe2005Rare" class="csl-entry">

<span class="csl-left-margin">\[48\] </span><span class="csl-right-inline">J.M. Wolfe, T.S. Horowitz, N.M. Kenner, Rare Items Often Missed in Visual Searches, Nature 435 (2005) 439–440. https://doi.org/[10.1038/435439a](https://doi.org/10.1038/435439a).</span>

</div>

<div id="ref-Bottou2013Counterfactual" class="csl-entry">

<span class="csl-left-margin">\[49\] </span><span class="csl-right-inline">L. Bottou, J. Peters, J. Quiñonero-Candela, D.X. Charles, D.M. Chickering, E. Portugaly, D. Ray, P. Simard, E. Snelson, Counterfactual Reasoning and Learning Systems: The Example of Computational Advertising, J. Mach. Learn. Res. 14 (2013) 3207–3260. <https://jmlr.org/papers/v14/bottou13a.html> (accessed October 19, 2026).</span>

</div>

<div id="ref-Singh2019DecisionProvenance" class="csl-entry">

<span class="csl-left-margin">\[50\] </span><span class="csl-right-inline">J. Singh, J. Cobbe, C. Norval, Decision Provenance: Harnessing Data Flow for Accountable Systems, IEEE Access 7 (2019) 6562–6574. https://doi.org/[10.1109/ACCESS.2018.2887201](https://doi.org/10.1109/ACCESS.2018.2887201).</span>

</div>

<div id="ref-Ehrhardt2021RejectInference" class="csl-entry">

<span class="csl-left-margin">\[51\] </span><span class="csl-right-inline">A. Ehrhardt, C. Biernacki, V. Vandewalle, P. Heinrich, S. Beben, Reject Inference Methods in Credit Scoring, J. Appl. Stat. 48 (2021) 2734–2754. https://doi.org/[10.1080/02664763.2021.1929090](https://doi.org/10.1080/02664763.2021.1929090).</span>

</div>

<div id="ref-Dhama2026Limits" class="csl-entry">

<span class="csl-left-margin">\[52\] </span><span class="csl-right-inline">G. Dhama, The Fundamental Limits of Fraud Detection in Card Payment Networks: An Information-Theoretic Theory of Delayed, Censored, Corrupted, and Counterfactual Feedback, arXiv preprint 2605.27557v2 (2026). https://doi.org/[10.48550/arXiv.2605.27557](https://doi.org/10.48550/arXiv.2605.27557).</span>

</div>

<div id="ref-Egg2025AdyenOPE" class="csl-entry">

<span class="csl-left-margin">\[53\] </span><span class="csl-right-inline">A. Egg, Off-policy Evaluation for Payments at Adyen, arXiv preprint 2501.10470v1 (2025). https://doi.org/[10.48550/arXiv.2501.10470](https://doi.org/10.48550/arXiv.2501.10470).</span>

</div>

<div id="ref-Tocker2022VirtualControl" class="csl-entry">

<span class="csl-left-margin">\[54\] </span><span class="csl-right-inline">M. Tocker, Virtual Control Group: Measuring Hidden Performance Metrics, arXiv preprint 2208.12941v1 (2022). https://doi.org/[10.48550/arXiv.2208.12941](https://doi.org/10.48550/arXiv.2208.12941).</span>

</div>

<div id="ref-Deng2026FCAC" class="csl-entry">

<span class="csl-left-margin">\[55\] </span><span class="csl-right-inline">J. Deng, When Can Fraud Operations Authorize Automation? A Decision-Support Framework for Fresh Audit Evidence and Review Workload, arXiv preprint 2608.08577v1 (2026). https://doi.org/[10.48550/arXiv.2608.08577](https://doi.org/10.48550/arXiv.2608.08577).</span>

</div>

<div id="ref-Solozobov2026DecisionTrace" class="csl-entry">

<span class="csl-left-margin">\[56\] </span><span class="csl-right-inline">O. Solozobov, Decision Trace Schema for Governance Evidence in Real-Time Risk Systems, arXiv preprint 2604.09296v1 (2026). https://doi.org/[10.48550/arXiv.2604.09296](https://doi.org/10.48550/arXiv.2604.09296).</span>

</div>

<div id="ref-Wu2026EvidenceCoverage" class="csl-entry">

<span class="csl-left-margin">\[57\] </span><span class="csl-right-inline">M. Wu, L. Wang, Y. Zhang, J. Deng, Evidence Coverage for Intent-Bound Execution: Scope, Obligations, and Cutoff Reasoning, arXiv preprint 2610.01386v1 (2026). https://doi.org/[10.48550/arXiv.2610.01386](https://doi.org/10.48550/arXiv.2610.01386).</span>

</div>

<div id="ref-Manapat2015Counterfactual" class="csl-entry">

<span class="csl-left-margin">\[58\] </span><span class="csl-right-inline">M. Manapat, Counterfactual evaluation of machine learning models, (2015). <https://pydata.org/seattle2015/schedule/presentation/17/> (accessed October 21, 2026).</span>

</div>

<div id="ref-Snodgrass1986Temporal" class="csl-entry">

<span class="csl-left-margin">\[59\] </span><span class="csl-right-inline">R. Snodgrass, I. Ahn, Temporal Databases, Computer 19 (1986) 35–42. https://doi.org/[10.1109/MC.1986.1663327](https://doi.org/10.1109/MC.1986.1663327).</span>

</div>

<div id="ref-Razniewski2011Completeness" class="csl-entry">

<span class="csl-left-margin">\[60\] </span><span class="csl-right-inline">S. Razniewski, W. Nutt, Completeness of Queries over Incomplete Databases, Proc. VLDB Endow. 4 (2011) 749–760. https://doi.org/[10.14778/3402707.3402715](https://doi.org/10.14778/3402707.3402715).</span>

</div>

<div id="ref-Akidau2015Dataflow" class="csl-entry">

<span class="csl-left-margin">\[61\] </span><span class="csl-right-inline">T. Akidau, R. Bradshaw, C. Chambers, S. Chernyak, R.J. Fernández-Moctezuma, R. Lax, S. McVeety, D. Mills, F. Perry, E. Schmidt, S. Whittle, The Dataflow Model: A Practical Approach to Balancing Correctness, Latency, and Cost in Massive-Scale, Unbounded, Out-of-Order Data Processing, Proc. VLDB Endow. 8 (2015) 1792–1803. https://doi.org/[10.14778/2824032.2824076](https://doi.org/10.14778/2824032.2824076).</span>

</div>

<div id="ref-Wang2026TOKI" class="csl-entry">

<span class="csl-left-margin">\[62\] </span><span class="csl-right-inline">Z. Wang, TOKI: A Bitemporal Operator Algebra for Contradiction Resolution in LLM-Agent Persistent Memory, arXiv preprint 2606.06240v1 (2026). https://doi.org/[10.48550/arXiv.2606.06240](https://doi.org/10.48550/arXiv.2606.06240).</span>

</div>

<div id="ref-Rasmussen2025Zep" class="csl-entry">

<span class="csl-left-margin">\[63\] </span><span class="csl-right-inline">P. Rasmussen, P. Paliychuk, T. Beauvais, J. Ryan, D. Chalef, Zep: A Temporal Knowledge Graph Architecture for Agent Memory, arXiv preprint 2501.13956v1 (2025). https://doi.org/[10.48550/arXiv.2501.13956](https://doi.org/10.48550/arXiv.2501.13956).</span>

</div>

<div id="ref-Dan2026Anamnesis" class="csl-entry">

<span class="csl-left-margin">\[64\] </span><span class="csl-right-inline">A. Dan, Anamnesis: An Authority-Preserving Runtime Contract for Persistent AI Memory, Zenodo preprint (2026). https://doi.org/[10.5281/zenodo.22118090](https://doi.org/10.5281/zenodo.22118090).</span>

</div>

<div id="ref-Brown2026Quipu" class="csl-entry">

<span class="csl-left-margin">\[65\] </span><span class="csl-right-inline">S. Brown, Quipu: A Governed Bitemporal Knowledge Graph Store, arXiv preprint 2608.16813v1 (2026). https://doi.org/[10.48550/arXiv.2608.16813](https://doi.org/10.48550/arXiv.2608.16813).</span>

</div>

<div id="ref-Dai2026Hearsay" class="csl-entry">

<span class="csl-left-margin">\[66\] </span><span class="csl-right-inline">J. Dai, Z. Yang, P. Shao, K. Ng, Z. Liu, C. Ju, Y. He, B. Hu, Hearsay: Can an Auditor Trust the Record a Deployed Agent Harness Writes?, arXiv preprint 2609.32495v1 (2026). https://doi.org/[10.48550/arXiv.2609.32495](https://doi.org/10.48550/arXiv.2609.32495).</span>

</div>

<div id="ref-Doyle1979TMS" class="csl-entry">

<span class="csl-left-margin">\[67\] </span><span class="csl-right-inline">J. Doyle, A Truth Maintenance System, Artif. Intell. 12 (1979) 231–272. https://doi.org/[10.1016/0004-3702(79)90008-0](https://doi.org/10.1016/0004-3702(79)90008-0).</span>

</div>

<div id="ref-Malheiro1994BeliefRevision" class="csl-entry">

<span class="csl-left-margin">\[68\] </span><span class="csl-right-inline">B. Malheiro, N.R. Jennings, E. Oliveira, Belief Revision in Multi-Agent Systems, in: Proceedings of the 11th European Conference on Artificial Intelligence, John Wiley & Sons, 1994: pp. 294–298. <https://eprints.soton.ac.uk/252143> (accessed October 21, 2026).</span>

</div>

<div id="ref-OASIS2021STIX" class="csl-entry">

<span class="csl-left-margin">\[69\] </span><span class="csl-right-inline">B. Jordan, R. Piazza, T. Darley, eds., STIX Version 2.1, OASIS, 2021. <https://docs.oasis-open.org/cti/stix/v2.1/os/stix-v2.1-os.html> (accessed October 19, 2026).</span>

</div>

<div id="ref-ODNI2015ICD203" class="csl-entry">

<span class="csl-left-margin">\[70\] </span><span class="csl-right-inline">Intelligence Community Directive 203: Analytic Standards, Office of the Director of National Intelligence, 2015. <https://archive.dni.gov/files/documents/ICD/ICD-203.pdf> (accessed October 19, 2026).</span>

</div>

<div id="ref-Qi2026GovMem" class="csl-entry">

<span class="csl-left-margin">\[71\] </span><span class="csl-right-inline">Y. Qi, X. Xu, Y. Li, When Not to Write Memory: Governing False Promotion from Correlated Agent Traces, in: 2026 6th International Conference on Machine Learning and Intelligent Systems Engineering (MLISE), 2026: pp. 228–234. https://doi.org/[10.1109/MLISE70044.2026.11607557](https://doi.org/10.1109/MLISE70044.2026.11607557).</span>

</div>

<div id="ref-Akhtar2026Contestable" class="csl-entry">

<span class="csl-left-margin">\[72\] </span><span class="csl-right-inline">H. Akhtar, B. Freeman, Contestable Agents for Data Governance: Recording Human Stewardship of AI-Generated Metadata Across Structured and Unstructured Systems, arXiv preprint 2610.31553v1 (2026). https://doi.org/[10.48550/arXiv.2610.31553](https://doi.org/10.48550/arXiv.2610.31553).</span>

</div>

<div id="ref-AlbarrakJagtap2026Industry4CTI" class="csl-entry">

<span class="csl-left-margin">\[73\] </span><span class="csl-right-inline">M. Albarrak, S. Jagtap, Designing an AI-Assisted Cyber Threat Intelligence Framework for Industry 4.0: A Human-in-the-Loop Design Science Approach, Appl. Sci. 16 (2026). https://doi.org/[10.3390/app16157646](https://doi.org/10.3390/app16157646).</span>

</div>

<div id="ref-Wang2026MAPGraph" class="csl-entry">

<span class="csl-left-margin">\[74\] </span><span class="csl-right-inline">Y. Wang, Z. Yan, J. Zhang, Z. Wu, M. Zheng, Z. Sun, Y. Zhu, T. Cai, MAP-Graph: Provenance-Aware Shared Memory for Multi-Agent Workflows, arXiv preprint 2608.10509v1 (2026). https://doi.org/[10.48550/arXiv.2608.10509](https://doi.org/10.48550/arXiv.2608.10509).</span>

</div>

<div id="ref-Li2026EvidenceToEffect" class="csl-entry">

<span class="csl-left-margin">\[75\] </span><span class="csl-right-inline">Y. Li, Z. Xu, S. Volkov, H. Liu, T. Zhou, X. Chen, D. Wan, D. Shao, Y. Luo, H. Sun, From Evidence to Effect: Authority Semantics and Runtime Infrastructure for Stateful Agents, arXiv preprint 2609.08472v3 (2026). https://doi.org/[10.48550/arXiv.2609.08472](https://doi.org/10.48550/arXiv.2609.08472).</span>

</div>

<div id="ref-Bara2026EpistemicSybil" class="csl-entry">

<span class="csl-left-margin">\[76\] </span><span class="csl-right-inline">M. Bara, Epistemic Sybil Resistance: Multiplying AI Agents Without Multiplying Evidence, arXiv preprint 2609.01873v1 (2026). https://doi.org/[10.48550/arXiv.2609.01873](https://doi.org/10.48550/arXiv.2609.01873).</span>

</div>

<div id="ref-Evron2026AdversaryBrains" class="csl-entry">

<span class="csl-left-margin">\[77\] </span><span class="csl-right-inline">G. Evron, Adversary Brains: Hypothesis-Based Logical Signatures for Threat Actor Detection with LLMs, arXiv preprint 2610.35624v1 (2026). https://doi.org/[10.48550/arXiv.2610.35624](https://doi.org/10.48550/arXiv.2610.35624).</span>

</div>

<div id="ref-Koch2026AgileV" class="csl-entry">

<span class="csl-left-margin">\[78\] </span><span class="csl-right-inline">C. Koch, From Agent Output to Authorized Transition, arXiv preprint 2609.28216v1 (2026). https://doi.org/[10.48550/arXiv.2609.28216](https://doi.org/10.48550/arXiv.2609.28216).</span>

</div>

<div id="ref-Mitra2026AgenticCyOps" class="csl-entry">

<span class="csl-left-margin">\[79\] </span><span class="csl-right-inline">S. Mitra, R. Patel, S. Mittal, M.R. Rahman, S. Rahimi, AgenticCyOps: Securing Multi-Agentic AI Integration in Enterprise Cyber Operations, arXiv preprint 2603.09134v1 (2026). https://doi.org/[10.48550/arXiv.2603.09134](https://doi.org/10.48550/arXiv.2603.09134).</span>

</div>

<div id="ref-Tausz2020" class="csl-entry">

<span class="csl-left-margin">\[80\] </span><span class="csl-right-inline">A. Tausz, Similarity clustering to catch fraud rings, Stripe blog, 2020. <https://stripe.com/blog/similarity-clustering> (accessed October 21, 2026).</span>

</div>

<div id="ref-Drapeau2024" class="csl-entry">

<span class="csl-left-margin">\[81\] </span><span class="csl-right-inline">R. Drapeau, I. Khosla, The ML flywheel: how we continually improve our models to reduce card testing, Stripe blog, 2024. <https://stripe.com/blog/the-ml-flywheel-how-we-continually-improve-our-models-to-reduce-card-testing> (accessed October 21, 2026).</span>

</div>

<div id="ref-Cao2019TitAnt" class="csl-entry">

<span class="csl-left-margin">\[82\] </span><span class="csl-right-inline">S. Cao, X. Yang, C. Chen, J. Zhou, X. Li, Y. Qi, TitAnt: Online Real-time Transaction Fraud Detection in Ant Financial, Proc. VLDB Endow. 12 (2019) 2082–2093. https://doi.org/[10.14778/3352063.3352126](https://doi.org/10.14778/3352063.3352126).</span>

</div>

<div id="ref-DalPozzolo2017Fraud" class="csl-entry">

<span class="csl-left-margin">\[83\] </span><span class="csl-right-inline">A. Dal Pozzolo, G. Boracchi, O. Caelen, C. Alippi, G. Bontempi, Credit Card Fraud Detection: A Realistic Modeling and a Novel Learning Strategy, IEEE Trans. Neural Netw. Learn. Syst. 29 (2018) 3784–3797. https://doi.org/[10.1109/TNNLS.2017.2736643](https://doi.org/10.1109/TNNLS.2017.2736643).</span>

</div>

<div id="ref-Tax2021Fraud" class="csl-entry">

<span class="csl-left-margin">\[84\] </span><span class="csl-right-inline">N. Tax, K.J. de Vries, M. de Jong, N. Dosoula, B. van den Akker, J. Smith, O. Thuong, L. Bernardi, Machine Learning for Fraud Detection in E-Commerce: A Research Agenda, arXiv preprint 2107.01979v1 (2021). https://doi.org/[10.48550/arXiv.2107.01979](https://doi.org/10.48550/arXiv.2107.01979).</span>

</div>

<div id="ref-HeLoh2026Grab" class="csl-entry">

<span class="csl-left-margin">\[85\] </span><span class="csl-right-inline">M. He, J.L. Loh, Combating Organized Platform Abuse: Amplifying Weak Risk Signals with Structural Information, arXiv preprint 2605.07383v2 (2026). https://doi.org/[10.48550/arXiv.2605.07383](https://doi.org/10.48550/arXiv.2605.07383).</span>

</div>

<div id="ref-Erdbrink2023TreatmentPatent" class="csl-entry">

<span class="csl-left-margin">\[86\] </span><span class="csl-right-inline">C. Erdbrink, L. Ellis, Analyzing a Transaction in a Payment Processing System, Fidelity Information Services, LLC, 2023. <https://patents.google.com/patent/US20230298028A1/en> (accessed October 26, 2026).</span>

</div>

<div id="ref-Sakellariou2022CTIReferenceModel" class="csl-entry">

<span class="csl-left-margin">\[87\] </span><span class="csl-right-inline">G. Sakellariou, P. Fouliras, I. Mavridis, P. Sarigiannidis, A Reference Model for Cyber Threat Intelligence (CTI) Systems, Electronics 11 (2022). https://doi.org/[10.3390/electronics11091401](https://doi.org/10.3390/electronics11091401).</span>

</div>

<div id="ref-Dimitriadis2025" class="csl-entry">

<span class="csl-left-margin">\[88\] </span><span class="csl-right-inline">A. Dimitriadis, A. Papoutsis, D. Kavalieros, T. Tsikrika, S. Vrochidis, I. Kompatsiaris, EVACTI: Evaluating the Actionability of Cyber Threat Intelligence, Int. J. Inf. Secur. 24 (2025). https://doi.org/[10.1007/s10207-025-01033-z](https://doi.org/10.1007/s10207-025-01033-z).</span>

</div>

<div id="ref-Wu2026ExCyTIn" class="csl-entry">

<span class="csl-left-margin">\[89\] </span><span class="csl-right-inline">Y. Wu, M. Velazco, A. Zhao, M.R. Meléndez Luján, S. Movva, Y.K. Roy, Q. Nguyen, R. Rodriguez, Q. Wu, M. Albada, J. Kiseleva, A. Mudgerikar, ExCyTIn-Bench: Evaluating LLM agents on Cyber Threat Investigation, arXiv preprint 2507.14201v3 (2026). https://doi.org/[10.48550/arXiv.2507.14201](https://doi.org/10.48550/arXiv.2507.14201).</span>

</div>

<div id="ref-Tan2026SRFraud" class="csl-entry">

<span class="csl-left-margin">\[90\] </span><span class="csl-right-inline">X. Tan, Y. Ma, X. Zhang, SR-Fraud: An Outcome-Supervised Reflective LLM Agent Framework for Non-Stationary Payment Fraud Detection, arXiv preprint 2609.27287v1 (2026). https://doi.org/[10.48550/arXiv.2609.27287](https://doi.org/10.48550/arXiv.2609.27287).</span>

</div>

<div id="ref-Mukherjee2025PROVSEEK" class="csl-entry">

<span class="csl-left-margin">\[91\] </span><span class="csl-right-inline">K. Mukherjee, M. Kantarcioglu, LLM-driven Provenance Forensics for Threat Investigation and Detection, arXiv preprint 2508.21323v2 (2025). https://doi.org/[10.48550/arXiv.2508.21323](https://doi.org/10.48550/arXiv.2508.21323).</span>

</div>

<div id="ref-Alten2026DecisionRecords" class="csl-entry">

<span class="csl-left-margin">\[92\] </span><span class="csl-right-inline">A. Alten, When Does Persistent Agent Memory Become Accountable?, Scalytics blog, 2026. <https://www.scalytics.io/blog/agent-memory-governance-decision-records> (accessed October 26, 2026).</span>

</div>

<div id="ref-Talamadupula2026AgentMemory" class="csl-entry">

<span class="csl-left-margin">\[93\] </span><span class="csl-right-inline">K. Talamadupula, Oracle AI Agent Memory Brings Persistent Enterprise Context to NVIDIA OpenShell, Oracle Database blog, 2026. <https://blogs.oracle.com/database/oracle-ai-agent-memory-brings-persistent-enterprise-context-to-nvidia-openshell> (accessed October 26, 2026).</span>

</div>

<div id="ref-Ding2026AlwaysOn" class="csl-entry">

<span class="csl-left-margin">\[94\] </span><span class="csl-right-inline">T. Ding, A. Nannapaneni, B. Liu, L. Zhang, Always-On Agents: A Survey of Persistent Memory, State, and Governance in LLM Agents, arXiv preprint 2606.30306v1 (2026). https://doi.org/[10.48550/arXiv.2606.30306](https://doi.org/10.48550/arXiv.2606.30306).</span>

</div>

<div id="ref-Xia2024EDDOps" class="csl-entry">

<span class="csl-left-margin">\[95\] </span><span class="csl-right-inline">B. Xia, Q. Lu, L. Zhu, Z. Xing, D. Zhao, H. Zhang, Evaluation-Driven Development and Operations of LLM Agents: A Process Model and Reference Architecture, arXiv preprint 2411.13768v3 (2025). https://doi.org/[10.48550/arXiv.2411.13768](https://doi.org/10.48550/arXiv.2411.13768).</span>

</div>

<div id="ref-MindForge2026Operationalisation" class="csl-entry">

<span class="csl-left-margin">\[96\] </span><span class="csl-right-inline">MindForge Consortium, AI Risk Management: Operationalisation Handbook, Monetary Authority of Singapore, 2026. <https://www.mas.gov.sg/-/media/mas-media-library/schemes-and-initiatives/ftig/project-mindforge/mindforge-ai-risk-management-operationalisation-handbook.pdf> (accessed November 9, 2026).</span>

</div>

<div id="ref-MAS2026SAFR" class="csl-entry">

<span class="csl-left-margin">\[97\] </span><span class="csl-right-inline">Monetary Authority of Singapore, Safeguards for Agentic Finance at Runtime (SAFR), Monetary Authority of Singapore, 2026. <https://www.mas.gov.sg/-/media/mas-media-library/development/fintech/ai-safr/safr-v1-1.pdf> (accessed November 9, 2026).</span>

</div>

<div id="ref-CERTIn2026AIAudit" class="csl-entry">

<span class="csl-left-margin">\[98\] </span><span class="csl-right-inline">Indian Computer Emergency Response Team, AI Security Auditing Guidelines, CERT-In, 2026. <https://www.cert-in.org.in/PDF/AI_Security_Auditing_Guidelines.pdf> (accessed November 9, 2026).</span>

</div>

<div id="ref-Zhao2024ExpeL" class="csl-entry">

<span class="csl-left-margin">\[99\] </span><span class="csl-right-inline">A. Zhao, D. Huang, Q. Xu, M. Lin, Y.-J. Liu, G. Huang, ExpeL: LLM Agents Are Experiential Learners, in: Proceedings of the AAAI Conference on Artificial Intelligence, 2024: pp. 19632–19642. https://doi.org/[10.1609/aaai.v38i17.29936](https://doi.org/10.1609/aaai.v38i17.29936).</span>

</div>

<div id="ref-Wei2026AMemGuard" class="csl-entry">

<span class="csl-left-margin">\[100\] </span><span class="csl-right-inline">Q. Wei, T. Yang, Y. Wang, X. Li, L. Li, Z. Yin, Y. Zhan, T. Holz, Z. Lin, X. Wang, A-MemGuard: A Proactive Defense Framework for LLM-Based Agent Memory, in: Proceedings of the 43rd International Conference on Machine Learning, PMLR, 2026: pp. 134176–134202. <https://proceedings.mlr.press/v306/wei26ac.html> (accessed November 14, 2026).</span>

</div>

<div id="ref-Zhan2026AuthMemBench" class="csl-entry">

<span class="csl-left-margin">\[101\] </span><span class="csl-right-inline">Q. Zhan, R. Zhang, S. Guo, L. Zhao, Z. Liu, When Memory Becomes Authority: Benchmarking Authority Collapse at the Memory Consolidation Boundary, arXiv preprint 2608.01679v2 (2026). https://doi.org/[10.48550/arXiv.2608.01679](https://doi.org/10.48550/arXiv.2608.01679).</span>

</div>

<div id="ref-Xu2026PPMF" class="csl-entry">

<span class="csl-left-margin">\[102\] </span><span class="csl-right-inline">J. Xu, Y. Xiao, W. Shao, H. Liu, X. Li, Memory Provenance Laundering in LLM Agents: A Non-Amplification Firewall for Persistent Memory, arXiv preprint 2607.29167v1 (2026). https://doi.org/[10.48550/arXiv.2607.29167](https://doi.org/10.48550/arXiv.2607.29167).</span>

</div>

<div id="ref-Hettema2021Rationality" class="csl-entry">

<span class="csl-left-margin">\[103\] </span><span class="csl-right-inline">H. Hettema, Rationality Constraints in Cyber Defense: Incident Handling, Attribution and Cyber Threat Intelligence, Comput. Secur. 109 (2021). https://doi.org/[10.1016/j.cose.2021.102396](https://doi.org/10.1016/j.cose.2021.102396).</span>

</div>

<div id="ref-Zhu2026TierMem" class="csl-entry">

<span class="csl-left-margin">\[104\] </span><span class="csl-right-inline">Q. Zhu, S. Chen, R. Yu, Z. Wu, B. Wang, From Lossy to Verified: A Provenance-Aware Tiered Memory for Agents, arXiv preprint 2602.17913v1 (2026). https://doi.org/[10.48550/arXiv.2602.17913](https://doi.org/10.48550/arXiv.2602.17913).</span>

</div>

<div id="ref-Lam2026SSGM" class="csl-entry">

<span class="csl-left-margin">\[105\] </span><span class="csl-right-inline">C. Lam, J. Li, L. Zhang, K. Zhao, Governing Evolving Memory in LLM Agents: Risks, Mechanisms, and the Stability and Safety Governed Memory (SSGM) Framework, arXiv preprint 2603.11768v2 (2026). https://doi.org/[10.48550/arXiv.2603.11768](https://doi.org/10.48550/arXiv.2603.11768).</span>

</div>

<div id="ref-Margalit2026GovernedMemory" class="csl-entry">

<span class="csl-left-margin">\[106\] </span><span class="csl-right-inline">Y. Margalit, N. Cohen-Inger, E. Avram, R. Taig, O. Margalit, Governed Shared Memory for Multi-Agent LLM Systems, arXiv preprint 2606.24535v1 (2026). https://doi.org/[10.48550/arXiv.2606.24535](https://doi.org/10.48550/arXiv.2606.24535).</span>

</div>

<div id="ref-Souza2025ProvAgent" class="csl-entry">

<span class="csl-left-margin">\[107\] </span><span class="csl-right-inline">R. Souza, A. Gueroudji, S. DeWitt, D. Rosendo, T. Ghosal, R. Ross, P. Balaprakash, R. Ferreira da Silva, PROV-AGENT: Unified Provenance for Tracking AI Agent Interactions in Agentic Workflows, in: Proceedings of the 21st IEEE International Conference on e-Science, 2025: pp. 467–473. https://doi.org/[10.1109/eScience65000.2025.00093](https://doi.org/10.1109/eScience65000.2025.00093).</span>

</div>

<div id="ref-Drapeau2026ScalingRadar" class="csl-entry">

<span class="csl-left-margin">\[108\] </span><span class="csl-right-inline">R. Drapeau, S. Samant, Scaling Radar: Fighting fraud with agent-assisted machine learning, Stripe developer blog, 2026. <https://stripe.dev/blog/scaling-radar-fighting-fraud-with-agent-assisted-machine-learning> (accessed October 26, 2026).</span>

</div>

<div id="ref-Kaufman2011Leakage" class="csl-entry">

<span class="csl-left-margin">\[109\] </span><span class="csl-right-inline">S. Kaufman, S. Rosset, C. Perlich, Leakage in Data Mining: Formulation, Detection, and Avoidance, in: Proceedings of the 17th ACM SIGKDD International Conference on Knowledge Discovery and Data Mining, ACM, New York, NY, USA, 2011: pp. 556–563. https://doi.org/[10.1145/2020408.2020496](https://doi.org/10.1145/2020408.2020496).</span>

</div>

<div id="ref-FTC2019Apex" class="csl-entry">

<span class="csl-left-margin">\[110\] </span><span class="csl-right-inline">Federal Trade Commission, FTC v. Apex Capital Group, LLC, No. 2:18-cv-09573 (C.D. Cal.), First amended complaint, ECF 73, US District Court, Central District of California, 2019. <https://www.ftc.gov/system/files/documents/cases/apex_capital_first_amended_complaint_5-31-19.pdf> (accessed November 17, 2026).</span>

</div>

<div id="ref-FTC2019Madera" class="csl-entry">

<span class="csl-left-margin">\[111\] </span><span class="csl-right-inline">Federal Trade Commission, FTC v. Madera Merchant Services, LLC, No. 3:19-cv-00195 (W.D. Tex.), Complaint, ECF 10, US District Court, Western District of Texas, 2019. <https://www.ftc.gov/system/files/documents/cases/madera_complaint_for_permanent_injunction_and_other_equitable_relief.pdf> (accessed November 17, 2026).</span>

</div>

<div id="ref-FTC2020RevenueWire" class="csl-entry">

<span class="csl-left-margin">\[112\] </span><span class="csl-right-inline">Federal Trade Commission, FTC v. RevenueWire, Inc., No. 1:20-cv-01032 (D.D.C.), Complaint, ECF 1, US District Court, District of Columbia, 2020. <https://www.ftc.gov/system/files/documents/cases/revcomp3.pdf> (accessed November 17, 2026).</span>

</div>

<div id="ref-FTC2020Qualpay" class="csl-entry">

<span class="csl-left-margin">\[113\] </span><span class="csl-right-inline">Federal Trade Commission, FTC v. Qualpay, Inc., No. 6:20-cv-00945 (M.D. Fla.), Complaint, ECF 1, US District Court, Middle District of Florida, 2020. <https://storage.courtlistener.com/recap/gov.uscourts.flmd.377728/gov.uscourts.flmd.377728.1.0.pdf> (accessed November 17, 2026).</span>

</div>

<div id="ref-FTC2020CMS" class="csl-entry">

<span class="csl-left-margin">\[114\] </span><span class="csl-right-inline">Federal Trade Commission, FTC v. Complete Merchant Solutions, LLC, No. 2:20-cv-00864 (D. Utah), Complaint, ECF 2, US District Court, District of Utah, 2020. <https://www.ftc.gov/system/files/documents/cases/ftc_v._cms_-_complaint_for_posting.pdf> (accessed November 17, 2026).</span>

</div>

<div id="ref-FTC2021Moneta" class="csl-entry">

<span class="csl-left-margin">\[115\] </span><span class="csl-right-inline">Federal Trade Commission, FTC v. Moneta Management, LLC, No. 9:21-cv-81139 (S.D. Fla.), Complaint, ECF 1, US District Court, Southern District of Florida, 2021. <https://www.ftc.gov/system/files/documents/cases/1-main.pdf> (accessed November 17, 2026).</span>

</div>

<div id="ref-FTC2021AFTS" class="csl-entry">

<span class="csl-left-margin">\[116\] </span><span class="csl-right-inline">Federal Trade Commission, FTC v. Automatic Funds Transfer Services, Inc., No. 1:21-cv-02932 (D.D.C.), Complaint, ECF 1, US District Court, District of Columbia, 2021. <https://storage.courtlistener.com/recap/gov.uscourts.dcd.237253/gov.uscourts.dcd.237253.1.0_1.pdf> (accessed November 17, 2026).</span>

</div>

<div id="ref-US2023Nexway" class="csl-entry">

<span class="csl-left-margin">\[117\] </span><span class="csl-right-inline">United States, for the Federal Trade Commission, United States v. Nexway SASU, No. 1:23-cv-00900 (D.D.C.), Complaint, ECF 1, US District Court, District of Columbia, 2023. <https://www.ftc.gov/system/files/ftc_gov/pdf/nexway-complaint.pdf> (accessed November 17, 2026).</span>

</div>

<div id="ref-FTC2024BlueSnap" class="csl-entry">

<span class="csl-left-margin">\[118\] </span><span class="csl-right-inline">Federal Trade Commission, FTC v. BlueSnap, Inc., No. 1:24-cv-01898 (N.D. Ga.), Complaint, ECF 1, US District Court, Northern District of Georgia, 2024. <https://www.ftc.gov/system/files/ftc_gov/pdf/BlueSnapTriStar-Complaint_0.pdf> (accessed November 17, 2026).</span>

</div>

<div id="ref-FTC2026Nuvei" class="csl-entry">

<span class="csl-left-margin">\[119\] </span><span class="csl-right-inline">Federal Trade Commission, FTC v. Nuvei Corporation, No. 2:26-cv-06306 (D. Ariz.), Complaint, ECF 1, US District Court, District of Arizona, 2026. <https://search.ftc.gov/system/files/ftc_gov/pdf/Nuvei-Complaint.pdf> (accessed November 17, 2026).</span>

</div>

<div id="ref-FTC2026Humboldt" class="csl-entry">

<span class="csl-left-margin">\[120\] </span><span class="csl-right-inline">Federal Trade Commission, FTC v. 5967 Ventures, LLC, No. 2:26-cv-13303 (E.D. Mich.), Complaint, ECF 1, US District Court, Eastern District of Michigan, 2026. <https://storage.courtlistener.com/recap/gov.uscourts.mied.397838/gov.uscourts.mied.397838.1.0.pdf> (accessed November 17, 2026).</span>

</div>

<div id="ref-EleventhCir2017Universal" class="csl-entry">

<span class="csl-left-margin">\[121\] </span><span class="csl-right-inline">US Court of Appeals for the Eleventh Circuit, FTC v. WV Universal Management, LLC, No. 16-17727, 877 F.3d 1234 (11th Cir.), 2017. <https://www.courtlistener.com/opinion/4450999/federal-trade-commissioner-v-universal-processing-services-of-wisconsin/> (accessed November 22, 2026).</span>

</div>

<div id="ref-Universal2013FindingReport" class="csl-entry">

<span class="csl-left-margin">\[122\] </span><span class="csl-right-inline">Universal Processing Services of Wisconsin, LLC, Finding report: Reserve account issues, UPS Wisconsin. Exhibit 1, ECF 110-1, FTC v. WV Universal Management, LLC, No. 6:12-cv-01618 (M.D. Fla.), US District Court, Middle District of Florida, 2013. <https://www.courtlistener.com/docket/4226610/110/1/federal-trade-commission-v-wv-universal-management-llc/> (accessed November 22, 2026).</span>

</div>

<div id="ref-ApexReceiver2018Report" class="csl-entry">

<span class="csl-left-margin">\[123\] </span><span class="csl-right-inline">Temporary Receiver for Apex Capital Group, LLC, Preliminary report of temporary receiver. ECF 31, FTC v. Apex Capital Group, LLC, No. 2:18-cv-09573 (C.D. Cal.), US District Court, Central District of California, 2018. <https://www.courtlistener.com/docket/8438203/31/federal-trade-commission-v-apex-capital-group-llc/> (accessed November 22, 2026).</span>

</div>

<div id="ref-TransactPro2019Motion" class="csl-entry">

<span class="csl-left-margin">\[124\] </span><span class="csl-right-inline">SIA Transact Pro, Notice of motion and motion to dismiss. ECF 104, FTC v. Apex Capital Group, LLC, No. 2:18-cv-09573 (C.D. Cal.), US District Court, Central District of California, 2019. <https://www.courtlistener.com/docket/8438203/104/federal-trade-commission-v-apex-capital-group-llc/> (accessed November 22, 2026).</span>

</div>

<div id="ref-CDCal2020TransactProOrder" class="csl-entry">

<span class="csl-left-margin">\[125\] </span><span class="csl-right-inline">US District Court, Central District of California, Stipulated order for permanent injunction and monetary judgment (SIA Transact Pro defendants). ECF 142, FTC v. Apex Capital Group, LLC, No. 2:18-cv-09573 (C.D. Cal.), 2020. <https://www.courtlistener.com/docket/8438203/142/federal-trade-commission-v-apex-capital-group-llc/> (accessed November 22, 2026).</span>

</div>

<div id="ref-MaderaReceiver2020Report" class="csl-entry">

<span class="csl-left-margin">\[126\] </span><span class="csl-right-inline">Temporary Receiver for Madera Merchant Services, LLC and B & P Enterprises, LLC, Receiver’s interim report. ECF 34, FTC and State of Ohio v. Madera Merchant Services, LLC, No. 3:19-cv-00195 (W.D. Tex.), US District Court, Western District of Texas, 2020. <https://www.courtlistener.com/docket/15975614/federal-trade-commission-v-madera-merchant-services-llc/> (accessed November 22, 2026).</span>

</div>

<div id="ref-MaderaReceiver2021Final" class="csl-entry">

<span class="csl-left-margin">\[127\] </span><span class="csl-right-inline">Receiver for Madera Merchant Services, LLC and B & P Enterprises, LLC, Unopposed motion for order approving the receiver’s final report and accounting. ECF 43, FTC and State of Ohio v. Madera Merchant Services, LLC, No. 3:19-cv-00195 (W.D. Tex.), US District Court, Western District of Texas, 2021. <https://www.courtlistener.com/docket/15975614/federal-trade-commission-v-madera-merchant-services-llc/> (accessed November 22, 2026).</span>

</div>

<div id="ref-Kumar2026" class="csl-entry">

<span class="csl-left-margin">\[128\] </span><span class="csl-right-inline">A.A. Kumar, Loopjacking: Hijacking Human-in-the-Loop Approval, arXiv preprint 2609.21081v1 (2026). https://doi.org/[10.48550/arXiv.2609.21081](https://doi.org/10.48550/arXiv.2609.21081).</span>

</div>

<div id="ref-InvariantLabs2025" class="csl-entry">

<span class="csl-left-margin">\[129\] </span><span class="csl-right-inline">L. Beurer-Kellner, M. Fischer, MCP Security Notification: Tool Poisoning Attacks, Invariant Labs, 2025. <https://invariantlabs.ai/blog/mcp-security-notification-tool-poisoning-attacks> (accessed October 19, 2026).</span>

</div>

<div id="ref-Greshake2023" class="csl-entry">

<span class="csl-left-margin">\[130\] </span><span class="csl-right-inline">K. Greshake, S. Abdelnabi, S. Mishra, C. Endres, T. Holz, M. Fritz, Not What You’ve Signed Up For: Compromising Real-World LLM-Integrated Applications with Indirect Prompt Injection, in: Proceedings of the 16th ACM Workshop on Artificial Intelligence and Security, 2023: pp. 79–90. https://doi.org/[10.1145/3605764.3623985](https://doi.org/10.1145/3605764.3623985).</span>

</div>

<div id="ref-Stripe2026ThreeDS" class="csl-entry">

<span class="csl-left-margin">\[131\] </span><span class="csl-right-inline">Stripe, Authenticate with 3D Secure, Stripe documentation, 2026. <https://docs.stripe.com/payments/3d-secure/authentication-flow> (accessed October 19, 2026).</span>

</div>

<div id="ref-Thomas2013" class="csl-entry">

<span class="csl-left-margin">\[132\] </span><span class="csl-right-inline">K. Thomas, D. McCoy, C. Grier, A. Kolcz, V. Paxson, Trafficking Fraudulent Accounts: The Role of the Underground Market in Twitter Spam and Abuse, in: Proceedings of the 22nd USENIX Security Symposium, 2013: pp. 195–210. <https://www.usenix.org/conference/usenixsecurity13/technical-sessions/paper/thomas> (accessed October 19, 2026).</span>

</div>

<div id="ref-Debenedetti2024" class="csl-entry">

<span class="csl-left-margin">\[133\] </span><span class="csl-right-inline">E. Debenedetti, J. Zhang, M. Balunovic, L. Beurer-Kellner, M. Fischer, F. Tramèr, AgentDojo: A Dynamic Environment to Evaluate Prompt Injection Attacks and Defenses for LLM Agents, in: Advances in Neural Information Processing Systems 37, Datasets and Benchmarks Track, 2024: pp. 82895–82920. https://doi.org/[10.52202/079017-2636](https://doi.org/10.52202/079017-2636).</span>

</div>

<div id="ref-Zhang2026Refund" class="csl-entry">

<span class="csl-left-margin">\[134\] </span><span class="csl-right-inline">S. Zhang, E. He, X. Zhan, S. He, R. Xiao, X. Yi, H. Li, Generative AI-Enabled Refund Fraud in Chinese E-Commerce: Investigation on Merchants and Platform Workers, arXiv preprint 2606.03215v1 (2026). https://doi.org/[10.48550/arXiv.2606.03215](https://doi.org/10.48550/arXiv.2606.03215).</span>

</div>

<div id="ref-Meltzer2025" class="csl-entry">

<span class="csl-left-margin">\[135\] </span><span class="csl-right-inline">J. Meltzer, V. Chadalapaka, How Stripe Radar responded to a new wave of card testing, Stripe blog, 2025. <https://stripe.com/blog/how-stripe-radar-responded-to-a-new-wave-of-card-testing> (accessed October 21, 2026).</span>

</div>

<div id="ref-Adyen2026RiskMonitoring" class="csl-entry">

<span class="csl-left-margin">\[136\] </span><span class="csl-right-inline">Adyen, Monitor risk performance, Adyen documentation, 2026. <https://docs.adyen.com/risk-management/dispute-and-fraud-monitoring> (accessed October 26, 2026).</span>

</div>

<div id="ref-Stripe2026DisputeAnalytics" class="csl-entry">

<span class="csl-left-margin">\[137\] </span><span class="csl-right-inline">Stripe, Disputes analytics, Stripe documentation, 2026. <https://docs.stripe.com/payments/analytics/disputes> (accessed October 26, 2026).</span>

</div>

<div id="ref-Stripe2026SigmaRun" class="csl-entry">

<span class="csl-left-margin">\[138\] </span><span class="csl-right-inline">Stripe, The Scheduled Query object, Stripe documentation, 2026. <https://docs.stripe.com/api/sigma/scheduled_queries/object> (accessed October 26, 2026).</span>

</div>

<div id="ref-Solozobov2026Synthesis" class="csl-entry">

<span class="csl-left-margin">\[139\] </span><span class="csl-right-inline">O. Solozobov, Governed Auditable Decisioning Under Uncertainty: Synthesis and Agentic Extension, arXiv preprint 2604.19112v2 (2026). https://doi.org/[10.48550/arXiv.2604.19112](https://doi.org/10.48550/arXiv.2604.19112).</span>

</div>

<div id="ref-Tang2026SAGEFin" class="csl-entry">

<span class="csl-left-margin">\[140\] </span><span class="csl-right-inline">R. Tang, Q. Liu, Y. Zhang, Y. Yang, X. Chen, C. Dong, Context Is Not Authority: Structured Runtime Governance for Financial Market Agents, arXiv preprint 2608.09025v2 (2026). https://doi.org/[10.48550/arXiv.2608.09025](https://doi.org/10.48550/arXiv.2608.09025).</span>

</div>

<div id="ref-Szpruch2026RuntimeGovernance" class="csl-entry">

<span class="csl-left-margin">\[141\] </span><span class="csl-right-inline">L. Szpruch, A. Sudjianto, T. Bhatti, G. Ang, Scalable Runtime Governance for Agentic AI in Financial Services, SSRN, 2026. <https://papers.ssrn.com/abstract=6567199> (accessed November 9, 2026).</span>

</div>

<div id="ref-Kilbertus2020Fair" class="csl-entry">

<span class="csl-left-margin">\[142\] </span><span class="csl-right-inline">N. Kilbertus, M. Gomez-Rodriguez, B. Schölkopf, K. Muandet, I. Valera, Fair Decisions Despite Imperfect Predictions, in: Proceedings of the Twenty Third International Conference on Artificial Intelligence and Statistics, PMLR, 2020: pp. 277–287. <https://proceedings.mlr.press/v108/kilbertus20a.html> (accessed October 21, 2026).</span>

</div>

</div>
