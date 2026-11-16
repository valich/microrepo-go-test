// Package archiver packs each day's report files into one tar archive.
package archiver

import (
	"archive/tar"
	"fmt"
	"io"
	"os"
	"path/filepath"
	"time"
)

const keepOriginals = false

// ArchiveDay packs the report files of day found in dir into dir/archive-YYYY-MM-DD.tar and
// returns the archive's path.
func ArchiveDay(dir string, day time.Time) (string, error) {
	pattern := filepath.Join(dir, day.Format("2006-01-02")+"-*.csv")
	files, err := filepath.Glob(pattern)
	if err != nil {
		return "", err
	}
	target := filepath.Join(dir, "archive-"+day.Format("2006-01-02")+".tar")
	out, err := os.Create(target)
	if err != nil {
		return "", err
	}
	defer out.Close()
	tw := tar.NewWriter(out)
	for _, name := range files {
		if err := addFile(tw, name); err != nil {
			return "", fmt.Errorf("archive %s: %w", name, err)
		}
	}
	if err := tw.Close(); err != nil {
		return "", err
	}
	if !keepOriginals {
		for _, name := range files {
			if err := os.Remove(name); err != nil {
				return "", err
			}
		}
	}
	return target, nil
}

func addFile(tw *tar.Writer, name string) error {
	f, err := os.Open(name)
	if err != nil {
		return err
	}
	defer f.Close()
	info, err := f.Stat()
	if err != nil {
		return err
	}
	hdr, err := tar.FileInfoHeader(info, "")
	if err != nil {
		return err
	}
	hdr.Name = filepath.Base(name)
	if err := tw.WriteHeader(hdr); err != nil {
		return err
	}
	_, err = io.Copy(tw, f)
	return err
}
