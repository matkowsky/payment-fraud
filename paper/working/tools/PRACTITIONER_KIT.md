# Testing the investigation records

## Who should read what

The paper is written first for three groups: teams about to put an AI agent into investigations, teams buying or building one, and risk and audit staff who set its controls. A fraud team with no agent in view can still use the three requirements as a checklist.

| If you are | Do this | Read | Skip |
|---|---|---|---|
| A fraud practitioner | Take the three requirements as a checklist | Section 1; Section 8.3; the ten conditions of Section 8.6 | Sections 2, 3 and 9; the audit; the evaluations |
| About to put an agent into investigations | The checklist, then check how the agent's records are kept | Also Sections 5.1, 6.2, 6.4, 6.5 and 7.3, and the traces in Sections 8.1 and 8.2 | Sections 2, 3 and 9 |
| Buying or building an agent | Put the acceptance questions below to the design review; run the conformance suites on sample histories | Also Section 5 and Supplement S4 and S5 | Sections 2 and 3 |
| Able to audit closed cases, or planning a study | The half-day first pass, then the full audit; later, a comparative study | Supplement S7.1 and Section 9 | Sections 2 and 3 |

Section numbers are the manuscript's.

### Acceptance questions for a design review

Ask these of any investigation agent, built or bought. A "no" is a gap to close or to accept in writing.

1. Outcomes (C1, rule OR-12). Before the system reads a missing outcome as none, does it check that the reporting window is defined and has ended, that the channel stayed open throughout with no gap in its recorded state, and that query access was full?
2. Searches (C2, rule IR-08). Does every "nothing found" name its sources? For each entity and source, do complete, unrestricted, empty query runs cover the whole period claimed? Is that coverage recorded by a gateway outside the agent?
3. Reuse (C3, rules IR-12 and IR-13). Is a person's release required before a conclusion enters shared memory, and is memory read only from items whose release is still in force?

Supplement S4 has the full rule list. To test records and not answers, write a few sample histories in the schemas and run the two conformance suites below.

### What the paper asks of you

No audit results have been received yet. The paper asks for them. If you run the audit, as a half-day first pass or in full, please share the aggregate results form under "Sharing the form" in the [audit instructions](closed_case_audit/README.md). The paper's next version reports every form received, with results against the records given the same prominence as results for them, so that later readers can see how often the failures occur in practice.

## Running the kit

Extract the review package and keep its folders together. Run the commands below from the extracted folder with Python 3.9 or later. Open [the supplement](../SUPPLEMENT_ANONYMOUS.pdf) there for the protocols and record definitions.

## Measure a local need using closed cases

An organization with access to closed investigations can estimate how often conclusions rested on incomplete searches, closed or immature reporting channels, or sources with a common origin. Start with the [audit instructions](closed_case_audit/README.md) and [coding sheet](closed_case_audit/CODING_SHEET.md). The instructions include a half-day first pass. Obtain organizational ethics and privacy review before examining staff work. Fix the case frame, sample size, period and two auditors in advance. Keep their roster and case-level codes locally.

Try the invented example first:

```sh
python3 tools/closed_case_audit/summarize.py tools/closed_case_audit/EXAMPLE_FORM.csv
```

For an authorized audit, draw cases at random. Have the auditors code independently, count first-code agreement, then reconcile differences. Enter aggregate counts in a local copy of the [blank form](closed_case_audit/RESULTS_FORM.csv) and run the same command on that copy. The JSON gives occurrence and confirmed-change shares among cases whose occurrence was settled. The all-case ranges show what remains possible when codes are unresolved. For the separate inventory question, it gives confirmed gaps, cases with no gap and unresolved cases out of all sampled cases. Record the coding-sheet revision so results collected under different F2 definitions remain distinguishable. A wide range signals missing information. Few failures with narrow bounds would weaken the case for collecting these records in this population. Sharing is optional. Share only approved aggregate results and optional descriptions screened for identifying or confidential details. The audit measures motivating failures; prevention requires a comparative test.

## Test schema conformance on synthetic histories

Engineers can use the included histories without an agent, platform access or private data. Run both suites:

```sh
python3 tools/outcome_conformance.py
python3 tools/investigation_conformance.py
python3 tools/negative_property.py
```

The first checks outcome histories against the schema and OR rules in S4.2. The second checks investigation and release histories, compares paired histories, and exercises the joint rule in S4.4. The third checks the ten conditions of manuscript Section 8.6 for reading silence as a negative, with one pair of histories for each field the decision needs. The suites accept valid histories and check specified rejections of invalid ones. An unexpected rejection of a permissible history or acceptance of a prohibited one warrants checking the record, the stated rule and the checker. Passing these fixtures establishes conformance on the supplied examples. It does not establish truthful records, human review or better decisions.

## Evaluate decision support in a later study

Supplement S7.1 lays out E1–E9. Select a question before examining results. E4 checks feasibility before E1–E3 and E9; E9(b) requires a holdout the platform already randomizes under its own authorization. For example, E1 compares the conclusions investigators reach with and without coverage and learned-time records. E5 compares the agent and reviewer with people using tools and with rules. E9(a) measures historical reclassification and E9(b) tests whether the resulting estimates are closer to a mature holdout reference. Fix the population, comparison, endpoints, treatment of missing data and decision criteria for the chosen study. Follow its authorization, privacy and ethics provisions. Report unfavorable and inconclusive outcomes.

The archived practitioner questionnaire (S8) closed early with zero responses. Its case materials and frozen scoring key document a historical exercise. The separate model experiment reports answers from model sessions. The key has no practitioner validation, and the archive is not an invitation to participate.
