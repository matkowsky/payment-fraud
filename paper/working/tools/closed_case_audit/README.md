# Closed-case audit kit

A way for a payment platform, processor or bank to measure, on its own closed investigation cases, how often the three failures occur that the paper's requirements target. It carries out "A first study within a quarter" in Supplement S7.1.

The case records, auditor roster and coding sheets stay within the organization. The optional results form carries aggregate counts and limited descriptive information.

## What the audit measures

For a random sample of closed cases, how often the index conclusion involved each failure, and how often correcting that failure would have changed the conclusion. The coding sheet defines one index conclusion per case and anchors the audit to when that version was first used.

- F1. An absence claim exceeded the combined coverage of the queries it relied on because their results were partial, truncated or limited in scope (requirement C2).
- F2. A categorical negative used a channel that was closed, interrupted without equivalent reporting opportunity, changed in meaning for the outcome claimed, had no defined window, or had not completed its applicable window or required evaluation wait. A benign inference from silence on a closed channel also qualifies. The coding sheet distinguishes qualified model-based inference and incomplete query coverage.

- F3. Records presented as independent corroboration trace to one root observation or to an earlier conclusion (requirement C3).

Revision 2 (17 December 2026) prospectively refines F2 and gives I1 an unresolved code. Record the instrument revision with the sampling plan. Keep earlier codes and reports under their original version. Do not pool different F2 definitions as one series.

A conclusion-changing correction materially changes the proposition or the uncertainty or qualification it requires. A wording-only change does not count.

I1 counts confirmed inventory gaps, settled cases without a gap and cases whose inventory needs cannot be settled, all out of the sample. It is a separate inventory check.

## What it cannot show

- Whether the specified records would have prevented a failure. It measures how often the failures occur.
- Anything about cases outside the sampling frame.

A result of no failures is a result. It would count against the need for the records and is reported with the same prominence as any other.

## Before you start

- The audit reviews identifiable staff's work on real case records. Get your organization's ethics and privacy review first.
- Fix the sampling frame, sample size and two auditors before any sampled case is opened. Record those choices locally. In the results form enter the frame and closure period in general terms, the number sampled and whether the frame, size and auditors were fixed in advance. Keep the auditor roster local.
- Before opening sampled cases, record where your system records the primary closing disposition, its supporting conclusion version and the first documented use of that version. Use the same index-conclusion rule for every case.
- Sample size: under an independent binomial case model, with 200 settled cases an exact 95 percent interval on any share is at most 14.3 points wide; with 160, at most 16.0. The script uses this model. Clustered or weighted samples need design-appropriate intervals; the unresolved-code ranges still describe the sampled counts.

## A half-day first pass

A team that cannot commit to the full audit can start smaller. A first pass shows whether the failures occur at all in your cases and whether the coding sheet works on your records. It does not estimate how often they occur.

1. Get the same ethics and privacy review as for the full audit.
2. Fix the frame and the two auditors. Draw 20 closed cases at random and fix their order.
3. Each auditor codes the cases separately, in that order, for half a day, and then stops. They do not confer until both have stopped. Time per case has not been measured: 20 cases in half a day assumes about 12 minutes a case.
4. Keep the cases both auditors completed. Then follow steps 3 to 5 below. In the form, enter the number of cases both completed as `cases_sampled`, and write "first pass" and the number drawn in `sampling_frame`.

Read the result with its interval. With 20 settled cases an exact 95 percent interval on any share can be 45.6 points wide, and no failure in 20 cases still allows a true share of 16.8 percent. Any failure found is a reason to run the full audit. Report a first pass and a full audit separately. A first pass can be shared on the same terms as a full audit.

## Steps

1. Draw the sample at random from the frame.
2. Two auditors code every case separately with [CODING_SHEET.md](CODING_SHEET.md). They do not confer until both have coded all cases.
3. Count agreement before any discussion. Then settle differences and record the final code for each case.
4. Fill in [RESULTS_FORM.csv](RESULTS_FORM.csv).
5. Run `python3 summarize.py RESULTS_FORM.csv`. It checks that the counts add up and prints occurrence and confirmed-change shares among cases whose failure occurrence is settled, with exact 95 percent intervals. The confirmed-change share counts only yes judgments; its interval does not resolve unknown impacts. For all sampled cases, occurrence ranges from confirmed occurrences to those plus occurrence-unsettled cases. Conclusion-changing failures range from confirmed changes to those plus impact-unknown and occurrence-unsettled cases. These ranges describe unresolved codes, not sampling uncertainty.

[EXAMPLE_FORM.csv](EXAMPLE_FORM.csv) shows a filled form. Its counts are invented; it explicitly assumes no unknown impacts. For each failure, the form now requires a separate impact-unknown count (`F1_change_unsettled`, `F2_change_unsettled`, `F3_change_unsettled`). An older form must supply these counts from its retained coding sheets before it can produce an impact range; missing counts must not be assumed zero.

The revision 2 form also requires `I1_unsettled`. To migrate an older inventory tally, recover the unknown count from local evidence; if it cannot be recovered, retain the earlier result under its original version. Adding an I1 count does not convert earlier F2 judgments into revision 2 codes. Use the revised instrument prospectively or explicitly recode under it and retain the prior coding.

For example, ten confirmed failures with zero confirmed changes and ten unknown impacts give an impact range of 0 to 100 percent, even when failure occurrence is settled in every case.

## Sharing the form

Sharing is optional. The paper asks for these results, from a first pass or a full audit, because it has none from real cases. If you share:

- Share only the aggregate results form. Describe the sampling frame and period broadly enough to avoid identifying cases, accounts, customers or staff. Review small counts and the inventory-gap descriptions for identifying detail before sharing. If the form cannot be shared without that detail, keep it local.
- Choose how you are identified: by name, by a description you write, such as "a European acquirer", or not at all.
- The form is added to this folder as received, and the paper's next version reports its counts. Results against the records get the same prominence as results for them.
- You may withdraw the form at any time before that version is released.
- Use the publication-stage contact supplied separately. If no contact has been supplied, retain the results locally.

## Files

- `CODING_SHEET.md`: what the auditors record for each case.
- `RESULTS_FORM.csv`: the blank form.
- `EXAMPLE_FORM.csv`: a filled form with invented counts.
- `summarize.py`: checks a form and computes the shares, intervals and ranges. Standard library only; Python 3.9 or later.
