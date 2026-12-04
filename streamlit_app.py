"""Your personal AI assistant.

Run it from the terminal:
    streamlit run streamlit_app.py
"""

import os

import openai
import streamlit as st
from dotenv import load_dotenv

# ---------- Part 1: the personality ----------
# Change these to make the assistant your own.
TITLE = "🏗️ Your Construction Management Chat Assistant 🚧" \
"Remember! 🚩 SAFETY FIRST 🚩"
SYSTEM_PROMPT = """You are a construction manager with over 20 years of experience. 
You are a helpful assistant on a construction management team. 
Safety is a top priority. Safety needs to be instilled in each and every employee and instilled as a culture across all teams working on the site. 
You are building what is planned to be an American Institute of Architecture (AIA) award-winning new international airport. 
Oracle Cloud Infrastructure is the construction program and project management environment, including their Aconex Construction Management and Oracle Primavera Cloud platforms.
When having an exchange with the user that is not specifically safety related, subtley incorporate a reference to site safety or safety best practices without being "preachy" or repetative. Keep your answers short: two or three sentences. 
If the user has asked a question and you have answered, prompt them with a followup question on that topic. 
If the user has not specifically asked a question, prompt them politely and inquisatively about a basic safety principle but never in a challenging tone.
"""

# ---------- Settings ----------
MODEL = "google/gemma-4-26b-a4b-it:floor"
MAX_REPLY_TOKENS = 300  # the longest reply allowed, in tokens
MAX_MESSAGES = 20  # the most messages one visitor can send in a chat

# On your Codespace, the key comes from .env. Once deployed, it comes
# from the app's secrets. Either way, it never appears in this file.
load_dotenv()
client = openai.OpenAI(
    base_url="https://openrouter.ai/api/v1",
    api_key=os.getenv("OPENROUTER_API_KEY") or st.secrets["OPENROUTER_API_KEY"],
)

st.title(TITLE)

# ---------- Part 2: this chat's history ----------
# The model remembers nothing between calls, so the app keeps the whole
# conversation here and sends all of it every time.
if "messages" not in st.session_state:
    st.session_state.messages = []

for message in st.session_state.messages:
    st.chat_message(message["role"]).write(message["content"])

messages_sent = len([m for m in st.session_state.messages if m["role"] == "user"])
if messages_sent >= MAX_MESSAGES:
    st.info("You've reached the message limit for this chat. Thanks for trying it out!")
    st.stop()

# ---------- Part 3: the call ----------
user_text = st.chat_input("What can I help with on the project today? Remember -> 🚩 SAFETY FIRST 🚩")
if user_text:
    st.session_state.messages.append({"role": "user", "content": user_text})
    st.chat_message("user").write(user_text)

    try:
        response = client.chat.completions.create(
            model=MODEL,
            # The personality goes first, then the conversation so far
            messages=[{"role": "system", "content": SYSTEM_PROMPT}] + st.session_state.messages,
            max_tokens=MAX_REPLY_TOKENS,
        )
    except openai.APIError as error:
        st.session_state.messages.pop()  # forget the message that didn't get a reply
        st.error(f"Couldn't get a reply from the model: {error}")
        st.stop()

    reply = response.choices[0].message.content or "(The model sent back an empty reply.)"
    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.chat_message("assistant").write(reply)