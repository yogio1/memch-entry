# Third-party notices: the dev cases

The public dev cases `dev-001` to `dev-075` are memeval's PMB retrieval suite (`pmb-retrieval`, 75 cases), built from
PrecisionMemBench's field projection through a port of memeval's own PMB importer (`internal/importers/pmb/pmb.go` and
`retrieval.go`) and rendered one case per file. `dev-076` and `dev-077` are the sponsor's two worked examples from the
brief. The hidden final cases are new episodes written for this bounty; they hold no third-party text.

| Material | Source | Licence |
|---|---|---|
| The PMB field projection | PrecisionMemBench by Jeffrey Flynt, https://github.com/tenurehq/precisionMemBench at `61a712a1754e7d27b6dee42da32a2c214b003ece`, as transcribed by memeval at `docs/data/pmb_projection.json` (SHA-256 `26a2748bbb941451847b984c9d48ace93c59b263f07d6468b0902381d97c744e`) | MIT, Copyright (c) 2026 Jeffrey Flynt: `LICENSE-PrecisionMemBench.txt` |
| memeval's projection, importer and retrieval rules | memeval, https://github.com/bqx619/memory-eval at `33e5c715f87cb35aebeae3859a0f752fb8c25de4` | MIT, Copyright (c) 2026 memeval contributors: `LICENSE-memeval.txt` |

The rendered case files change the projection's event, owner and session ids to per-case pseudonyms, as memeval's runner
does. No query or belief text is changed. Both licence texts follow, byte for byte as their repositories ship them.
