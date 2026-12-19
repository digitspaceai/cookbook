// Let the model call your functions, then answer with their results.
//   npx tsx src/04-tool-calling.ts
import type OpenAI from "openai";

import { client } from "./client.js";

function getWeather(city: string) {
  // A stand-in for a real weather service.
  return { city, forecast: "thunderstorms after 3pm", temperature_c: 31 };
}

const tools: OpenAI.Chat.ChatCompletionTool[] = [
  {
    type: "function",
    function: {
      name: "get_weather",
      description: "Current weather for a city",
      parameters: {
        type: "object",
        properties: { city: { type: "string" } },
        required: ["city"],
      },
    },
  },
];

const messages: OpenAI.Chat.ChatCompletionMessageParam[] = [
  { role: "user", content: "Should I bring an umbrella in Singapore this afternoon?" },
];

const first = await client.chat.completions.create({ model: "auto", messages, tools });
const message = first.choices[0]?.message;

if (!message?.tool_calls?.length) {
  console.log(message?.content);
} else {
  messages.push(message);
  for (const call of message.tool_calls) {
    if (call.type !== "function") continue;
    const args = JSON.parse(call.function.arguments) as { city: string };
    console.log(`calling ${call.function.name}(${JSON.stringify(args)})`);
    messages.push({ role: "tool", tool_call_id: call.id, content: JSON.stringify(getWeather(args.city)) });
  }
  const final = await client.chat.completions.create({ model: "auto", messages, tools });
  console.log(final.choices[0]?.message.content);
}
