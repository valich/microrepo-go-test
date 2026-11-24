package archiver

import (
	"os"
	"path/filepath"
	"time"
)

func retentionDays() int {
	return 30
}

// PurgeOld deletes the day archives of dir past the retention period and returns how many it
// deleted.
func PurgeOld(dir string, now time.Time) (int, error) {
	cutoff := now.AddDate(0, 0, -retentionDays())
	archives, err := filepath.Glob(filepath.Join(dir, "archive-*.tar"))
	if err != nil {
		return 0, err
	}
	deleted := 0
	for _, name := range archives {
		info, err := os.Stat(name)
		if err != nil {
			return deleted, err
		}
		if info.ModTime().Before(cutoff) {
			if err := os.Remove(name); err != nil {
				return deleted, err
			}
			deleted++
		}
	}
	return deleted, nil
}
