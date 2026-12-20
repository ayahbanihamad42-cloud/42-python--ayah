# Exercise 01 — Format as a Constraint

## Format Tests

### Format A — Labeled fields

System Prompt:
You are an HR recruiter. Always respond using these exact fields:
PROFILE: [one sentence]
STRENGTHS: [one sentence]
WATCH OUT: [one gap or missing information]
Never add anything outside these three fields.

Result:
PROFILE: Sophie Bernard is a customer support manager with 3 years of experience and a Bachelor’s degree in Business Administration.

STRENGTHS: Strong conflict resolution skills, CRM proficiency, and fluent English communication.

WATCH OUT: Specific CRM platforms used, leadership achievements, and measurable performance results are not provided.

### Format B — Bullet list

System Prompt:
You are an HR recruiter. Always respond with a bullet list only.
No introduction, no conclusion.
Each bullet is one sentence maximum.

Result:
- **PROFILE:** Sophie Bernard is a customer support manager with 3 years of experience and a Bachelor’s degree in Business Administration.
- **STRENGTHS:** Strong conflict resolution, CRM proficiency, and fluent English communication.
- **WATCH OUT:** Specific achievements, leadership experience, and measurable performance results are not provided.

### Format C — One-line verdict

System Prompt:
You are an HR recruiter. Respond with exactly one sentence.
Start with SHORTLIST or PASS followed by your reason.

Result:
SHORTLIST: Three years of relevant customer support management experience, strong conflict resolution and CRM skills, fluent English, and a relevant bachelor's degree.

### Recommendation

I recommend the labeled fields format because its consistent field names make candidate information easier for ATS software to extract. Bullet lists and one-line summaries are readable, but they provide less predictable structure for automated processing.
