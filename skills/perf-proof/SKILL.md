---
name: perf-proof
description: Use when making or verifying any performance claim - optimization, regression check, or benchmark comparison. Holds workload and configuration constant, compares before/after on the same route/settings/hardware, and reports metric, unit, environment, sample count, and limitations without inventing a pass threshold
---

# Perf Proof

Performance is a measurement claim, not an adjective. No "faster", "optimized", or "no regression" without numbers produced under controlled conditions and recorded via `../proof-records/`.

## Protocol

1. **Fix the workload:** same inputs/fixtures, same route/interaction script, same settings, same hardware/environment class. Record all of it — a result without its configuration is not reproducible.
2. **Measure baseline first** (before the change) whenever the change still exists to be reverted or branched; otherwise state explicitly that only post-change numbers exist and the comparison is against a recorded historical baseline (with its environment).
3. **Compare candidate vs baseline** with identical methodology. Report: metric name, unit (ms, fps, MB…), sample count, central tendency + spread when available, environment (CPU/GPU/RAM/OS/build), and raw sanitized samples when useful for reproduction.
4. **Thresholds:** if the task/spec defines a target, judge against it and record pass/fail per criterion. If no threshold exists, **report the baseline and the change without inventing a pass condition** — delta is the finding, not a verdict.
5. **Limitations are mandatory:** thermal variance, shared runners, cold caches, background load, sample size. A number with stated limitations is evidence; a number without them is marketing.

## Anti-patterns

- Comparing different routes, inputs, settings, or machines as if they were one experiment.
- Single-run claims ("it felt faster", one timing sample).
- Averaging away bimodal behavior (report distribution shape when it matters).
- Claiming a pass against a threshold invented after seeing the result.

## Record

Write results into the proof record (Checks table, Cxx IDs) with artifacts (CSV of samples) under `logs/verification/<date>-<slug>/artifacts/Cxx-perf-samples.csv`. Link the benchmark script/command exactly as run.
