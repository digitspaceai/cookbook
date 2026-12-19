// List every model you can call. No key needed.
//   npx tsx src/06-list-models.ts [filter]
const baseURL = process.env.DIGITSPACE_BASE_URL ?? "https://api.digitspace.ai/v1";
const needle = (process.argv[2] ?? "").toLowerCase();

interface Model {
  id: string;
  providers?: string[];
}

const response = await fetch(`${baseURL}/models`);
if (!response.ok) throw new Error(`GET /models failed: ${response.status}`);
const { data } = (await response.json()) as { data: Model[] };

const shown = data.filter((model) => model.id.toLowerCase().includes(needle)).sort((a, b) => a.id.localeCompare(b.id));
for (const model of shown) console.log(model.id.padEnd(36), (model.providers ?? []).join(", "));
console.log(`\n${shown.length} of ${data.length} models`);
