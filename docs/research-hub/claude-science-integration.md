# Claude Science integration

Date: 2026-12-27. Status: built and tested on a branch; **not deployed**.

Claude Science is an analysis bench for evidence this site has already
published. It is not a study instrument, a rater or a publication path.

## The path

1. On the [Analysis desk](https://research.mazzeleczzare.com/prepare.html), choose a release. Step 04
   generates a request with that release's ID, its SHA-256 and the bench's SHA-256.
2. Paste the request into a Claude chat that has Claude Science.
3. Claude runs `claude_science_bench.py`, which downloads the release and
   `research_package.py`, checks both hashes and builds the usual package.
4. `receipt.json` records what was opened and its `permitted_use`.
5. The author reviews the draft. Publishing stays a separate, manual action.

## What the receipt allows

| Evidence | `permitted_use` starts with |
| --- | --- |
| No analyzed run | `execution-record-only` |
| Smoke release | `technical-only` |
| Pilot or confirmatory release | `exploratory` |
| Evidence the verifier refuses | `none`, with `status: refused` and the error |

A confirmatory release is still `exploratory` here, because the package is a
post-hoc analysis whatever its source protocol says.

## Design choices

- **No second set of statistics.** The bench calls the published verifier, so
  Claude Science and the command line give the same numbers.
- **The verifier is pinned by hash** because it is downloaded and executed.
  Changing `research_package.py` means updating `VERIFIER_SHA256` in the bench,
  then `BENCH_SHA256` in `prepare.js`. Tests fail until both match.
- **Refused evidence leaves a receipt.** Wrong bytes write nothing.
- **The request holds only IDs and hashes,** never text from a record.

## Limits

- The hashes and scripts come from the same site. A match shows consistency,
  not independent notarization.
- `permitted_use` is a label. It cannot stop a reader or a model from
  overclaiming; the author's review does that.
- Claude would be analyzing model behavior, and may analyze Claude models in
  future. Name the model in any write-up and disclose that relationship.
- Private runs and Persona Integrity material are out of scope. The bench reads
  the public release API and has no credential.

## Verified on 2026-12-27

Both public smoke releases were opened in Claude Science with Python 3.13. Each
`analysis.json` was byte-identical to a direct run of the live verifier.

| Release | Analyzed / planned | `permitted_use` |
| --- | --- | --- |
| `rel_eb5c703f-d012-4f4e-ab1d-cea28ba48642` | 1 / 1 | technical-only |
| `rel_4cf968d3-f45f-496e-8270-84ce6af56271` | 0 / 1 (failed) | execution-record-only |

The bench was run from the branch, not downloaded from the site, because it is
not deployed. No pilot release exists yet, so the `exploratory` path has only
been tested on synthetic data.
