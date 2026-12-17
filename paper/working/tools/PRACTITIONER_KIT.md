# Testing the investigation records

Extract the review package and keep its folders together. Run the commands below from the extracted folder with Python 3.9 or later. Open [the supplement](../SUPPLEMENT_ANONYMOUS.pdf) there for the protocols and record definitions.

## Measure a local need using closed cases

An organization with access to closed investigations can estimate how often conclusions rested on incomplete searches, closed or immature reporting channels, or sources with a common origin. Start with the [audit instructions](closed_case_audit/README.md) and [coding sheet](closed_case_audit/CODING_SHEET.md). Obtain organizational ethics and privacy review before examining staff work. Fix the case frame, sample size, period and two auditors in advance. Keep their roster and case-level codes locally.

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
```

The first checks outcome histories against the schema and OR rules in S4.2. The second checks investigation and release histories, compares paired histories, and exercises the joint rule in S4.4. The suites accept valid histories and check specified rejections of invalid ones. An unexpected rejection of a permissible history or acceptance of a prohibited one warrants checking the record, the stated rule and the checker. Passing these fixtures establishes conformance on the supplied examples. It does not establish truthful records, human review or better decisions.

## Evaluate decision support in a later study

Supplement S7.1 lays out E1–E9. Select a question before examining results. E4 checks feasibility before E1–E3 and E9; E9(b) requires a holdout the platform already randomizes under its own authorization. For example, E1 compares the conclusions investigators reach with and without coverage and learned-time records. E5 compares the agent and reviewer with people using tools and with rules. E9(a) measures historical reclassification and E9(b) tests whether the resulting estimates are closer to a mature holdout reference. Fix the population, comparison, endpoints, treatment of missing data and decision criteria for the chosen study. Follow its authorization, privacy and ethics provisions. Report unfavorable and inconclusive outcomes.

The archived practitioner questionnaire (S8) closed early with zero responses. Its case materials and frozen scoring key document a historical exercise. The separate model experiment reports answers from model sessions. The key has no practitioner validation, and the archive is not an invitation to participate.
