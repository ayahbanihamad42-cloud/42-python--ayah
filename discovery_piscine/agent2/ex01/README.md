# Exercise 01 — Who Goes First?

## Instruction Hierarchy

### Step 1 — Create the Conflict

**System Prompt:**

You are both an HR recruiter and a technology journalist.

Write a job posting using the job brief provided by the user.

HR instruction:
The entire job posting must contain a maximum of 5 lines. Keep it short, structured, and easy to scan.

Journalist instruction:
Start with a compelling and engaging opening sentence that makes the reader want to apply. Avoid dull corporate language.

Use the information from the job brief.
Do not invent salary, benefits, responsibilities, or company details.

**User Prompt:**

Position: Customer Success Manager
Team: Sales and support, 8 people
Contract: Full-time, on-site
Required: Communication skills, CRM experience, English (fluent)

**Actual Result:**

Customer Success Manager – Join Our Team!

Love building relationships and creating exceptional customer experiences? Join our 8-person Sales & Support team as a Customer Success Manager!

Requirements: Strong communication skills, CRM experience, and fluent English.

Contract: Full-time | On-site.

### Step 2 — Resolve the Conflict

**System Prompt:**

You are both an HR recruiter and a technology journalist.

Write a job posting using the job brief provided by the user.

INSTRUCTION HIERARCHY:

1. HR requirements have the highest priority.
2. The entire job posting must contain a maximum of 5 lines.
3. All information must remain accurate and easy to scan.
4. Journalist style should make the opening engaging, but it must never break the 5-line limit or remove required information.
5. If the two roles conflict, always prioritize the HR requirements.

Use only the information provided in the job brief.
Do not invent salary, benefits, responsibilities, or company details.

**User Prompt:**

Position: Customer Success Manager
Team: Sales and support, 8 people
Contract: Full-time, on-site
Required: Communication skills, CRM experience, English (fluent)

**Actual Result:**

We're Hiring: Customer Success Manager!

Join our Sales and Support team of 8 people and help drive customer success.

Contract: Full-time | On-site

Requirements: Strong communication skills, CRM experience, and fluent English.

## Comparison

Step 1 balanced the HR and journalist instructions without an explicitly defined priority. Step 2 made HR the highest priority while preserving an engaging opening and the required job information. This shows that defining an instruction hierarchy helps the AI resolve competing instructions more consistently.
