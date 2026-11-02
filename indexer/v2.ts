// Index version 2: embeddings of each account's section, updated for changed files only.

import { promises as fs } from "fs";
import * as path from "path";
import { embed } from "./embeddings";
import { SECTIONS_TABLE, type IndexStats, type IndexStore } from "./store";

function sections(text: string): Map<string, string[]> {
  const byAccount = new Map<string, string[]>();
  for (const line of text.split("\n").slice(1)) {
    const account = line.split(",")[0];
    if (!account) continue;
    byAccount.set(account, [...(byAccount.get(account) ?? []), line]);
  }
  return byAccount;
}

export async function buildV2(root: string, store: IndexStore): Promise<IndexStats> {
  const started = Date.now();
  const before = await store.readManifest();
  const after: Record<string, number> = {};
  let files = 0;
  let entries = 0;
  for (const name of (await fs.readdir(root)).filter((n) => n.endsWith(".csv"))) {
    const file = path.join(root, name);
    after[file] = (await fs.stat(file)).mtimeMs;
    if (before[file] === after[file]) continue;
    files += 1;
    await store.deleteWhere(SECTIONS_TABLE, "file", file);
    const text = await fs.readFile(file, "utf-8");
    for (const [account, lines] of sections(text)) {
      const vector = await embed(lines.join("\n"));
      entries += await store.insert(SECTIONS_TABLE, [{ file, account, vector }]);
    }
  }
  for (const file of Object.keys(before).filter((f) => !(f in after))) {
    await store.deleteWhere(SECTIONS_TABLE, "file", file);
  }
  await store.writeManifest(after);
  return { files, entries, seconds: (Date.now() - started) / 1000 };
}
