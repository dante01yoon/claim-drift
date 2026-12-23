# claim-drift

Finds vendor facts in a published ctaio.dev article that the vendor's own docs no longer support.
Target: [the Claude Code pricing article](https://ctaio.dev/en/labs/claude-code-pricing/), published April 3, 2026.
Output: [REPORT.md](REPORT.md). It never edits the article. An editor decides.

```mermaid
flowchart TD
  A["Article + 3 official pages"] --> B["Claude Code: extract claims"]
  B --> C{"Python: is the quote<br/>in the article?"}
  C -- no --> X["Dropped, saved to run/"]
  C -- yes --> D["Codex: judge each claim"]
  D --> E{"Python: is the evidence<br/>in the cited source?"}
  E -- yes --> F{"Claude Code: does the<br/>evidence prove the verdict?"}
  E -- "no, first time" --> D
  F -- "no, first time" --> D
  E -- "no, second time" --> H["Needs a human"]
  F -- "no, second time" --> H
  F -- yes --> R["REPORT.md"]
  H --> R
  R --> P["Editor accepts or rejects"]
```

Verdicts of "not found" carry no evidence, so they skip both evidence checks.

| Step | Runs on | Passes on |
| --- | --- | --- |
| Fetch article and 3 official Anthropic pages | Python | plain text |
| Extract claims | Claude Code (`claude -p`, no tools) | claim + exact quote |
| Quote gate | Python | only claims whose quote is really in the article |
| Verify | Codex (`codex exec`, read-only) | verdict + exact source passage |
| Evidence gate | Python | only verdicts whose passage is really in the cited source |
| Challenge | Claude Code | objections; these go back to Codex once, then to a human |
| Report | Python | REPORT.md |

## What broke

The [first run](first-run/) looked perfect: 19 claims, 0 rejected. Reading it by hand showed wrong verdicts.
It called "cached input costs 90% less" outdated, although that is still true for the models the article covers.
Every quote was real. The gate checked that evidence existed, not that it proved the verdict.

I added the challenge step. On the [second run](run/) it objected to 5 of 17 verdicts. Codex's second answer settled 2, and 3 went to a human,
including the caching one.

## Run it

Needs Python 3.9+ and logged-in `claude` and `codex` CLIs. A run took about two minutes.

```
python3 test_pipeline.py
python3 pipeline.py
```

## Limits

- One article, Anthropic facts only. Cursor and Copilot prices in the article are not checked.
- Extraction varies between runs (19 claims, then 17), so a claim can be missed.
- The challenger is a model too. "Current" means it survived two agents, not that it is certain.
