# reports-tools

Small tools the reports team runs around the monthly customer reports.

| Directory | Language | What it is |
|---|---|---|
| `importer/` | Python | Loads customer CSV files into the reports database |
| `exporter/` | Python | Writes the monthly report files and their totals |
| `indexer/` | TypeScript | Builds the search index of the report archive |
| `web/` | TypeScript | Browser client that uploads report files |
| `archiver/` | Go | Archives each day's report files |
| `billing/` | Go | Computes invoice totals |
| `native/` | C | Reads blocks of the on-disk report store |

Settings of the importer live in `config/importer.yaml`.

## Building

- Python tools: `pip install -r requirements.txt`, then `python -m importer` or `python -m exporter`.
- Go tools: `go build ./...`.
- TypeScript: `npm ci && npm run build` in `indexer/` and `web/`.
- Native reader: `cc -O2 -c native/blockio.c`.
