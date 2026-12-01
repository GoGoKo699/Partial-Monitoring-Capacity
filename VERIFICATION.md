# Verification policy

The scientific derivations are analytical. The checks reproduce finite identities
and scalar evaluations; they do not replace the capacity proofs.

## Scientific suites and protected sources

Four scientific scripts and their reference reports contain 23 groups: 6
threshold/counting, 7 qubit-rate, 6 optical-audit and 4 consolidation checks.
Their assertions and tolerance values are fixed. These are finite diagnostic
models, not full coding simulations.

Seventy source files and excerpts, including the license, are pinned by byte count
and SHA-256 in [the import manifest](provenance/IMPORT_MANIFEST.json). The eight
infrastructure tests are counted separately from the scientific groups.

Three additional [strict-gap regression tests](tests/test_strict_gap.py) use
120-decimal-digit arithmetic to compare direct entropy differences with the mixed
differences and their lower bounds, including cancellation-sensitive inputs near
the boundaries. They also check the second derivative, the common product-optimal
input and endpoint consistency. These finite safeguards do not prove universal
strictness; the [analytical corollary](science/product_measurements.md#4-strict-collective-advantage-throughout-the-qubit-interior)
does. A fourth regression test runs the two-use rate certificate. Run all twelve tests with `python -m unittest discover -s tests -v`.

## Fresh run

`python verify.py --output-dir NEW_DIRECTORY` refuses an existing directory. It records before/after integrity, exact source hashes, the tracked source ZIP, Python/dependency versions, every original log and report, and field-by-field comparisons against the preserved references. The result identifies the actual local commit and staged source tree. The runner never regenerates originals.

An assertion pass, numerical agreement and byte equality are separate report fields. A report may pass while recording nonidentical floating-point bytes. All changed fields, including small diagnostics, remain visible.

For cross-environment comparisons, finite float values use relative tolerance **1e-9** and absolute tolerance **2e-11**. This comparison is additional to each suite's assertions. Types, shapes, dictionary keys, strings, Boolean values and integers must match exactly; nonfinite values are rejected. A discrepancy is not permission to refresh a reference or weaken a test.

## Exact product-capacity certificate

The [counting-optimality proof](science/product_measurements.md) has one additional arithmetic certificate, counted separately from the original 23 groups, eight infrastructure tests and three strict-gap regression tests. After the runner creates its new evidence directory, run:

```bash
python checks/certify_product_capacity.py --output NEW_DIRECTORY/product-capacity-certificate.json
```

The standard-library script uses integer/rational arithmetic only: an exact polynomial derivative-sign bracket, strict concavity, a tangent upper bound and logarithm series with explicit remainder bounds. It encloses the product rate, unrestricted rate and their difference for the fixed example, and records its own source hash. It creates its destination exclusively and neither reads nor changes original reference reports. This certifies the scalar evaluation conditional on the analytical POVM-optimality theorem, not the theorem itself.

The hosted workflow runs this as a dedicated step and includes its JSON in the
evidence artifact. Inspect the certificate alongside the four suite reports.
Numerical agreement in those suites cannot substitute for this exact-arithmetic
certificate.

## Two-use detector certificate

The [separable measurement theorem](science/separable_helper.md) gives an
achievable two-use rate with the same splitter parameters. The following command
retains the exact rational certificate, including the comparison against the
optimized counting rate.

```bash
python checks/certify_two_use_detector.py --output NEW_DIRECTORY/two-use-detector-certificate.json
```

The certificate uses integer square roots for the two eigenvalues of each corner
block and reuses the logarithm enclosures in the original counting certificate.
The test suite runs this certificate. The numerical comparison uses one input and
one splitter, while the proof establishes strictness throughout the qubit interior.

## Local versus hosted

Local and hosted evidence identify their actual revisions separately. The
[Actions runs](https://github.com/GoGoKo699/Partial-Monitoring-Capacity/actions)
retain workflow evidence; [merged PR records](https://github.com/GoGoKo699/Partial-Monitoring-Capacity/pulls?q=is%3Apr+is%3Amerged)
record exact head and merged-main commits, run and artifact identities, source
matches and report differences. Evidence applies to its recorded revision.

The hosted workflow checks out the PR head or push SHA, uses read-only repository permissions, installs the pinned dependencies, and uploads raw verification artifacts even after a failure. Review the artifact's commit, source hashes, protected-file checks, all original assertion outcomes and every report difference. After merging, inspect the actual merged-main run separately.

The scientific verification workflow uses major-version references for [checkout](https://github.com/actions/checkout)
and [setup-python](https://github.com/actions/setup-python), rather than immutable
action SHAs. Contributor procedures are in [repository maintenance](.github/MAINTENANCE.md).

No forced merge, administration override, automatic reference refresh or private credential is included.

## Hosted mathematical display

The separate [Check hosted mathematics workflow](.github/workflows/hosted-math.yml)
checks the exact PR head or pushed commit in GitHub's actual renderer. It reads
the full [reader-page scope](verification/hosted/pages.txt), inventories every
inline and display expression, and captures each page at widths of 1440 and
760 pixels. The capture compares source-derived mathematics with the rendered
expressions and applies the [text contract](verification/hosted/math-contract.json)
for headline results. Source syntax checks alone do not establish this hosted
result.

The workflow can be rerun through `workflow_dispatch`; its commands also give
the pinned browser/compiler dependencies for a local reproduction using
[the capture program](verification/hosted/capture_hosted_math.cjs), a full commit
SHA and a fresh output directory. Its retained artifact contains the source
inventory, revision and hashes, captured HTML, wide and narrow screenshots,
expression checks and `hosted-report.json`. Inspect that report's page scope,
viewport coverage, failures and revision before using its status as evidence.

Visual review remains separate: inspect representative screenshots and every
flagged or repaired expression for legibility, omitted operands, relation signs
and layout. A successful automated comparison is neither an analytical proof
nor a record that this visual review occurred. Revision-specific PR receipts
record the actual workflow runs, artifact identities, performed visual review
and any limitations; the protocol here does not assert an unobserved pass.
