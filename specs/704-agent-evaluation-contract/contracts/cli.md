# CLI contract — `guido agent-eval`

All subcommands are read-only, print JSON to stdout and exit with code 0 on success, 2 on a rejected input. They never write files, open sockets, start processes or call a model.

| Command | Input | Output |
|---|---|---|
| `guido agent-eval catalog` | none | the catalog JSON (`auditor/agent-eval-1.0.catalog.json`) |
| `guido agent-eval validate RECORD` | one record file | summary JSON (see [data model](../data-model.md)) |
| `guido agent-eval compare RECORD RECORD [RECORD]` | two or three records | per-arm comparison, or rejection naming every difference |

Rejection output on stderr: `agent-eval: <code>: <detail>`, where `<code>` is one of `SCHEMA`, `DUPLICATE`, `UNKNOWN_OUTCOME`, `UNPLANNED_SLOT`, `DIMENSIONS`, `AUTHORITY`, `FORGED_EVIDENCE`, `BOUNDS`, `VERSION`, `NOT_COMPARABLE`.

Existing commands `audit`, `compare` and `profile` are unchanged.
