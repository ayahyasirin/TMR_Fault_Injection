# Decision log

Format: decision · alternatives · why · cost. Two lines per phase end: what I learned, how it changes the next phase's risk.

## DL-001 · 2026-12-13 · Main metric is P_fail vs. k, not single-SEU failure rate
- Alternatives: 10⁶ random single-SEU injections, report failure rate.
- Why: with an FF-only fault model a single SEU can never defeat TMR, so 10⁶ runs would only measure zero. An exhaustive single-SEU sweep (REQ-04) proves k = 1 in minutes; random campaigns are spent on k > 1, where TMR can actually fail.
- Cost: a slightly more complex campaign (k sweep).

## DL-002 · 2026-12-13 · Parser works on bytes, not UART bits
- Alternatives: full UART RX + parser.
- Why: the PHY adds FFs and timing but no new TMR insight; deadline.
- Cost: less "realistic" FSM.

## DL-003 · 2026-12-13 · Fault model is FF-only (SEU); SETs only on voter outputs in V3
- Alternatives: SETs anywhere in combinational logic.
- Why: SET modeling needs timing-aware simulation; out of reach in 6 days.
- Cost: voter-as-single-point-of-failure only visible in V3.

## DL-004 · 2026-12-13 · Count TMR targets per FF (3× sensitive area)
- Alternatives: inject into a "logical bit" chosen once, then pick a copy.
- Why: a real particle hits silicon, not logic; more FFs means more hits.
- Cost: TMR looks slightly worse; that is the honest number.

## DL-005 · open · Injection mechanism (decide in phase 1)
- Option A: simulator-level deposit from cocotb on internal FF signals.
- Option B: injection hooks in RTL (`seu_mask` XOR on FF inputs, under `ifdef`).
