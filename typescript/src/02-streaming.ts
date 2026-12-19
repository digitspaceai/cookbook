// Show the answer as it is written. The last chunk carries `usage` and an
// empty `choices` list; if it never arrives, the stream ended early.
//   npx tsx src/02-streaming.ts
import { client } from "./client.js";

const stream = await client.chat.completions.create({
  model: "auto",
  messages: [{ role: "user", content: "Count to five, one number per line." }],
  stream: true,
});

let tokens: number | undefined;
for await (const chunk of stream) {
  const text = chunk.choices[0]?.delta.content;
  if (text) process.stdout.write(text);
  if (chunk.usage) tokens = chunk.usage.total_tokens;
}

console.log(tokens === undefined ? "\nThe stream ended early. Retry the request." : `\ntokens: ${tokens}`);
