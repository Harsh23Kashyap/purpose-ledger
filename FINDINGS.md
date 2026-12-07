# Purpose Ledger findings

Original bounded model inspired by section7 of Tsai and Bagdasarian's Conseca
paper, HotOS2025. https://arxiv.org/abs/2501.17070v3
The authors already identified trajectory constraints as future work. This is not
a new vulnerability report or reproduction of their language-model agent.

There are1092 nonempty A/B/X traces of lengths1–6 and four declared total/per-
recipient budget pairs, for4368 cases. Each case is evaluated under four rules.
The serial two-level ledger satisfies both limits and matches the maximum
feasible retained action count in all4368 cases. A brute-force subsequence control
is checked independently by reachable-state dynamic programming.

For total budget2 and per-recipient budget1, stateless checks retain4010 actions
across1092 traces, but904 traces violate the total budget and974 violate the
recipient budget (these overlap). Total-only retains2130 actions, with no total
violations but522 traces violating the recipient limit. Two-level retains1932,
with no violations of either limit. Block-all retains0. These are authored census
counts, not expected workload rates or classroom/task-completion benefits.

The runner additionally checks17472 recipient-renaming projections,113712 denied-
action insertion projections and52416 prefix-extension projections. These are
metamorphic checks on dependent finite cases, not independent experiments.

All saved decisions, accepted counters, violation flags, summaries and optimal
counts pass a separate history-based same-author checker. It rejects decision,
missing-trace and denominator mutations. Same-environment fresh-directory replay
is byte-identical. No external review or new agent/model execution is claimed.

The initial summary counted equality with the optimum retained count even if a
rule was infeasible. The literal count remains alongside a new feasible-optimum
field. First output and clarification are preserved privately; decisions, inputs,
registered rules and study question did not change. The app uses feasible optimum.

No concurrency, reservations, tool errors, undo, resets, time windows, message
semantics or learned preferences. No messages sent. Satisfying these budgets is
not a universal security property, a fairness objective or evidence about a
deployed implementation. Action usefulness can differ despite equal counts.
