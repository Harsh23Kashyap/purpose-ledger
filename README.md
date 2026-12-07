# Purpose Ledger

An independent finite trajectory-policy study inspired by *Contextual Agent
Security: A Policy for Every Purpose* (Tsai and Bagdasarian,HotOS2025), section7.
https://arxiv.org/abs/2501.17070v3

Edit synthetic A/B/X proposal traces, compare four policies and declared limits,
inspect accepted-counter transitions, and explore4368 saved cases. No messages,
external tools, language models or personal data are involved.

Python3 standard library:

```
python3 run.py
python3 check.py
python3 build.py
python3 -m http.server 62523 --directory website
```

Read PROTOCOL.md for the registered model, FINDINGS.md for results and limits,
READING.md for provenance, and QUALITY.md for actual checks and remaining gaps.
Correctness is relative to the declared serial budgets; this is not a security
product, a deployed-system audit or a reproduction of the original agent benchmark.
No university or author endorsement is implied.
