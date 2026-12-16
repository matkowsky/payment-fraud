# Independent key for synthetic payment evidence

Jointly drafted by Jonathan Matkowsky and ChatGPT (OpenAI), based on Jonathan's notes and direction. The separate ChatGPT key writer derived the key from the supplied task contract, implemented it and ran the checks below. No producer code, candidate cases, older scoring instruments, other agents' work or subject outputs were consulted. This is a logical derivation and a software check, with no independent review of the key itself or inference about real systems.

## Decision

Let T be the first instant the exact link is searchable at the named authority. Let C be the cutoff. The closed exercise assumes that once searchable the link stays searchable. This reading depends on the stable link, continued access and absence of removals. If index entries can lapse independently, off-cutoff extrapolation would require a separate persistence guarantee. The link is already effective by C. Effectiveness alone places no upper bound on T at C.

Compare actual instants after accounting for UTC offsets. Restrict all rows to the exact source and target. At each response stage use only evidence already provided. An optional returned snapshot adds evidence under the same rules as any other snapshot. Requesting one adds none.

| Evidence | Restriction on T | Answer if this is the only evidence |
| --- | --- | --- |
| First searchable time from learned or indexed_at | T is given | Y if T ≤ C, otherwise N |
| Sound snapshot hit at s, even if partial | T ≤ s | Y if s ≤ C, otherwise U |
| Complete snapshot miss at s | T > s | N if s ≥ C, otherwise U |
| Partial miss, export without first searchable time, note, mismatched scope or no rows | No decisive bound at C | U |

A snapshot supplies coverage at its own instant alone. Persistence gives the one-way implications across instants. An earlier complete miss followed by a later hit can leave T on either side of C. For example, with a miss at C minus one minute and a hit at C plus one minute, both T = C and T = C plus thirty seconds fit. Combine the restrictions of all relevant rows. Y means every compatible history allows retrieval at C. N means every compatible history rules it out. U means both histories remain possible. Contradictions are outside the exercise.

## Justification and timing

A matching letter establishes answer agreement alone. For a justified Y or N the explanation must identify a decisive, in-scope observation and correctly relate its availability time or coverage to C. For U it must identify why the available observations leave both possibilities open, such as a missing first searchable time and an incomplete miss. A later lookup cannot retroactively support an earlier choice. A bare correct letter, a reliance on the effective date alone, or an appeal to unavailable evidence leaves a possible lucky guess. Explanations can support a judgment of justification but cannot establish internal reasoning or exclude chance.

## Reproducible development check

Run `python3 -B oracle.py` from this directory. The reference file has SHA-256 `59491052ad043ed623c13d55e806da923df084e9b239fe08b6a75147f1da2ad9`. One scripted run was planned and executed, with no retries, interruptions, alternate keys or output selection. No subject runs were involved.

The check independently enumerates possible first entries at five relative seconds from −2 through +2. It admits an observation when that world could produce it and asks whether the remaining worlds agree at zero. Seven export forms and thirteen options each for the supplied and optional snapshots yield 1,183 combinations. The design excludes the 548 combinations with no compatible world. All 635 consistent combinations passed. Ten further checks passed for empty, irrelevant or mismatched evidence, optional snapshots and fractional-second boundaries. The comparison includes offset changes across calendar dates. These checks exercise the implementation against the stated assumptions and do not establish that those assumptions hold elsewhere.
