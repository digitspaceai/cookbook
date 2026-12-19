// Get JSON that matches a schema. Broken JSON is repaired by DigitSpace
// (header `x-digitspace-repaired: json`), but not checked against your
// schema, so validate what you get.
//   npx tsx src/05-structured-output.ts
import { client } from "./client.js";

const schema = {
  type: "object",
  properties: {
    category: { type: "string", enum: ["billing", "delivery", "product", "other"] },
    urgent: { type: "boolean" },
    summary: { type: "string" },
  },
  required: ["category", "urgent", "summary"],
  additionalProperties: false,
} as const;

const { data: reply, response } = await client.chat.completions
  .create({
    model: "auto",
    messages: [
      { role: "system", content: "Classify the customer's ticket." },
      { role: "user", content: "I was charged twice for order 4417 and need the second charge refunded before payday." },
    ],
    response_format: {
      type: "json_schema",
      json_schema: { name: "ticket", strict: true, schema },
    },
  })
  .withResponse();

const data = JSON.parse(reply.choices[0]?.message.content ?? "{}") as Record<string, unknown>;
const missing = schema.required.filter((key) => !(key in data));
if (missing.length) throw new Error(`Answer is missing ${missing.join(", ")}`);

console.log(JSON.stringify(data, null, 2));
if (response.headers.get("x-digitspace-repaired") === "json") console.log("(the JSON was repaired by DigitSpace)");
