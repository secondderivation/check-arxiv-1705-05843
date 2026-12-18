# HICOSMO - cosmology with a complete sample of galaxy clusters - II. Cosmological results

[1705.05843v2](https://arxiv.org/abs/1705.05843v2) · Review 0.1.0-rc2

**Reproduced in scope.** The default parameter estimates agree at the quoted precision. The lead author confirmed that the uncertainty on Ωₘ should be 0.009, as in Table 1.

**Limit:** The error is confined to the journal text. Both locations in arXiv v2 agree. We found no evidence of an effect on the fit.

## Checked scope

- Which uncertainty belongs to the cluster result? · Table 3 display arithmetic and a separate comparison of journal section 3 with Table 1
- Author-confirmed minor finding · Journal section 3, sentence before Table 1

Not checked: Posterior reconstruction, original estimator choice and likelihood calibration

## Review record

| Claim | Method | Outcome / adequacy | Evidence |
|---|---|---|---|
| review-1: Abstract and Table 3 — The signs of all 24 shifts agree. Using the displayed centres, 22 lie within 0.005 of the reported shifts. | independent\_implementation | held:reproduced / pass | [EVIDENCE.md](EVIDENCE.md) |
| review-2: Journal section 3 and Table 1 — For z \> 0.05, the journal text gives Ωₘ = 0.305 ± 0.09. The lead author confirmed that the uncertainty should be 0.009, as printed in Table 1. | source\_check | held:discrepancy / pass | [EVIDENCE.md](EVIDENCE.md) |

[Protocol and provenance](PROTOCOL.md). This review record is retrospective.

## Review provenance

Claude carried out the first check. Codex checked the selected results separately before comparison. Recorded model settings and usage appear in PROVENANCE.json.

Tools: Claude (first review); Codex (independent check and critique); Python. Human involvement: The project owner selected the scope and reviewed the scientific outcome.

## Replay

~~~sh
python3 reproduce.py
~~~

Python 3.11 or later, standard library only. Recompute the shifts in the clustering amplitude from Table 3 centres and compare the two journal uncertainties. The full analysis and documentary observations are outside this replay.
