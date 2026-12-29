# Micro-decisions ledger (`docs/decisions.md`)

Append-only record of everyday research micro-decisions (seed counts,
baseline swaps, claim hedging, scope choices). Heavy architectural forks
belong in numbered ADRs under `docs/adr/`.

Format:
`- YYYY-MM-DD | Decision: <chosen>, rejected <alternative> (you decided | AI decided | you decided, AI proposed)`

Rules:
- Never overwrite or delete prior lines (append only).
- Tag ownership honestly: silence is not confirmation; only mark `you decided`
  when the human owner explicitly confirmed the choice.

## Log

- YYYY-MM-DD | Decision: <chosen>, rejected <alternative> (you decided)
