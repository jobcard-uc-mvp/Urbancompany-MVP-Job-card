// Cloudflare Worker: a small proxy so the Job Card page can use Groq without exposing the API key.
// The key lives in the Worker secret GROQ_API_KEY. The page only sends {prompt}.
const GROQ_URL = "https://api.groq.com/openai/v1/chat/completions";
const MODELS = ["openai/gpt-oss-20b", "openai/gpt-oss-120b"];
const SYSTEM = "You turn a customer's message into JSON. Reply with one JSON object only. No prose, no code fence.";
const MAX_PROMPT = 9000;
const CORS = {
  "Access-Control-Allow-Origin": "*",
  "Access-Control-Allow-Methods": "POST, OPTIONS",
  "Access-Control-Allow-Headers": "Content-Type",
  "Access-Control-Max-Age": "86400",
};
const hits = new Map(); // best-effort limit per visitor, per Worker instance
const json = (o, status = 200) =>
  new Response(JSON.stringify(o), { status, headers: { ...CORS, "Content-Type": "application/json" } });

function extract(text) {
  const m = /\{[\s\S]*\}/.exec(text || "");
  if (!m) throw new Error("no JSON in reply");
  JSON.parse(m[0]);
  return m[0];
}

export default {
  async fetch(req, env) {
    if (req.method === "OPTIONS") return new Response(null, { status: 204, headers: CORS });
    if (req.method !== "POST") return json({ error: "POST only" }, 405);
    if (!env.GROQ_API_KEY) return json({ error: "no key" }, 500);

    const ip = req.headers.get("CF-Connecting-IP") || "x";
    const now = Date.now();
    const recent = (hits.get(ip) || []).filter((t) => now - t < 3600000);
    if (recent.length >= 60) return json({ error: "rate limit" }, 429);
    recent.push(now);
    hits.set(ip, recent);
    if (hits.size > 5000) hits.clear();

    let prompt = "";
    try { prompt = String((await req.json()).prompt || "").slice(0, MAX_PROMPT); } catch (e) { return json({ error: "bad request" }, 400); }
    if (!prompt) return json({ error: "empty" }, 400);

    let lastErr = "unknown";
    for (const model of MODELS) {
      const body = {
        model,
        messages: [{ role: "system", content: SYSTEM }, { role: "user", content: prompt }],
        temperature: 0,
        max_tokens: 900,
        reasoning_effort: "low",
      };
      const call = () =>
        fetch(GROQ_URL, {
          method: "POST",
          headers: { Authorization: "Bearer " + env.GROQ_API_KEY, "Content-Type": "application/json" },
          body: JSON.stringify(body),
        });
      let r = await call();
      if (r.status === 400) { delete body.reasoning_effort; r = await call(); }
      if (r.ok) {
        try {
          const d = await r.json();
          return json({ text: extract(d.choices[0].message.content) });
        } catch (e) { lastErr = "bad reply from " + model; continue; }
      }
      lastErr = model + ": HTTP " + r.status;
      if ([401, 403, 429].includes(r.status)) break;
    }
    return json({ error: lastErr.slice(0, 120) }, 502);
  },
};
