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

## Chosen Approach

Using a separate system prompt makes the AI follow predefined rules for its role, writing style, and output structure instead of deciding the format independently each time. This approach is more reliable when processing many candidate profiles because the same instructions are applied consistently while the user prompt provides only the candidate's information.
