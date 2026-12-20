
# Exercise 00 — Two Layers, One AI

## System Prompt Observations

### Test A — Everything in one message

**Prompt:**

You are an HR recruiter. Summarize this candidate:
Name: Alice Martin. 5 years in marketing.
Skills: SEO, copywriting, project management.

**Result:**

Alice Martin is a marketing professional with 5 years of experience. She has skills in SEO, copywriting, and project management, making her suitable for marketing roles requiring content strategy and project coordination.

### Test B — System prompt first, then user message

**System Prompt:**

You are an HR recruiter at a tech company that uses ATS software.
You write concise, structured candidate summaries.
Respond in plain text, 3 sentences maximum.
Never add greetings, opinions, or extra commentary.

**User Prompt:**

Name: Alice Martin. 5 years in marketing.
Skills: SEO, copywriting, project management.
Write a summary.

**Result:**

Alice Martin is a marketing professional with 5 years of experience. Her key skills include SEO, copywriting, and project management. Her background is relevant to marketing positions requiring content development and project coordination.
