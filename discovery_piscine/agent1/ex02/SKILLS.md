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
<!--
    Fill this in after Exercise 01.
    Document the 3 format experiments.
-->

**Format A — Labeled fields:**
System prompt used:
(paste here)

Result:
(paste here)

**Format B — Bullet list:**
System prompt used:
(paste here)

Result:
(paste here)

**Format C — One-line verdict:**
System prompt used:
(paste here)

Result:
(paste here)

**My recommendation to the hiring committee:**
(2 sentences on which format you would choose and why)

---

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
<!--
    Fill this in after Exercise 03.
    Document what you learned from processing all 3 candidates.
-->

**Which candidate broke my format:**
(describe what happened)

**How I handled the incomplete profile:**
(describe your fix)

**How I adapted for the prose version (plot twist):**
(describe the change in your system prompt)

**3 rules for writing a robust system prompt:**
1. (rule one)
2. (rule two)
3. (rule three)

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
