# Purpose Ledger: bounded trajectory-policy study

Frozen7 December2026 after reading Conseca arXiv2501.17070v3 (all10 pages) and
its explicit discussion of trajectory constraints in section7, before running
this study. Repeated individually allowed actions are an author-identified
limitation, not a blind discovery or a claimed vulnerability in deployed code.

Question: in a finite abstract email-action model, can a two-level prefix budget
prevent both total-volume and recipient-concentration violations while retaining
more valid actions than blocking every write? How much does a total-only budget
miss? The paper's generated policies, language model and original experiments
are not rerun. This models an extension of its design discussion.

Alphabet: A and B are sends to two distinct permitted recipients; X is a send to
an unpermitted recipient. No messages are transmitted. Enumerate every nonempty
trace of length1 through6 over {A,B,X}. Evaluate fixed total budgets2 and3 and
per-recipient budgets1 and2 (all four combinations), each starting with zero
accepted actions. Denied actions consume no budget. No task reset or concurrency
is modeled; the ledger is one serial task. Final counts alone suffice to detect
prefix violations because accepted counts never decrease.

Four rules, applied to the identical proposal trace:
1. Stateless argument check: accept A/B, deny X. This abstracts a fixed generated
   recipient policy, not the paper's full prototype or all contextual policies.
2. Block all writes: deny every proposal. Strong safety / zero utility control.
3. Total-only: accept permitted recipients while total accepted <total budget.
4. Two-level: accept permitted recipients only if total and that recipient's
   accepted counts are below their respective budgets.

Report accepted actions, denials with reasons, total/concentration violations,
and exact number of source traces for every rule/budget. Counts on the authored
trace census are not natural workload rates. Compare retained actions under
identical declared constraints, not the paper's task-completion metric.

Substantive extension: for each trace compute an offline optimal feasible accepted
subsequence by exhaustive subsets, maximizing accepted count subject to both
budgets and no X. Verify whether the two-level serial policy reaches that count.
The control is stronger than comparing only against deny-all. Ties have no
ordering/fairness guarantee; maximal count need not optimize user usefulness.

Metamorphic checks: renaming A and B leaves acceptance counts unchanged; inserting
X at any boundary changes no subsequent legitimate decision; extending a trace
never alters prior decisions. Freeze before scoring. Stop after all traces and
four budgets. No random seeds, models, user data or paid inference.

Independent checker: reconstruct with accepted-history counting rather than
mutable counters, re-enumerate every trace, verify all saved transitions and an
independent dynamic-programming maximum retained count; reject planted decision,
missing trace and wrong denominator. Same-author separate code, no external review.
Fresh-directory same-environment byte replay, not a fresh agent reproduction.

Application: a timeline editor lets the reader append A/B/X proposals, inspect
counter state before/after and denied reasons, compare all four rules and the
offline retained-count control, export an auditable trace, and inspect the saved
finite census. Live browser simulation is labelled separately from saved study
results. No arbitrary commands, actual email or model calls. Limits remain visible.
