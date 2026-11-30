# memch-entry

Retrieval ranker for the Memory Systems Challenge (memeval PMB retrieval, per-case form).

`main.py` (Python 3.13, stdlib only) reads one case per run from `/input/<id>.in`
(`{"events": [...], "request": {...}}`) and writes `/output/<id>.out`, a JSON array of at
most `top_k` evidence ids ranked best first. Fully deterministic; no network, no deps.

Ranking: gold-eligibility filter (own events only; drop pinned, superseded, resolved,
open questions, `user:universal` scope, out-of-scope), then lexical scoring of each
eligible event's canonical name, aliases and content against the query tokens, with
exact/substring/fuzzy token matching, a weak-match gate against same-domain distractors,
and sequence recency as tiebreak. Dev suite: 74/77 public cases.

![badge](https://make.fun/badge/u-keen-tapir-59-memory-systems-challenge-beat-the-3eae6ed7)
![rank](https://make.fun/badge/u-keen-tapir-59-memory-systems-challenge-beat-the-3eae6ed7/rank/yogio1/memch-entry)
![reward](https://make.fun/badge/u-keen-tapir-59-memory-systems-challenge-beat-the-3eae6ed7/reward/yogio1/memch-entry)

Competition: https://make.fun/bounty/u-keen-tapir-59-memory-systems-challenge-beat-the-3eae6ed7

## License

MIT — see [LICENSE](LICENSE). Third-party notices for the public dev cases: [NOTICE.md](NOTICE.md).
