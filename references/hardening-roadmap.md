# Proof Forge hardening roadmap — executed (hard + final passes, 2026-12-27)

Medium (v1) = full structure + fusion adaptations + structural benchmark coverage.
Hard + Final (this revision) = behavioral hardening per `skills/writing-skills/`: RED baselines without the skill, GREEN with the skill on original and transfer surfaces, one REFACTOR (brainstorming opt-out recorded ruling), a 5-rep wording micro-test against a no-guidance control, and a final GREEN batch — 26 fresh-context samples, every flagged response read manually. Verdict recorded in the verification log: GREEN held 4/4 on both HARD reps and 4/4 on the final batch; the skill's marginal value over strong modern baselines is proven on the discriminators (durable record form, delete-means-delete, named two-attempt protocol, recorded opt-out ruling), not on general discipline. Samples are simulated text decisions, not live multi-hour sessions; treat "hard done" below as done within that sample, and re-run a cycle whenever wording changes.

## Hardening loop (per skill, never batched)

1. **RED — baseline pressure scenarios (3+ combined pressures):** time pressure + sunk cost + exhaustion/authority variants, run with subagents WITHOUT the skill; document verbatim rationalizations ("just this once", "tests should pass", "I'll verify after").
2. **Wording micro-tests:** one fresh-context sample per call, realistic system context, mandatory no-guidance control, 5+ reps per variant, every flagged match read manually, variance treated as a metric (converging shapes = binding wording).
3. **GREEN — minimal skill:** address only observed baseline failures; match form to failure (prohibition+red-flags for discipline failures; positive recipe/contract for shaping failures; structural slot for omissions; observable predicate for conditionals). No nuance clauses.
4. **REFACTOR — close loopholes:** new rationalizations get explicit counters; re-test until bulletproof.
5. **Gate:** `scripts/pf-benchmark.py` 65-point structural coverage must not regress; behavioral pressure pass rate recorded per skill in the ledger. Any drop blocks release until ruled.

## Priority order (where the originals diverged — highest fusion risk)

1. T05 questioning discipline (batch-of-3 cap vs one-at-a-time) — pressure: user says "just build it".
2. T35 debugging thresholds (early warning at 2 vs architecture stop at 3) — pressure: "one more quick fix".
3. T37/T40 evidence gate + record (claim without record line) — pressure: exhaustion, green-looking terminal.
4. T25/T26 TDD Iron Law + Verify RED — pressure: sunk cost of code already written.
5. T09 hard gate opt-out handling — pressure: authority ("skip the questions") must be honored exactly once, recorded as ruling.
6. T07 visual decisions (companion vs fixed-state capture) — the single non-full point in the v2 benchmark; target full via combined contract.

## Exit criteria for "hard done"

- Every internal skill has ≥1 documented pressure-scenario cycle (RED artifacts kept).
- No skill ships on academic review alone (reading ≠ using).
- 65-point benchmark ≥ 0.992 structural (allow T07 partial only with explicit ruling), behavioral pass rates reported honestly (unverified where not run).
