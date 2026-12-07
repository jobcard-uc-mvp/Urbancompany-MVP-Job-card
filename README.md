# Job Card prototype on Streamlit (AI by Groq)

Concept prototype for a product case study. It is not the Urban Company app. Nothing is booked, paid or stored.
All prices come from fixed tables in the page. The AI only reads the customer's message into fields.

## Files
- `app.py` – Streamlit app. Calls Groq on the server, so the key is never in the browser.
- `jobcard_component/index.html` – the prototype page, built by `build.py`.
- `build.py` – rebuilds the component page from the MVP `index.html` (run it again after any page change).
- `requirements.txt`, `.streamlit/secrets.toml.example`, `.gitignore`

## Deploy (about 10 minutes)
1. **Groq key (free):** sign in at https://console.groq.com, open *API Keys*, create a key (starts with `gsk_`).
2. **GitHub:** create a new public repository and upload everything in this folder
   (do not upload a real `secrets.toml`).
3. **Streamlit Community Cloud:** go to https://share.streamlit.io, sign in with GitHub, choose *Create app*,
   pick the repository, branch `main`, main file `app.py`.
4. Open *Advanced settings* -> *Secrets* and paste:
   `GROQ_API_KEY = "gsk_your_key_here"`
5. Click *Deploy*. The first start takes a minute or two.

## Check it works
Open the app, tap *Describe your job*, type "wife needs waxing and a facial at home", tap Next.
The Job Card page shows "I filled in N of M from your message" and the card badge says "Job Card assistant (AI)".
If it says "I picked up…" instead, the app is in quick mode: check the secret name and that the key is active.

## Good to know
- Free Groq limits apply per model. This app stops after 25 AI calls per visitor session and then
  falls back to the built-in rules, so the demo never breaks.
- Default model is `openai/gpt-oss-20b`, with `openai/gpt-oss-120b` as backup. The older `llama-3.1-8b-instant`
  was shut down by Groq in August 2026. To change the model add `GROQ_MODEL = "..."` to Secrets.
- Voice dictation depends on the browser allowing the microphone inside an embedded frame. If it does not work
  on the deployed app, typing still works.
- Messages typed by users are sent to Groq. The page warns users not to type personal details.
- Streamlit Community Cloud puts idle apps to sleep. Open the link once before a demo to wake it.
