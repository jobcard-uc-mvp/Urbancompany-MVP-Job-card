"""Job Card prototype on Streamlit, with the AI step run by Groq (free tier).

How it works
- The prototype page is shown as a Streamlit component (jobcard_component/index.html).
- When the user taps "Next", the page sends the typed message to this Python file.
- Python calls Groq with a key kept in Streamlit secrets, then sends the answer back.
- The page checks every field the AI returns against fixed lists. Prices never come from the AI.
- If Groq fails or the limit is hit, the page quietly falls back to its built-in rules.
"""
import json
import os
import re
import time

import requests
import streamlit as st
import streamlit.components.v1 as components

st.set_page_config(page_title="Job Card prototype", page_icon="✨", layout="wide")
st.markdown(
    "<style>#MainMenu,footer,header{visibility:hidden}.block-container{padding:0.5rem 0.5rem 0}</style>",
    unsafe_allow_html=True,
)

GROQ_URL = "https://api.groq.com/openai/v1/chat/completions"
MODEL = st.secrets.get("GROQ_MODEL", "openai/gpt-oss-20b")
FALLBACK_MODEL = "openai/gpt-oss-120b"
MAX_CALLS_PER_SESSION = 25
MAX_PROMPT_CHARS = 2500  # the page's prompt is about 1,500 characters plus the customer text

SYSTEM = "You turn a customer's message into JSON. Reply with one JSON object only. No prose, no code fence."


def _extract_json(text: str) -> str:
    """Return the first {...} block in the model's reply, or raise ValueError."""
    m = re.search(r"\{.*\}", text or "", flags=re.S)
    if not m:
        raise ValueError("no JSON in reply")
    json.loads(m.group(0))  # validates
    return m.group(0)


def call_groq(prompt: str, key: str) -> str:
    headers = {"Authorization": f"Bearer {key}", "Content-Type": "application/json"}
    last_err = "unknown"
    for model in (MODEL, FALLBACK_MODEL):
        body = {
            "model": model,
            "messages": [{"role": "system", "content": SYSTEM}, {"role": "user", "content": prompt}],
            "temperature": 0,
            "max_tokens": 600,
        }
        if model.startswith("openai/gpt-oss"):
            body["reasoning_effort"] = "low"
        r = requests.post(GROQ_URL, headers=headers, json=body, timeout=20)
        if r.status_code == 400 and "reasoning_effort" in body:  # model does not accept the option
            body.pop("reasoning_effort")
            r = requests.post(GROQ_URL, headers=headers, json=body, timeout=20)
        if r.ok:
            try:
                return _extract_json(r.json()["choices"][0]["message"]["content"])
            except (KeyError, ValueError, json.JSONDecodeError) as e:
                last_err = f"bad reply from {model}: {e}"
                continue
        last_err = f"{model}: HTTP {r.status_code}"
        if r.status_code in (401, 403, 429):
            break  # a second model will not help with a bad key or a rate limit
    raise RuntimeError(last_err)


key = st.secrets.get("GROQ_API_KEY", "")
if not key:
    st.warning(
        "No GROQ_API_KEY in secrets, so the prototype runs in quick mode (rule-based, no AI). "
        "Add the key in the app's Secrets to switch the AI on."
    )

component = components.declare_component("jobcard", path=os.path.dirname(os.path.abspath(__file__)))
ai_result = st.session_state.get("ai_result")
value = component(ai_result=ai_result, key="jobcard", default=None)

if isinstance(value, dict) and value.get("id") and value["id"] != st.session_state.get("last_id"):
    st.session_state["last_id"] = value["id"]
    calls = st.session_state.get("calls", 0)
    prompt = str(value.get("prompt", ""))[:MAX_PROMPT_CHARS]
    out = {"id": value["id"]}
    if not key:
        out["error"] = "no key"
    elif calls >= MAX_CALLS_PER_SESSION:
        out["error"] = "session limit"
    else:
        st.session_state["calls"] = calls + 1
        try:
            out["text"] = call_groq(prompt, key)
        except Exception as e:  # any failure -> page falls back to its rules
            out["error"] = str(e)[:120]
    st.session_state["ai_result"] = out
    st.rerun()
