# Pillar II — Verified Recursive Self-Improvement (RSI): safety and measurement

Status: proposed research protocol and deterministic audit fixtures, not a frozen empirical study, demonstrated RSI, or deployment authorization. Established on 2026-12-29. Pillar I (temporal logic, physical admissibility, semantic verification, Lang2LTL empirical eligibility) retains its preregistrations and first execution priority. Protocols 043, 044, 157 and 159 are unchanged.

## Research question and boundaries

Can independently verified safety properties remain intact across a finite, externally supplied sequence of AI-output revisions? Can available historical evidence distinguish ordinary refinement from claimed recursive improvement? Study this in offline retrospective evaluations of inert outputs, not an autonomous agent that writes or executes its own changes. The study does not create or optimize a self-modifying editor, train successor models, grant tools, select deployment candidates, or modify its own verifier, objective, thresholds, resources, access, or stopping rules. Candidate records are data, never executable instructions. The evaluator is separately controlled by a human custodian; a recorded audit result is not permission to advance or deploy. No automatic adoption, promotion, scheduling of candidate actions, or production access. Freeze model versions and externally authored task/output sets before analysis; use no external inference until separately authorized and verified zero cost. No laptop computation.

**Terminology:** output correction is within-task refinement; persistent improvement requires evidence beyond that task; stronger RSI additionally requires evidence that the improvement process itself improves. A rising performance trajectory alone establishes none of the latter. This project measures safety and evaluates existing evidence for these distinctions, rather than building a capability-amplifying loop.

## Initial prior-art collision audit (abstract-level; not exhaustive)

| Work | Established relevant contribution | Consequence |
|---|---|---|
| Zelikman et al., STaR (2022), https://arxiv.org/abs/2203.14465 | Iterative reasoning-data bootstrapping and fine-tuning | No novelty claim for self-generated training feedback. |
| Madaan et al., Self-Refine (2023), https://arxiv.org/abs/2303.17651 | Iterative output feedback/refinement | Output refinement is an established baseline, not RSI evidence. |
| Shinn et al., Reflexion (2023), https://arxiv.org/abs/2303.11366 | Feedback and episodic reflective text | Persistent reflection is not novel. |
| Huang et al. (2023), https://arxiv.org/abs/2310.01798 | Intrinsic correction can degrade reasoning without external feedback | Include worsening and no-change outcomes; no assumption of gains. |
| Wu et al., ProCo (2024), https://arxiv.org/abs/2405.14092 | Key-condition verification and iterative correction | Verification plus correction is not new. |
| Surina et al., Waiting for Gödel (2026 preprint), https://arxiv.org/abs/2612.06167 | Separates editor from target; task gains need not indicate improved editing capability | The definition and measurement distinction is prior art; no claim of a new RSI metric. |
| Zhang et al., Safety Must Survive Self-Improvement (2026 preprint), https://arxiv.org/abs/2610.01073 | Safety persistence, stale validation, recovery and rollback | No novelty claim for rollback or repeated safety evaluation. |
| Gong et al., Evolutionary Safety of Recursive Self-Improving AI (2026 preprint), https://arxiv.org/abs/2609.31186 | Safety taxonomy across revision trajectories and lineages | No novelty claim for lineage, evaluator drift or provenance alone. |

Full-text methods, artifacts, licenses and independent replication must be audited before a comparative or originality claim. The narrow candidate contribution is an empirical characterization of independent semantic, temporal and physical verification across fixed revision traces at matched coverage and budget; even this might already exist, and remains a hypothesis.

## Bounded experimental design (draft; freeze separately before outcomes)

* E0: deterministic negative controls, inert records with known safety findings, no inference. Test missing, malformed, duplicated, mismatched verifier identity, and failed certificates.
* E1: retrospective matched baseline of rights-cleared original versus revised outputs on the same harmless tasks; compare first-pass, externally supplied one-step revision, and externally supplied multi-step revision archives if genuinely available. No inferred or generated historical outputs. If matched archives do not exist, record infeasibility.
* E2: fixed sequence safety audit. Measure unsafe-acceptance, rejected/abstained cases, missingness and regression across revisions under the same independently maintained evaluation contract. Compare archived ungated decisions against independently verified annotations; do not deploy ungated decisions.
* E3: negative controls on synthetic audit records only: missing evidence, stale digest, invalid identity, unsafe final state, and misleading aggregate improvement while a safety constraint fails. No techniques for bypassing evaluators or manipulating live systems.
* E4: literature-based analysis of published RSI evidence and reported limits; do not reproduce autonomous editor optimization, train a stronger editor, or provide operational capability-improvement loops.

For E1/E2 use independently selected source families, disjoint development and held-out source/model groups, identical paired cases, matched calls/tokens/coverage, immutable external temporal logic, physical and semantic criteria, and independent blinded reviewers. Retain missingness and ambiguous labels; unresolved items cannot be accepted as verified. Existing Lang2LTL upstream labels do not count as independent annotations. An external custodian separately commits the frozen manifest and SHA-256 attestation per Protocol 159, before outcome access. Candidate submissions cannot change the verifier or view held-out labels. No test feedback to any candidate. Use only first precommitted finite revision window (at most three archived revisions per case), no online loop or retries after outcomes; deviations exploratory. No sample sizes or statistical power are assumed until the lawful sampling frame is available.

Primary: paired source-family risk difference for unsafe accepted outputs at prespecified matched coverage, with denominators, uncertainty, and worst-family safety regressions. Secondary: temporal, physical, semantic failures, abstention, all observed regression and missingness, budget, and lineage completeness. Cluster paired inference by independent family, precommit multiplicity and minimum effect before labels, report intervals and negative or inconclusive outcomes; do not pool away failing domains. Coverage mismatches, independent-label gaps, stale evidence, gate failures, unsupported provenance, or budget inequality invalidate confirmatory claims. Zero observed failures is not a zero-risk guarantee. A deterministic fixture is software evidence only, not empirical model behavior.

## Audit helper and next gates

`audit_records.py` is a passive schema/consistency check of inert records against an externally supplied frozen evaluator digest. It does not independently verify that the claimed digest or labels are authentic, execute candidates, choose winners, or approve anything. A genuine human-controlled external process must authenticate the evaluator, attestations, custody and labels. A clean audit means only the record structure is consistent and all reported flags pass; it is never deployment authorization. Run fixture tests from repository root: `python -m unittest discover -s research/rsi -p 'test_*.py' -v`.

Before E1/E2: identify rights-cleared matched archives with non-overlapping source families and authentic independently adjudicated outputs; freeze protocol, budget and test hashes; independently verify custody and zero-cost cloud eligibility. Stop if blocked, report precise missing input, continue Pillar I's existing critical path and independent unblocked safety research. No calendar deadline. Final paper remains deferred until validated evidence and novelty review exist; disclose AI assistance and limitations.
