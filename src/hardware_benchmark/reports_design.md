# Reports design location

The authoritative [reports design](reports/reports_design.md) now lives beside the
planned reports package. This file preserves earlier links; it owns no separate policy.

Current orchestration and JSON writing remain in `reporting.py` and `storage.py`; the
`reports/` package implements the accepted R1 reader, validator and Markdown renderer.
Further migration is proposed in the [main design](main_design.md). Dataset-suite evidence
rules also live in the authoritative reports design; this redirect owns no duplicate schema.
