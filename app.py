import os

import streamlit as st
from dotenv import load_dotenv
from openai import OpenAI

load_dotenv()

GROQ_API_KEY = os.getenv("GROQ_API_KEY")
MODEL = "openai/gpt-oss-120b"
BASE_URL = "https://api.groq.com/openai/v1"
DEFAULT_SYSTEM_PROMPT = os.getenv(
    "SYSTEM_PROMPT",
    "You are a helpful, concise, and friendly AI assistant.",
)


@st.cache_resource
def get_client():
    return OpenAI(base_url=BASE_URL, api_key=GROQ_API_KEY)


def reset_chat():
    st.session_state.messages = [
        {"role": "system", "content": st.session_state.system_prompt}
    ]


st.set_page_config(page_title="Groq Chatbot", page_icon="💬")

if "system_prompt" not in st.session_state:
    st.session_state.system_prompt = DEFAULT_SYSTEM_PROMPT

if "messages" not in st.session_state:
    reset_chat()

with st.sidebar:
    st.header("Settings")
    st.session_state.system_prompt = st.text_area(
        "System prompt",
        value=st.session_state.system_prompt,
        height=150,
    )
    temperature = st.slider("Temperature", 0.0, 2.0, 0.7, 0.1)
    max_tokens = st.slider("Max tokens", 64, 8192, 1024, 64)
    if st.button("Reset conversation"):
        reset_chat()
        st.rerun()
    st.caption(f"Model: `{MODEL}`")

st.title("🤖 AI Chatbot")
st.caption(f"Powered by Groq · {MODEL}")

if not GROQ_API_KEY:
    st.error(
        "GROQ_API_KEY is not set. Create a `.env` file with `GROQ_API_KEY=...` "
        "or set it as an environment variable."
    )
    st.stop()

for message in st.session_state.messages:
    if message["role"] == "system":
        continue
    with st.chat_message(message["role"]):
        st.markdown(message["content"])

if prompt := st.chat_input("Type your message..."):
    st.session_state.messages.append({"role": "user", "content": prompt})
    with st.chat_message("user"):
        st.markdown(prompt)

    with st.chat_message("assistant"):
        try:
            client = get_client()
            stream = client.chat.completions.create(
                model=MODEL,
                messages=st.session_state.messages,
                temperature=temperature,
                max_tokens=max_tokens,
                stream=True,
            )
            reply = st.write_stream(stream)
        except Exception as e:
            st.error(f"Request failed: {e}")
            st.stop()

    st.session_state.messages.append({"role": "assistant", "content": reply})