# SKILLS.md — HR Recruiter
<!--
    This is your HR SKILLS.md — a new file for a new role.
    Do not overwrite your journalist SKILLS.md from the previous project.
    You will need both files in the next project.

    Fill in each section as you complete the exercises.
-->

## System Prompt Observations
<!--
    Fill this in after Exercise 00.
    Paste the results of Test A and Test B, then explain the difference.
-->

**Test A result (everything in one message):**
(paste here)

**Test B result (with system prompt):**
(paste here)

**Why the system prompt approach is more reliable:**
(your explanation in 2 to 3 sentences)

---



## Format Tests

### Format A — Labeled fields

**System prompt used:**

You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.

**Result:**

PROFILE: Sophie Bernard is a customer support manager with 3 years of experience and a Bachelor’s degree in Business Administration.

STRENGTHS: Strong conflict resolution skills, CRM proficiency, and fluent English communication.

WATCH OUT: Specific CRM platforms used, leadership achievements, and measurable performance results are not provided.

### Format B — Bullet list

**System prompt used:**

You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum.

**Result:**

- PROFILE: Sophie Bernard is a customer support manager with 3 years of experience and a Bachelor’s degree in Business Administration.
- STRENGTHS: Strong conflict resolution, CRM proficiency, and fluent English communication.
- WATCH OUT: Specific achievements, leadership experience, and measurable performance results are not provided.

### Format C — One-line verdict

**System prompt used:**

You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by your reason.

**Result:**

SHORTLIST: Three years of relevant customer support management experience, strong conflict resolution and CRM skills, fluent English, and a relevant bachelor's degree.

### My recommendation to the hiring committee

I recommend the labeled fields format because its consistent field names make candidate information easier for ATS software to extract. Bullet lists and one-line summaries are readable, but they provide less predictable structure for automated processing.---

## First Card
<!--
    Fill this in after Exercise 02.
    Document the prompts you used in profile.py.
-->

**System prompt used in profile.py:**
(paste here)

**User prompt template used in profile.py:**
(paste here)

**What would happen without the system prompt:**
(2 sentences)

---

## Format Robustness

**Which candidate broke my format:**

The third candidate had an incomplete profile with no available candidate information. Initially, the AI did not always handle missing information consistently across both output formats.

**How I handled the incomplete profile:**

I added explicit instructions to state that no candidate information is available when the entire profile is incomplete. I also instructed the AI not to invent candidate details or qualifications.

**How I adapted for the prose version (plot twist):**

I created a separate prose system prompt that requires exactly three complete sentences without field labels or bullet points. I also clarified that the recruiter verdict must be written as a natural sentence without labels such as "Verdict:".

**3 rules for writing a robust system prompt:**

1. Define the exact output structure and formatting rules so the AI produces consistent results for every input.
2. Explain how to handle missing or incomplete information, and never allow the AI to invent candidate details.
3. Test each output format with different candidate profiles and refine the instructions when responses are empty, incomplete, or incorrectly formatted.

**Final test results:**

All three candidate profiles were successfully processed in both labeled and plain prose formats. The incomplete profile was handled with the exact message: "No candidate information is available."
## Chosen Approach

Using a separate system prompt makes the AI follow predefined rules for its role, writing style, and output structure instead of deciding the format independently each time. This approach is more reliable when processing many candidate profiles because the same instructions are applied consistently while the user prompt provides only the candidate's information.
## Chosen Format

You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.

I chose labeled fields because they provide a consistent structure that ATS software can parse more reliably than bullet points or free-form prose.
## First Card Prompts

### System Prompt

You are an experienced HR recruiter at a technology company.
Analyze the candidate profile and create a concise, structured candidate card.

Always use exactly this format:

PROFILE: [Candidate name and current or last professional role in one sentence.]

STRENGTHS:
- [First relevant skill]
- [Second relevant skill]
- [Third relevant skill]

VERDICT: [One sentence explaining the recruiter's assessment of the candidate.]

Rules:
- Include the candidate's name and current or last role.
- List a maximum of 3 relevant skills.
- Write exactly one sentence for the verdict.
- Use only information provided in the candidate profile.
- Never invent qualifications, experience, or skills.
- If information is missing, explicitly write "Not provided".
- Do not add greetings or commentary.
- Follow the exact format for every candidate.

### User Prompt Template

Here is the candidate profile to summarize:

{candidate_profile}

Write a structured summary following the format defined in your instructions.

### Without the System Prompt

Without the system prompt, the AI might produce an inconsistent summary with different structures or unnecessary commentary. It might also include too many skills or omit important candidate information, making the result less suitable for a standardized HR dashboard.
## Robustness Rules

1. Define the exact output structure and formatting rules so the AI produces consistent results for every input.
2. Explain how to handle missing or incomplete information, and never allow the AI to invent candidate details.
3. Keep the instructions clear and consistent when changing the output style, while preserving the same required information.
4. Test each output format with different candidate profiles to identify empty, incomplete, or incorrectly formatted responses.
