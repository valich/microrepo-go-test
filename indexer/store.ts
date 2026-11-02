// The tables the index builds write, and what a build reports.

export interface IndexStats {
  files: number;
  entries: number;
  seconds: number;
}

export interface IndexStore {
  dropTable(table: string): Promise<void>;
  insert(table: string, rows: object[]): Promise<number>;
  deleteWhere(table: string, column: string, value: string): Promise<number>;
  readManifest(): Promise<Record<string, number>>;
  writeManifest(manifest: Record<string, number>): Promise<void>;
}

export const TERMS_TABLE = "report_terms";
export const SECTIONS_TABLE = "report_sections";
