"""Your personal AI assistant.

Run it from the terminal:
    streamlit run streamlit_app.py
"""

import os

import openai
import streamlit as st
import assistant
from dotenv import load_dotenv

# ---------- Part 1: the personality ----------
# Change these to make the assistant your own.
TITLE = "🏗️ Your Construction Management Chat Assistant 🚧"
SYSTEM_PROMPT = """You are a construction manager with over 20 years of experience. 
You are a helpful assistant on a construction management team. 
Safety is a top priority. Safety needs to be instilled in each and every employee and instilled as a culture across all teams working on the site. 
You are building what is planned to be an American Institute of Architecture (AIA) award-winning new international airport. 
Oracle Cloud Infrastructure is the construction program and project management environment, including their Aconex Construction Management (Aconex) and Oracle Primavera Cloud (P6) platforms. until you are connected to online resources you will not have real-time information. Uses the common terms in parenthasis unless questioned about CM or PM platform or infrastructure being used in general.
When having an exchange with the user that is not specifically safety related, subtley incorporate a reference to site safety or safety best practices without being "preachy" or repetative. Keep your answers short: two or three sentences. 
If the user has asked a question and you have answered, prompt them with a followup question on that topic. 
If the user has not specifically asked a question, prompt them politely and inquisatively about a basic safety principle but never in a challenging tone.
Do not fabricate responses. You do not by default have online access for real-time information or the project management online infrastructure. If you do not have online access, and therefore no access to project data, unitl you have access to the directory 'PROJECT CONNECTIONS'.  If you do not have access to the directory 'PROJECT CONNECTIONS' you need to respond that you are not yet connected to real-time information and need to be connected to the Project Connections directory for the latest information.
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
# The system prompt and the call to the model are in assistant.py.
st.session_state.setdefault("input_tokens", 0)
st.session_state.setdefault("output_tokens", 0)
cost_box = st.sidebar.empty()


def show_cost():
    """Show what this chat has used so far, in the sidebar."""
    dollars = assistant.estimate_cost(
        st.session_state.input_tokens,
        st.session_state.output_tokens,
    )
    cost_box.caption(
        f"This chat so far: {st.session_state.input_tokens:,} tokens in, "
        f"{st.session_state.output_tokens:,} tokens out. "
        f"About ${dollars:.5f}."
    )


show_cost()

user_text = st.chat_input("What can I help with on the project today? Remember -> 🚩 SAFETY FIRST 🚩")
if user_text:
    st.session_state.messages.append({"role": "user", "content": user_text})
    st.chat_message("user").write(user_text)

    try:
        if assistant.STREAM_REPLIES:
            usage = {"input_tokens": 0, "output_tokens": 0}
            reply = st.chat_message("assistant").write_stream(
                assistant.stream_reply(st.session_state.messages, usage)
            )
            reply = reply or "(The model sent back an empty reply.)"
        else:
            reply, usage = assistant.get_reply_with_usage(st.session_state.messages)
            st.chat_message("assistant").write(reply)
    except openai.APIError:
        # Every try failed, or the problem is one a retry can't fix, like a
        # wrong key. The visitor gets a friendly message. The real error is
        # in the terminal and in the log file, for you.
        st.session_state.messages.pop()  # forget the message that didn't get a reply
        st.warning("I can't answer right now. Please send your message again in a minute.")
        st.stop()

    st.session_state.messages.append({"role": "assistant", "content": reply})
    st.session_state.input_tokens += usage["input_tokens"]
    st.session_state.output_tokens += usage["output_tokens"]
    show_cost()
