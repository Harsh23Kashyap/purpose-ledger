# Source reading and provenance

Eugene Bagdasarian is listed as Assistant Professor at UMass Amherst. His live
homepage also documents the Bagdasaryan spelling. https://people.cs.umass.edu/~eugene/
https://www.cics.umass.edu/about/directory/eugene-bagdasarian
The homepage encourages PhD applicants to apply and mention his name, rather than
send polished emails. This is not evidence of MS supervision or an MS opening.
No outreach is planned contrary to that preference.

Lillian Tsai and Eugene Bagdasarian, *Contextual Agent Security: A Policy for Every
Purpose*, HotOS2025, DOI10.1145/3713082.3730378. Read arXiv2501.17070v3,17 April2025.
https://arxiv.org/abs/2501.17070v3
https://doi.org/10.1145/3713082.3730378

Coverage: all10 pages through AppendixA and references. Full text, Figure2's
trusted/untrusted flows, Figure3's task averages, and AppendixA's20 task rows
were inspected. The paper has a Gemini1.5Pro computer-use proof of concept,20
synthetic tasks and5 trials. Its Figure3 reports mean tasks completed, whereas
AppendixA checkmarks indicate majority-of-five completion; those are different
summaries, not raw trial data. No significance or variance can be recovered.

The design generates policy from trusted context, isolates that generator from
untrusted tool content, and deterministically checks proposed actions. Security
depends on generated policy quality, correct integration and trusted context.
Section7 explicitly notes that individually checked actions can compose into
harmful trajectories, gives inbox flooding as an example, and proposes trajectory
constraints as future work. This project's bounded ledger operationalizes that
already named direction without claiming new vulnerability discovery.

Code search and the linked paper/homepage did not establish a released original
Conseca implementation. Unrelated or third-party summaries were not copied or
executed. No original agent logs, environments or workload artifacts acquired.
No deployed Google product is tested. No claim of reproducing the reported12/20
completion result, evaluating prompt injections, or proving universal security.
The original source is CC BY4.0. Public derivative contains original analysis and
small attributed factual summaries, not PDF pages or copied figures.
