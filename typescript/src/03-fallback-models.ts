// Fall back to other models, in order, when the one you want can't answer.
// `models` isn't an OpenAI field, so it's added to the body as-is.
//   npx tsx src/03-fallback-models.ts
import { client } from "./client.js";

const reply = await client.chat.completions.create({
  model: "claude-sonnet-5-5",
  messages: [{ role: "user", content: "Summarise in one line: the printer on level 3 is jammed again." }],
  // @ts-expect-error DigitSpace extension: up to three fallback models.
  models: ["gpt-6-luna", "claude-haiku-5-5"],
});

console.log("answered by:", reply.model);
console.log(reply.choices[0]?.message.content);
