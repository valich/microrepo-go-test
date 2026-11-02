// Entry point of the report archive's search index build.

import { buildV1 } from "./v1";
import { buildV2 } from "./v2";
import type { IndexStats, IndexStore } from "./store";

export type IndexVersion = "1" | "2";

const DEFAULT_INDEX_VERSION: IndexVersion = "2";

const BUILDERS: Record<IndexVersion, (root: string, store: IndexStore) => Promise<IndexStats>> = {
  "1": buildV1,
  "2": buildV2,
};

export function indexVersion(): IndexVersion {
  const value = process.env.REPORT_INDEX_VERSION ?? DEFAULT_INDEX_VERSION;
  if (!(value in BUILDERS)) {
    throw new Error(`unknown report index version ${value}`);
  }
  return value as IndexVersion;
}

export async function buildIndex(
  root: string,
  store: IndexStore,
  version: IndexVersion = indexVersion(),
): Promise<IndexStats> {
  return BUILDERS[version](root, store);
}
