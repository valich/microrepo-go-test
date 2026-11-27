# Orders service

The orders service is a small HTTP API over customer orders. Every total is in cents.

## Routes

- The orders service serves `GET /v1/orders`, which lists every order with its total as JSON.
- The orders service serves `GET /v1/orders/export`, which returns every order as CSV.
- The orders service serves `GET /v1/orders/legacy-export`, which returns every order in the old fixed-width format.

## Export ledger

Each CSV export is recorded by the export ledger in `ledger/ledger.go`, which keeps the time and the row count of every export.
