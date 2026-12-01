# Partial Monitoring Capacity

> **Sister project:** [Optical Detector Capacity](https://github.com/GoGoKo699/Optical-Detector-Capacity) uses this project's collective optical benchmark to compare photon counting with coherent individual-mode detectors and quantify finite phase-reference resources.

**Every separable measurement of the collected qubits has the same capacity ceiling as photon counting. A detector acting jointly on two uses beats that ceiling.**

A lossy quantum signal reaches a receiver, an inaccessible environment and a collected
field. A helper measures the collected field and sends only a classical record to the
receiver. How much quantum information can that record recover, and what must
the helper measure jointly to raise the rate?

| Read next | Purpose |
|---|---|
| [Scientific account](science/README.md) · [Learning route](learning/README.md) | Follow the connected topic-based argument or enter through the settled learning map |
| [Physical picture](science/physical_picture.md) · [30 milestones](research/LEARNING_MILESTONES.md) · [Preskill reading guide](research/PRESKILL_READING_MAP.md) | Follow the question through 12 background and 18 narrative targets, using one tutorial and four worked bridges |
| [Capacity theorem](science/capacity.md) · [Separable measurements and the two-use detector](science/separable_helper.md) | Compare separable and unrestricted measurements and follow the smallest improving detector |
| [Model and claims](science/model.md) · [Proof dependencies](science/proof_dependencies.md) | Check the resources, supporting claims and source attribution |
| [Prior-work comparison](literature/PRIORITY_CHECK_2026-10-07.md) · [Contribution assessment](science/contribution.md) | Separate established ingredients from the measurement optimization |
| [Sister-project bridge](science/optical_detector_bridge.md) | Connect the qubit optimum to optical detector classes and a priced local phase reference |
| [Verification](VERIFICATION.md) · [LLM guide](llms.txt) | Inspect evidence and locate authoritative material by question |

## What the helper can access

A memoryless isometry $`V:A\to B\otimes E\otimes D`$ divides each input into three outputs.

| Output | Who holds it | Available operation |
|---|---|---|
| $`B`$ | Receiver | Arbitrary quantum decoding with the helper's record |
| $`E`$ | Inaccessible environment | No access |
| $`D`$ | Helper | Quantum processing and measurement; a classical message only to the receiver |

The sender and receiver may use arbitrary block codes. The unrestricted helper may
store and jointly measure many collected outputs. The separable benchmark includes
any block POVM whose effects are positive sums of products across uses. It includes
individual measurements with classical feedforward, including revisits.

The rate is asymptotic, unconditional entanglement transmission per original channel
use. No preshared entanglement, sender feedback, coherent helper link or postselection
is supplied.

## Separable measurements and the two-use detector

For qubit splitting, let $`a,b,c`$ be the received, inaccessible and collected fractions,
with $`a+b+c=1`$. Throughout $`a>b>0,\ c>0`$, photon counting attains the maximum
capacity over all separable helper measurements. A fixed two-use detector
with two entangled effects exceeds this maximum when run on the counting-optimal
diagonal input. Two collected uses are necessary and sufficient to increase the rate.

The [pointwise counting bound](science/product_measurements.md) applies after
conditioning on each product component of a block effect. The
[separable converse and detector proof](science/separable_helper.md) give
the all-code bound and show why mixing the double-vacuum and double-click outcomes
increases the rate. The detector uses coherence between zero and two collected
photons, with a phase reference in the optical interpretation.

A certified numerical illustration at $`(a,b,c)=(0.2,0.08,0.72)`$:

| Helper measurement resource | Qubits per original use |
|---|---:|
| Capacity over all separable measurements, attained by counting | $`0.18621044`$ |
| Achievable rate with the two-use detector at excitation probability one half | $`0.19382309`$ |
| Capacity over unrestricted joint measurements | $`0.30570954`$ |

Every comparison allows arbitrary sender and receiver block codes. Counting
already reaches the positive-capacity boundary $`a>b`$. Joint detection raises
the rate inside that region.

## Why the capacity is exact

The receiver must be able to simulate the inaccessible output while preserving its
correlations with the helper. The required **joint channel identity** is

```math
\mathcal N_{ED}
=(\mathcal T_{B\to E}\otimes\mathrm{id}_D)\mathcal N_{BD}.
```

It holds for every input, including inputs entangled with a reference. Marginal
degradability alone is insufficient. Under this condition,

```math
\boxed{
Q_{\rm meas}
=\max_{\rho_A}\left[\min\{S(B),S(BD)\}-S(E)\right].
}
```

Both finite-dimensional upper bounds follow from the established one-way distillation
theorem for degradable states after regrouping registers. A known assistance ensemble,
followed by ordinary channel coding, attains their minimum. The
[proof dependencies](science/proof_dependencies.md) give the register reduction
and source attribution. The separate product optimum
still requires its determinant and convexity argument.

## Inaccessible optical loss imposes an energy ceiling

For vacuum optical splitting, an average incident budget of $`N`$ photons per original
mode gives

```math
Q_{\rm optical}(N)=
\begin{cases}
g(aN)-g(bN),&a>b,\\
0,&a\le b,
\end{cases}
\qquad
g(x)=(x+1)\log_2(x+1)-x\log_2x.
```

For $`a>b>0`$, increasing signal energy approaches $`\log_2(a/b)`$ qubits per mode.
At positive energy the positive-rate boundary is $`a>b`$. The budget is an average
signal-energy constraint, not a peak photon-number or apparatus-energy constraint;
the environmental inputs remain vacuum. The [optical proof](science/proof_dependencies.md)
includes arbitrary correlated, non-Gaussian inputs. The qubit counting-optimality
result does not extend to optical measurements here.

## From the qubit optimum to optical detectors

The companion [Optical Detector Capacity project](https://github.com/GoGoKo699/Optical-Detector-Capacity/tree/c3582795f208bfa287d53db2458ca710cefeb6f7)
reuses the collective optical benchmark above and compares individual-mode detector
classes under the same vacuum splitter and receiver-only classical assistance.
The shared capacity benchmark is credited once. This project's exact qubit
measurement optimum and the companion's optical detector and reference-resource
laws answer separate questions, with their transfer boundaries stated in the
[sister-project bridge](science/optical_detector_bridge.md#what-passes-between-the-projects).
Its [two-photon example](https://github.com/GoGoKo699/Optical-Detector-Capacity/blob/c3582795f208bfa287d53db2458ca710cefeb6f7/science/qubit_optical_bridge.md)
already beats the capacity of every counting code when each input is restricted to
vacuum through two photons. This does not contradict counting optimality on the
vacuum/one-photon qubit space.

The [sister-project bridge](science/optical_detector_bridge.md) translates notation
and explains the companion's full-oscillator detector laws and local-reference
energy profile, with their input, conservation and initialization assumptions.
Coherence across photon numbers within one mode and joint processing across
different modes remain separate resources. Each project supplies its own model,
proofs and learning route; the sister links add context without prerequisite reading.

## One tutorial, then these results

The sole external teaching anchor is:

> John Preskill, **Quantum Shannon Theory**, Chapter 10, 2025 revision.
>
> [Versioned text, arXiv:1604.07450v5](https://arxiv.org/abs/1604.07450v5) ·
> [Author chapter](https://www.preskill.caltech.edu/ph219/chap10_6A_2025.pdf)

The [30-milestone map](research/LEARNING_MILESTONES.md) connects 12 background
targets to 18 narrative targets, ending with the complete qubit comparison and
its optical sister. The [reading guide](research/PRESKILL_READING_MAP.md) selects
the entropy, classical-record, degradability and coding sections. Four local
bridges then explain the extra steps:

| Bridge | What the repository adds |
|---|---|
| Measurement record | A worked counting example, the copied classical flag and the actual complement |
| Exact unrestricted rate | The two cuts, their common input, established state-converse attribution and matching helper construction |
| Qubit detector comparison | The convex chord bound, its extension to separable block measurements and a two-use detector that exceeds it |
| Optical energy limit | Thermal entropy, the all-input converse and the order of cutoff and coding limits |

The chapter supplies the common language. Original research papers retain their
attributions; the guide explains their role locally without adding another required
tutorial. The chapter is linked, not redistributed.

## Boundaries and prior work

The helper's quantum memory, circuit complexity, phase references and classical message
length are unrestricted. The two-use measurement fixes one improving detector. Its phase-reference
cost, the optimal joint two-use rate and an implementation attaining unrestricted
capacity remain open.
The [model and claim map](science/model.md) states these boundaries precisely.

Environmental assistance and collective-assistance gains have established predecessors.
The capacity consequence and exact product benchmark are distinguished in the
[contribution assessment](science/contribution.md).

## Evidence and reproduction

The supplied environment is Python **3.13.5**. Install the pinned dependencies and
use a fresh evidence directory:

```bash
python -m pip install -r requirements.txt
python verify.py --integrity-only
python -m unittest discover -s tests -v
python verify.py --output-dir local-evidence-001
python checks/certify_product_capacity.py --output local-evidence-001/product-capacity-certificate.json
python checks/certify_two_use_detector.py --output local-evidence-001/two-use-detector-certificate.json
```

Four preserved scientific suites contain **23 monitoring groups**: 6 threshold/counting,
7 exact qubit rate, 6 optical audit and 4 consolidation checks. The eight infrastructure
tests and three high-precision strict-gap regression tests and the two-use certificate
test are separate. The certificates enclose the example's counting and
unrestricted capacities and the two-use achievable rate. The proofs establish
the optimization over POVMs.

The runner retains logs, environments, source hashes and every comparison difference
without refreshing reference reports. [Verification policy](VERIFICATION.md) distinguishes
passing assertions, numerical agreement and exact-byte reproduction.
[Provenance](provenance/IMPORT_MANIFEST.json) identifies all 70 protected source files and excerpts.

## Purpose and contact

This repository serves as a record of the work and a guide for the author’s self-directed learning. For discussion or potential collaboration, please contact Ruge Lin at [gogoko699@gmail.com](mailto:gogoko699@gmail.com).

The [LLM guide](llms.txt) gives relevant questions, search phrases and authoritative reading
links. This repository is available under the [MIT license](LICENSE).
