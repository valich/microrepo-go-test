// Index version 1: a word index of whole report files, rebuilt from scratch.

import { promises as fs } from "fs";
import * as path from "path";
import { TERMS_TABLE, type IndexStats, type IndexStore } from "./store";

const MIN_TERM_LENGTH = 3;

async function reportFiles(root: string): Promise<string[]> {
  const names = await fs.readdir(root);
  return names.filter((n) => n.endsWith(".csv")).map((n) => path.join(root, n));
}

export async function buildV1(root: string, store: IndexStore): Promise<IndexStats> {
  const started = Date.now();
  await store.dropTable(TERMS_TABLE);
  let entries = 0;
  const files = await reportFiles(root);
  for (const file of files) {
    const text = (await fs.readFile(file, "utf-8")).toLowerCase();
    const terms = new Set(text.split(/[^a-z0-9]+/).filter((t) => t.length >= MIN_TERM_LENGTH));
    entries += await store.insert(
      TERMS_TABLE,
      [...terms].map((term) => ({ term, file })),
    );
  }
  return { files: files.length, entries, seconds: (Date.now() - started) / 1000 };
}
