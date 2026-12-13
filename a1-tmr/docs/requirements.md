# A1 — TMR & Fault Injection: Requirements

## 1. Objective

Quantify how much each TMR variant reduces the probability of an observable
output error under simulated single-event upsets (SEUs), as a function of the
number of upsets per run, and what that protection costs in LUTs, FFs and Fmax
on an Artix-7 (xc7a100t).

## 2. Stakeholders and use

| Stakeholder | What they need | How they use the result |
|---|---|---|
| CERN reviewer (summer student selection) | 60-second evidence that the applicant understands SEE mitigation | README: block diagram, main figure, cost table, limits |
| Referee / advisor | Credible, honestly scoped work | Limits section, decision log |
| Me (interview) | Numbers I can defend | Every claim traced to a test or report (§6) |

## 3. Designs and variants

**D1 — counter.** 32-bit up-counter, synchronous reset, enable input.
Output: `count[31:0]`.

**D2 — packet parser FSM.** Byte-stream input (`byte[7:0]`, `valid`).
Frame: `0xA5 | LEN (1–8) | payload[LEN] | XOR checksum`.
Outputs: `pkt_done` (1-cycle pulse), `pkt_ok`, `pkt_count[7:0]` (good packets).
Invalid LEN or bad checksum → `pkt_done` with `pkt_ok=0`, back to hunting for `0xA5`.

| Variant | Description | Priority |
|---|---|---|
| V0 | Plain, unprotected | Must |
| V1 | TMR: triplicated registers, single output voter, copies evolve independently | Must |
| V2 | TMR with refresh: triplicated voters in the feedback path (each copy's next state is computed from the voted state) | Should |
| V3 | V2 + transient faults (SETs) injected on voter outputs | Could (bonus) |

## 4. Definitions

- **SEU:** inversion of exactly one flip-flop's stored value between two clock
  edges. Targets are drawn uniformly from *all* state FFs of the variant. A TMR
  variant therefore has ~3× more targets; this is intentional, since the larger
  sensitive area is part of TMR's real cost.
- **Run:** reset, then W = 2000 cycles of seeded random stimulus, with k SEUs at
  uniformly random (cycle, FF) pairs inside the window.
- **Mismatch:** any cycle in which any output differs from the golden model.
- **Failed run:** a run with ≥1 mismatch. Sub-classes: *transient* (outputs match
  the golden model again by the end of the run) and *persistent* (they do not).
- **P_fail(design, variant, k)** = failed runs / N.

## 5. Requirements

| ID | Requirement | Priority | Verification |
|---|---|---|---|
| REQ-01 | All variants of a design shall expose identical ports; the testbench shall select a variant with a single parameter and no other change. | Must | Inspection + Test |
| REQ-02 | Without injection, every variant shall match the golden model on every cycle for ≥10⁵ cycles of random stimulus. | Must | Test |
| REQ-03 | The injector shall flip a specified FF at a specified cycle and change exactly one bit, as confirmed by reading the state back before and after. | Must | Test + Demonstration (waveform) |
| REQ-04 | V1 and V2 shall show zero mismatches in an exhaustive single-SEU sweep: every FF × ≥5 injection cycles. | Must | Test (exhaustive) |
| REQ-05 | The campaign shall report P_fail for k ∈ {1, 2, 4, 8, 16, 32} for every implemented variant and both designs, with 95 % Wilson intervals. N shall give a half-width ≤ 0.02; for points with zero failures, N ≥ 1000 and the 95 % upper bound (≈3/N) is reported. | Must | Analysis |
| REQ-06 | Each run shall be fully determined by (design, variant, k, seed). One command shall regenerate every CSV and figure, and rerunning a seed shall reproduce an identical CSV row. | Must | Demonstration |
| REQ-07 | Every variant shall be synthesized out-of-context for xc7a100tcsg324-1 with identical settings. The FF count of the TMR variants shall be ≈3× that of V0, proving the redundancy was not optimized away. LUT, FF, WNS and derived Fmax are reported. | Must | Inspection (Vivado reports) |
| REQ-08 | The full campaign shall finish in ≤4 h on my laptop. | Should | Test (measured) |

## 6. Traceability (fill in at phase 9)

| ID | Evidence (test / figure / report) | Status |
|---|---|---|
| REQ-01 | | |
| REQ-02 | | |
| REQ-03 | | |
| REQ-04 | | |
| REQ-05 | | |
| REQ-06 | | |
| REQ-07 | | |
| REQ-08 | | |

## 7. Out of scope

- Real irradiation or beam testing.
- SETs in combinational logic, clock trees and reset trees (except voter SETs in V3).
- FPGA configuration-memory upsets and scrubbing. In real SRAM FPGAs this is the
  dominant SEU mechanism; it is listed as a limit, not modeled.
- Multiple-bit upsets (one particle flipping adjacent cells).
- Bit-level UART PHY; the parser consumes bytes.
- Running on hardware (no board required).
- Using CERN's TMRG tool: studied, not used; TMR is written by hand.
- Power consumption.

## 8. Main figure (drawn before data)

- One panel per design (D1, D2).
- x: SEUs per run, k (log₂ axis). y: P_fail (log axis), Wilson error bars;
  zero-failure points drawn as upper-bound markers.
- One line per variant (V0, V1, V2).
- Expected shape: V0 ≈ 1 for the counter already at k = 1 (no logical masking),
  lower for the FSM (some flips are masked). V1 = 0 at k = 1, rising with k
  (upsets accumulate in independent copies). V2 stays near zero.
- Question it answers: **Is triplication alone enough, or does TMR need state
  refresh to survive upset accumulation?**
- Second artefact: cost table (LUT / FF / Fmax per variant).
