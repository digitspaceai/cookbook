// Send your first request. "auto" lets DigitSpace pick the model.
//   npx tsx src/01-first-request.ts
import { client } from "./client.js";

const reply = await client.chat.completions.create({
  model: "auto",
  messages: [{ role: "user", content: "Say hello in three languages." }],
});

console.log(reply.choices[0]?.message.content);
console.log("\ntokens:", reply.usage?.total_tokens ?? "n/a");
