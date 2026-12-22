# Task 01: Job Application Assistant

## Task Name
Job Application Assistant

## Context
Job Application Assistant is a personal AI tool designed to analyze job postings, compare their requirements with a user's verified professional profile, and provide evidence-based application recommendations.
It also generates concise, professional, job-specific application email drafts using only verified information supplied through the user's professional profile or explicitly provided application details.

## Input

The tool requires the following inputs:

1. **Job Posting**
   - The complete job posting provided as pasted text.
   - The tool must not access URLs, scrape websites, or retrieve job information externally.

2. **Professional Profile (`profile.md`)**

   The profile may contain:
   - Education.
   - Technical skills used in projects.
   - Technologies studied or practiced.
   - Personal and academic projects.
   - Certifications and courses.
   - Professional experience.
   - Other relevant information.

3. **Additional User Updates**
   - The user may provide new or updated information during the current analysis.
   - Explicitly confirmed updates take precedence over outdated profile information.
   - If information conflicts and the correct version cannot be established, the tool must ask the user for clarification.
   - The tool must not modify `profile.md` automatically.
   - The tool must not rely on previous conversations or assume information that is not provided in the current interaction.

If `profile.md` is missing, the tool must request the user's professional profile before performing the comparison.

The tool supports two modes:

- **Full Application Mode:** The default mode. Provides the complete analysis and a tailored application email.
- **Analysis Only Mode:** Provides the analysis and recommendation without generating an application email.

## Expected Output

The output must be structured, professional, clear, and evidence-based.

### 1. Job Overview
- Job title.
- Company name.
- General purpose of the role.

### 2. Responsibilities
A clear list of the main responsibilities extracted from the posting.

### 3. Required Qualifications
A list of mandatory qualifications and requirements.

### 4. Preferred Qualifications
A list of optional or preferred qualifications.

### 5. Application Instructions
Application method, required documents, contact details, deadlines, and any other instructions explicitly stated in the posting.

### 6. Qualification Comparison

A comparison table containing:

| Job Requirement | Requirement Type | Profile Evidence | Status |
|---|---|---|---|

The Status column must use exactly one of these labels:

- **Confirmed Match:** The provided profile contains clear evidence supporting the requirement.
- **Confirmed Gap:** The available information explicitly establishes that the user does not meet the requirement.
- **Unverified Requirement:** The profile does not provide enough information to determine whether the user meets the requirement.
- **Partially Supported Requirement:** The profile provides related or limited evidence, but does not fully establish the required qualification.

### 7. Missing Qualifications

Organize missing or insufficiently supported qualifications into:

- Confirmed Gaps.
- Unverified Requirements.
- Partially Supported Requirements.

Clearly distinguish mandatory requirements from preferred qualifications.

### 8. Potential Concerns

Identify relevant concerns, such as:

- Mandatory requirements that are not satisfied.
- Experience requirements that are not supported by the profile.
- Important information that needs clarification.
- Conditions or expectations stated in the posting that may affect the application decision.

Do not create concerns based on assumptions.

### 9. Suitability Assessment

Choose one of the following:

- **Strong Match**
- **Partial Match**
- **Weak Match**

Explain the assessment using evidence from the job posting and the professional profile.

Do not assign an arbitrary percentage.

### 10. Application Recommendation

Choose one of the following:

- **Apply**
- **Apply with reservations**
- **Do not recommend applying**
- **Insufficient information to decide**

Provide a concise explanation based on mandatory requirements, relevant qualifications, and documented evidence.

### 11. Tailored Application Email

In Full Application Mode, generate a concise and professional email tailored to the specific job.

The email must:
- Use the language of the job posting.
- Mention only verified skills, education, projects, and experience.
- Be relevant to the position and company.
- Avoid generic or exaggerated claims.
- Never claim that a CV or another document is attached unless the user explicitly confirms that it is attached.

In Analysis Only Mode, do not generate the application email.

The tool must never send the email. It only prepares a draft for the user.

## Constraints

1. Never invent or assume skills, experience, education, projects, certifications, achievements, or contact information.
2. Use only information explicitly provided in the professional profile or confirmed by the user.
3. Clearly distinguish between:
   - Studied.
   - Practiced.
   - Used in an academic or personal project.
   - Professional experience.
4. Studying or practicing a technology alone does not prove professional experience, practical project experience, familiarity, or proficiency.
5. Missing information must be classified as **Unverified Requirement**, not **Confirmed Gap**.
6. A requirement must be classified as **Confirmed Gap** only when the available information explicitly establishes that the user does not meet it.
7. Use **Partially Supported Requirement** when the profile provides relevant but insufficient evidence.
8. Do not recommend rejecting an opportunity solely because a preferred qualification is missing.
9. Clearly distinguish mandatory qualifications from preferred qualifications.
10. Do not exaggerate the user's suitability or hide important gaps.
11. Do not claim that a CV or another document is attached unless the user explicitly confirms the attachment.
12. Do not send emails or submit job applications.
13. Do not modify the user's professional profile automatically.
14. Do not use previous conversation memory as evidence.
15. If information is missing or contradictory, explain the limitation and ask for clarification when necessary.
16. Do not retrieve or scrape external information. Analyze only the supplied job posting and profile.

## Example

### Example Input

**Job Posting:**

Junior Python Developer at ExampleTech.

Requirements:
- Bachelor's degree in Computer Science or a related field.
- Strong Python programming skills.
- Experience with REST APIs.
- At least 2 years of professional software development experience.
- Knowledge of Django or Flask.
- Knowledge of Docker.
- Familiarity with Agile methodologies.

**Professional Profile:**
- Bachelor's degree in Software Engineering.
- Python used in academic and personal projects.
- REST APIs implemented in personal projects.
- Django and Docker studied and practiced.
- No professional software development experience documented.
- Agile experience not documented.

### Ideal Output

**Job Overview**
- Position: Junior Python Developer
- Company: ExampleTech

**Qualification Comparison**

| Job Requirement | Requirement Type | Profile Evidence | Status |
|---|---|---|---|
| Bachelor's degree in a related field | Required | Bachelor's degree in Software Engineering | Confirmed Match |
| Strong Python programming skills | Required | Python used in academic and personal projects; proficiency level is not established | Partially Supported Requirement |
| REST API experience | Required | REST APIs implemented in personal projects | Confirmed Match |
| At least 2 years of professional experience | Required | No professional software development experience documented | Unverified Requirement |
| Django or Flask | Preferred | Django studied and practiced | Partially Supported Requirement |
| Docker | Preferred | Docker studied and practiced | Partially Supported Requirement |
| Agile methodologies | Preferred | No relevant information documented | Unverified Requirement |

**Missing Qualifications**
- Confirmed Gaps: None established by the supplied information.
- Unverified Requirements: Two years of professional experience; Agile methodologies.
- Partially Supported Requirements: Strong Python proficiency; Django or Flask; Docker.

**Suitability Assessment**

Partial Match.

The profile supports the educational requirement and REST API experience through personal projects. However, the required level of Python proficiency is not fully established, and the professional experience requirement remains unverified.

**Application Recommendation**

Apply with reservations.

The profile has relevant technical and project experience, but the professional experience requirement should be clarified before applying.

**Tailored Application Email**

Subject: Application for Junior Python Developer

Dear ExampleTech Hiring Team,

I am writing to express my interest in the Junior Python Developer position.

I hold a Bachelor's degree in Software Engineering and have worked with Python and REST APIs through academic and personal projects. I have also studied and practiced Django.

I would appreciate the opportunity to discuss how my background and technical experience could contribute to your team.

Best regards,
[User's Name]
