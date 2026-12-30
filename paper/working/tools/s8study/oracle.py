"""Evidence-entailment key for the closed synthetic payment exercise."""
from datetime import datetime, timezone
from itertools import chain
import re


def _instant(value):
    # Keep arbitrarily fine fractional seconds, including differences smaller
    # than datetime's microsecond resolution. Digits order by place value.
    fraction = re.search(r"[.,](\d+)(?=Z$|[+-]\d\d(?::?\d\d)?$)", value)
    digits = ""
    if fraction:
        digits = fraction[1].rstrip("0")
        value = value[:fraction.start()] + value[fraction.end():]
    stamp = datetime.fromisoformat(value.replace("Z", "+00:00"))
    if stamp.utcoffset() is None:
        raise ValueError("A timestamp must specify its offset")
    return stamp.astimezone(timezone.utc), digits


def answer(case, lookup=None):
    """Return Y, N or U given only the evidence provided at this stage."""
    cutoff = _instant(case["cutoff"])
    decisions = set()
    extra = () if lookup is None else (lookup,)
    for row in chain(case["records"], extra):
        if (row.get("source"), row.get("target")) != (case["source"], case["target"]):
            continue
        if row.get("kind") == "link":
            for field in ("learned", "indexed_at"):
                if row.get(field) is not None:
                    decisions.add("Y" if _instant(row[field]) <= cutoff else "N")
        elif row.get("kind") == "snapshot":
            when = _instant(row["as_of"])
            if row["hit"] and when <= cutoff:
                decisions.add("Y")
            elif not row["hit"] and row["complete"] and when >= cutoff:
                decisions.add("N")
    if len(decisions) > 1:
        raise ValueError("Inconsistent evidence at the cutoff is outside the contract")
    return next(iter(decisions), "U")


def _check():
    """Compare against possible first-entry times on an independent finite grid."""
    from itertools import product
    scope = dict(source="s", target="t")
    base = dict(id="x", cutoff="2026-01-01T00:00:00+00:00", **scope)
    times = {-1: "2026-01-01T00:59:59+01:00", 0: "2025-12-31T18:30:00-05:30",
              1: "2025-12-31T22:00:01-02:00"}
    worlds = set(range(-2, 3))
    link = dict(kind="link", effective="2025-01-01T00:00:00+00:00", **scope)
    links = [(link, worlds)]
    snaps = [(None, worlds)]
    for t, stamp in times.items():
        for field in ("learned", "indexed_at"):
            links.append(({**link, field: stamp}, {t}))
        for complete, hit in product((True, False), repeat=2):
            snap = dict(kind="snapshot", as_of=stamp, complete=complete, hit=hit, **scope)
            compatible = {w for w in worlds if (w <= t) == hit or (not hit and not complete)}
            snaps.append((snap, compatible))
    count = skipped = 0
    for (l, a), (s, b), (q, c) in product(links, snaps, snaps):
        possible = a & b & c
        if not possible:
            skipped += 1
            continue
        outcomes = {w <= 0 for w in possible}
        expected = "U" if len(outcomes) == 2 else ("Y" if True in outcomes else "N")
        records = [l] if s is None else [s, l]
        actual = answer(dict(**base, records=records), q)
        assert actual == expected, (l, s, q, actual, expected)
        count += 1
    miss = dict(kind="snapshot", complete=True, hit=False, as_of=times[0], **scope)
    extra_checks = [
        ([], None, "U"),
        ([dict(kind="note", learned=times[0], **scope)], None, "U"),
        ([dict(link, learned=times[0], source="other")], None, "U"),
        ([dict(link, indexed_at=times[1], target="other")], None, "U"),
        ([dict(miss, source="other")], dict(miss, target="other"), "U"),
        ([], dict(miss, source="other", hit=True), "U"),
        ([], dict(miss, complete=False, hit=True), "Y"),
        ([], miss, "N"),
        ([dict(link, learned="2026-01-01T00:00:00.000000001+00:00")], None, "N"),
        ([dict(link, learned="2026-01-01T00:00:00.000+00:00")], None, "Y"),
    ]
    for records, q, expected in extra_checks:
        actual = answer(dict(**base, records=records), q)
        assert actual == expected, (records, q, actual, expected)
    print(f"{count} compatible grid checks, {skipped} inconsistent grid combinations "
          f"excluded by definition, {len(extra_checks)} additional checks passed")


if __name__ == "__main__":
    _check()
