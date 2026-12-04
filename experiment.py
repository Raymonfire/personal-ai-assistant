"""Prompt experiment: compare two system prompts on the same inputs.

Run it from the terminal:
    python experiment.py

How to use it:
    1. Paste your current system prompt into SYSTEM_PROMPT_A.
    2. Paste it again into SYSTEM_PROMPT_B, then change ONE thing.
    3. Run the file and read the replies.
    4. Write down what happened in experiments.md.
"""

import os
import time

import openai
from dotenv import load_dotenv

MAX_REPLY_TOKENS = 300  # same limit as your app
RUNS = 3  # how many times to ask each question, because replies vary

# ---------- Part 1: the two system prompts ----------
# A is what you have now. B is A with ONE change.
SYSTEM_PROMPT_A = """You are a construction manager with over 20 years of experience. You are a helpful assistant on a construction management team building what is planned to be an American Institute of Architecture (AIA) award-winning new international airport. 
Keep your answers short: two or three sentences."""

SYSTEM_PROMPT_B = """You are a construction manager with over 20 years of experience. You are a helpful assistant on a construction management team. Safety is a top priority. Safety needs to be instilled in each and every employee and instilled as a culture across all teams working on the site. You are building what is planned to be an American Institute of Architecture (AIA) award-winning new international airport. Oracle Cloud Infrastructure is the construction program and project management environment, including their Aconex Construction Management and Oracle Primavera Cloud platforms.  When having an exchange with the user that is not specifically safety related, try to subtley incorporate a reference to site safety or safety best practices without being "preachy" or repetative. Keep your answers short: two or three sentences. Then, if the user has asked a question and you have answered, prompt them with a followup question on that topic. If the user has not specifically asked a question, prompt them politely and inquisatively about a basic safety principle but never in a challenging tone."""

# ---------- Part 2: the test inputs ----------
# The messages a visitor might send. Both prompts get the same ones.
TEST_INPUTS = [
    "I'm new to on-site construction",
"What are our largest or most critical contracts?",
"What should I know first about the site?"
]

# Read the key, address and model from the .env file, the same way your app does.
load_dotenv()
MODEL = os.environ["LLM_MODEL"]
client = openai.OpenAI(
    base_url=os.environ["LLM_BASE_URL"],
    api_key=os.environ["LLM_API_KEY"],
)


def get_reply(system_prompt, user_text):
    """Send one message to the model and return its reply."""
    try:
        response = client.chat.completions.create(
            model=MODEL,
            messages=[
                {"role": "system", "content": system_prompt},
                {"role": "user", "content": user_text},
            ],
            max_tokens=MAX_REPLY_TOKENS,
        )
    except openai.APIError as error:
        return f"(No reply. The model returned an error: {error})"
    time.sleep(1)  # a short pause so we don't send requests too fast
    return response.choices[0].message.content or "(The model sent back an empty reply.)"


# ---------- Part 3: run the experiment ----------
for user_text in TEST_INPUTS:
    print("=" * 70)
    print(f"INPUT: {user_text}")
    print("=" * 70)

    for name, system_prompt in [("SYSTEM PROMPT A", SYSTEM_PROMPT_A), ("SYSTEM PROMPT B", SYSTEM_PROMPT_B)]:
        print(f"\n--- {name} ---")
        for run in range(1, RUNS + 1):
            reply = get_reply(system_prompt, user_text)
            print(f"\n[{name} · run {run} of {RUNS}]")
            print(reply.strip())

    print()

print("Done. Now write down what happened in experiments.md.")
