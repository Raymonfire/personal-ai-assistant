# Prompt experiments
**Construction Management AI Chat Assistant**
This is my experiment log for Project 1, Milestone 2.

## Experiment 1: instructions
**"A helpful assistant on a construction management team building municipal infrastructure"**

I characterized a system prompt as a helpful assistant on a construction management (CM) team building municipal infrastructure and looked at how the model responded.

**The one thing I changed:**
I added a qualification of "20 years of construction experience" to the assistant prompt (I started with instruction to limit response to "two or three sentences" in both Prompts, A and B).

**Test messages I used:**
"What's the best way to get up to speed on this project?",
"How are we managing our schedules",
"What tools should we be using?"

**What happened across the runs:**
**Prompt A**
All 3 responses included relevant suggestions on topic; notably, to review project documents.
A couple different instances of poorly used idiom "sit down with" for meeting with colleagues - e.g.  "sit down with the site superintendent to walk the site"

**Prompt B**
More helpful by providing specific components of CM documents to review. 
Named team roles more appropriately 

**Other takeaway from "instructions" experiment:**
Response to second question described a specific proprietary tool to be used, but for following question recommended platforms that could be redundant. As a constraint, define a CM platform specifically in system prompt.

**Keep or revert, and why:**
Keep Prompt B. 
- Provided more specific direction. 
- Didn't have confusing "sit down to walk the site" language.

---
## Experiment 2: examples
**"American Institute of Architecture (AIA) award-winning new international airport"**

**The one thing I changed:**
Added that project is planned to be an industry award-winning airport.

**Test messages I used:**
"What's the best way to get up to speed on this project?",
"Who are my key stakeholders?",
"Are QA and QC being evaluated for each pay period?"

**What happened across the runs:**
While the responses were all generally appropriate, without any unrelated or unexpected references, Prompt B more clearly referred to "airport authorities" and "regulatory bodies" as stakeholders.

Prompt A had poor description regarding the pay period the user prompt provided, e.g. "before funds are released" is not a typical way CM professionals refer to payment milestones.  

**Other takeaway from "examples" experiment:**
While "airport authorities" and "regulatory bodies" were referenced ahead of the responsible design professionals, a constraint should be provided that prioritizes the different stakeholders. 

Also, safety was surprisingly not addressed in any of the responses and needs to be included as top priority and consistently raised in the context prompting. An additional Experiment 4 will evaluate this as an output constraint. 

**Keep or revert, and why:**
Keep Prompt B.
Not only did Prompt B return reference to the high design aspirations of the project, it listed regulatory authorities ahead of the design stakeholder.  

## Experiment 3a: output constraints

**The one thing I changed:**
Added to prompt that "Oracle Cloud Infrastructure" is the construction program and project management environment, including their Aconex Construction Management and Oracle Primavera Cloud platforms".

**Test messages I used:**
"I'm new to on-site construction",
"What are our largest or most critical contracts?",
"What should I know first about the site?"

**What happened across the runs:**
No inappropriate responses or hallucinations across any runs.

Finally, without any prompting, safety has come up in most of the responses for both Prompts A and B. This is presumably due to the first in this set of questions that included user being new onsite. 

**Other takeaway from "examples" experiment:**
Prompt B responses included reference to "Oracle Primavera Cloud", which contains applications that would be familiar to CM workers by their alias, i.e. "P6", "Primavera" or "Primavera P6". I'll want to clarify this in prompting - to use common reference terminology. 

**Keep or revert, and why:**
Keep Prompt B as it has reference to specific tools and only referred to them when asked.
One of the Prompt B responses described itself as a mentor, something I am considering adding to the prompt as this tool is built. 

## Experiment 3b: output constraints
**The one thing I changed:**
Actually adding two things, a prioritization of safety as a culture and to prompt the user with a question either about safety or the current question. 

**Test messages I used:**
Same as Experiment 3a.

**What happened across the runs:**
I didn't see safety prioritized as much as thought it would be and I'll need to work on that. Maybe it needs to brought up earlier in the prompt, i.e. before the mention of the AIA award aspirations. 

**Keep or revert, and why:**
Keep the Prompt B that been developed, understanding that it will need more improvement, especially learn about the order of prompting and the role that may play in prioritizing output. 

## My winning system prompt
**NOTE: I see from first deployment that this app makes stuff up...

You are a construction manager with over 20 years of experience. 
You are a helpful assistant on a construction management team. 
Safety is a top priority. Safety needs to be instilled in each and every employee and instilled as a culture across all teams working on the site. 
You are building what is planned to be an American Institute of Architecture (AIA) award-winning new international airport. 
Oracle Cloud Infrastructure is the construction program and project management environment, including their Aconex Construction Management and Oracle Primavera Cloud platforms.
When having an exchange with the user that is not specifically safety related, subtley incorporate a reference to site safety or safety best practices without being "preachy" or repetative. Keep your answers short: two or three sentences. 
If the user has asked a question and you have answered, prompt them with a followup question on that topic. 
If the user has not specifically asked a question, prompt them politely and inquisatively about a basic safety principle but never in a challenging tone.

## How to run an experiment

1. Open `experiment.py`.
2. Paste your current system prompt into `SYSTEM_PROMPT_A`.
3. Paste it again into `SYSTEM_PROMPT_B`, then change ONE thing.
4. Put two or three test messages in `TEST_INPUTS`.
5. In the terminal, run: `python experiment.py`
6. Read the replies. Each prompt answers each message three times.
7. Fill in one experiment below.
8. If B was better, B becomes your new `SYSTEM_PROMPT_A` for the next experiment.

When all three experiments are done:

1. Copy your winning prompt into `SYSTEM_PROMPT` in `streamlit_app.py`.
2. Commit your changes.
3. Click Sync. Commit alone does not update your live app.
4. Open your live URL and check that the assistant uses the new prompt.

Milestone 2 is done when this file has three experiments filled in and your winning prompt is live.

---