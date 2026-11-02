// Client of the embeddings service the version 2 index uses.

const EMBEDDINGS_URL = process.env.EMBEDDINGS_URL ?? "http://embeddings.internal:8080/v1/embed";

export async function embed(text: string): Promise<number[]> {
  const response = await fetch(EMBEDDINGS_URL, {
    method: "POST",
    headers: { "content-type": "application/json" },
    body: JSON.stringify({ input: text }),
  });
  if (!response.ok) {
    throw new Error(`embeddings service answered ${response.status}`);
  }
  return ((await response.json()) as { vector: number[] }).vector;
}
