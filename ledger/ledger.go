package ledger

import (
	"sync"
	"time"
)

// Entry is one recorded export: when it ran and how many rows it wrote.
type Entry struct {
	At   time.Time
	Rows int
}

// ExportLedger records every CSV export of the orders service.
type ExportLedger struct {
	mu      sync.Mutex
	entries []Entry
}

// Record appends one export to the ledger.
func (l *ExportLedger) Record(rows int) {
	l.mu.Lock()
	defer l.mu.Unlock()
	l.entries = append(l.entries, Entry{At: time.Now().UTC(), Rows: rows})
}

// Entries returns a copy of every recorded export, oldest first.
func (l *ExportLedger) Entries() []Entry {
	l.mu.Lock()
	defer l.mu.Unlock()
	return append([]Entry(nil), l.entries...)
}
