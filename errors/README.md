# Error Catalog - wellmanifest/gui

Consumer error catalog required by the `wellmanifest/logs` standard for `wellmanifest/gui`.

## Operational Error Surface

`wellmanifest/gui` is a declarative GUI specification and static validator pack (`scripts/validate.sh`, `scripts/gui_page.py`, `scripts/emit-page-examples.py`, `scripts/probe-visual.py`, `scripts/test-entrypoint.sh`) that reports non-zero exit statuses and human-readable validation diagnostics rather than emitting custom structured error codes.

## Emitted Structured Error Codes

| Code | Runbook | Summary |
| --- | --- | --- |

## Runbook Registration Rule

Per `wellmanifest/logs`, whenever `wellmanifest/gui` tooling introduces a custom structured error code `{CODE}`, register it in the table above with a corresponding `errors/{CODE}.md` runbook.
