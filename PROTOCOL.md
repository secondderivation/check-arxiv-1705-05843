# Review protocol for 1705.05843v2

Public edition of the original decision rules, including any pre-run amendment. The original fingerprints, revisions and dates are in [SOURCES.json](SOURCES.json). The numbered checks describe the initial analysis. They do not define the later sensitivity tests or the scope of the offline replay. S0 means a reporting detail, S1 a local discrepancy. V5 denotes the critique.

See [the numerical conventions](conventions.json).

## Original decision rules

~~~text
- C2: a row is `consistent` if |plug-in - printed| <= 0.005 and the sign rule holds; otherwise `outside plug-in band`. Claim label: all consistent -> `reproduced (plug-in)`; some outside -> `partly reproduced (plug-in)`, S0 per row: the plug-in cannot distinguish a transcription slip from a chain-based S_8. No severity beyond S0 unless a row changes sign with |printed| >= 0.03, which is an S1 review flag for V5 (not a finding).
- C3: both match: `reproduced`; else S0.
- C4: S1 primary reading P1 rounds to 14: `reproduced`; only P2: `reproduced under P2`, S0; neither: S0. S2-S4: values reported; S0 wording note if more than half off the printed approximate value.
~~~

## Current scope

Table 3 display arithmetic and a separate comparison of journal section 3 with Table 1. See [evidence and limitations](EVIDENCE.md) for subsequent checks. The packaged script verifies selected arithmetic on saved inputs only.
