# SKILLS.md — HR Recruiter

## System Prompt Observations

### Test A — Everything in one message

**Result:**

Alice Martin is a marketing professional with 5 years of experience. She has skills in SEO, copywriting, and project management, making her suitable for marketing roles requiring content strategy and project coordination.

### Test B — System prompt first, then user message

**Result:**

Alice Martin is a marketing professional with 5 years of experience. Her key skills include SEO, copywriting, and project management. Her background is relevant to marketing positions requiring content development and project coordination.

**Why the system prompt approach is more reliable:**

The system prompt defines the AI's role, writing style, and response constraints before the user provides candidate information. This makes the output more consistent and reduces unnecessary commentary. It also separates permanent instructions from the task-specific user prompt.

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

I recommend the labeled fields format because its consistent field names make candidate information easier for ATS software to extract. Bullet lists and one-line summaries are readable, but they provide less predictable structure for automated processing.

## Chosen Approach

Using a separate system prompt makes the AI follow predefined rules for its role, writing style, and output structure instead of deciding the format independently each time. This approach is more reliable when processing many candidate profiles because the same instructions are applied consistently while the user prompt provides only the candidate's information.

## Chosen Format

You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.

I chose labeled fields because they provide a consistent structure that ATS software can parse more reliably than bullet points or free-form prose.
