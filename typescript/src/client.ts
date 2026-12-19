import OpenAI from "openai";

/** One OpenAI client pointed at DigitSpace, shared by the examples. */
export const client = new OpenAI({
  apiKey: process.env.DIGITSPACE_API_KEY,
  baseURL: process.env.DIGITSPACE_BASE_URL ?? "https://api.digitspace.ai/v1",
});
