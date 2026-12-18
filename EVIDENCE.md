# Which uncertainty belongs to the cluster result? | Evidence and limits

[Reviewed preprint 1705.05843v2](https://arxiv.org/abs/1705.05843v2) · [Journal record](https://doi.org/10.1093/mnras/stx1583) · [Source versions, input URLs and checksums](SOURCES.json)

For each row we evaluated σ₈ times the square root of Ωₘ/0.3 and subtracted the raw reference of 0.66846. The XMM temperature and dynamical mass shifts missed the 0.005 comparison tolerance. A summary of a product can differ from a product of marginal summaries, so this does not establish a fit error. The separate uncertainty discrepancy appears in the [journal HTML](https://academic.oup.com/mnras/article/471/2/1370/3885942), immediately before Table 1, for z above 0.05. Both locations in preprint v2 give 0.305(9). No effect on the analysis has been established.

## Author-confirmed minor finding

For z > 0.05, the journal text gives Ωₘ = 0.305 ± 0.09. The lead author confirmed that the uncertainty should be 0.009, as printed in Table 1. The confirmation covers only the uncertainty in this sentence.

The default centres and rounded mean half-widths in the abstract and Table 3 give Ωm = 0.30(1) and σ₈ = 0.79(3). The separate plug-in check is partial under its original rule. All signs agree and 22 of 24 shifts fall within 0.005. A later test of the available rounding intervals addresses a different question. Only the journal uncertainty comparison is a reporting finding.

## What the code checks

Recompute the shifts in the clustering amplitude from Table 3 centres and compare the two journal uncertainties. Run `python3 reproduce.py` from the extracted directory. The script verifies [values.json](values.json) before use. Its success covers these calculations only. The saved summaries are derived from the review, so this is not an independent analysis of raw observations. Other comparisons are reported from the saved evidence.

[Decision rules](PROTOCOL.md) · [Recorded review resources](PROVENANCE.json)

The DOI identifies the journal article. Version equivalence and absence of corrections are not assumed. Posterior reconstruction, original estimator choice and likelihood calibration remain outside the checked scope.
