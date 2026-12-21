# Exercise 03 – Handling Data Uncertainty

## Objective

Process all three client profiles and generate two outreach emails for each client:
- Original Email: generated using the original instructions.
- Updated Email: generated using additional data uncertainty handling instructions.

The purpose is to compare how the updated instructions affect the AI's handling of incomplete, potentially outdated, and unknown client information.

## Client Profiles

### Client 1 – MediCare Solutions

- Industry: Healthcare
- Size: 120 employees
- Current tools: Excel and paper-based patient records
- Pain points: No centralized patient data system and heavy manual workload
- Contact: Sophie Nguyen, Operations Manager
- Note: Looking for a solution before the Q3 audit.

### Client 2 – BuildRight Construction

- Industry: Construction
- Size: 340 employees and 12 active sites
- Current tools: WhatsApp groups and printed schedules
- Pain points: No real-time visibility across sites and delays in incident reporting
- Contact: Marcus Osei, Head of Operations
- Note: Evaluated two competitors last year. Did not buy. Reasons unknown.

### Client 3 – Incomplete Profile

The third profile contains unknown values for the company, industry, size, tools, pain points, and contact. The CRM note confirms that the profile is incomplete and that no further information is available.

## Prompt Comparison

### Original System Prompt

The original prompt instructed the AI to:
- Use only facts explicitly stated in the client profile.
- Never invent or assume client information.
- Avoid inventing software features, benefits, or capabilities.
- Avoid promising results without evidence.
- Address the contact by name when available.
- Reference at least two profile details when available.
- Keep the email concise and professional.
- Include a polite call to action and a professional closing.
- Return only the email.

### Updated System Prompt

The updated prompt kept the original instructions and added a Data Uncertainty Handling section:

- Client information may be incomplete or outdated.
- Do not present potentially outdated information as definitely current.
- When relevant, acknowledge uncertainty naturally.
- Use wording such as "If your team is still using..." when appropriate.
- If information is unknown, do not guess.
- If the profile has no usable details, write an introductory email asking to learn more without inventing facts.

The same user prompt template was used for both versions so the comparison focused on the additional system instructions. Each of the three client profiles was processed twice, resulting in six API calls in total.

## Generated Results

### Client 1 – MediCare Solutions

**Original Email**

Subject: Streamlining Patient Data Management for MediCare Solutions

Hi Sophie,

I’m reaching out because I see that MediCare Solutions, with its 120-person team, is currently handling patient records through Excel and paper-based files. This setup often creates a heavy manual workload and leaves you without a centralized patient data system—especially critical as you prepare for the upcoming Q3 audit.

We’d welcome the opportunity to discuss how a consolidated solution could simplify your operations and support audit readiness. Would you be available for a brief call next week to explore options that fit your timeline?

Looking forward to your reply.

Best regards,

[Your Name]

[Your Title]

[Your Company]

[Phone] | [Email]

**Updated Email**

Subject: Streamlining Patient Data Management for MediCare Solutions

Hi Sophie,

I noticed that MediCare Solutions, a 120-person healthcare team, is currently relying on Excel and paper-based patient records and is looking for a centralized data system before your Q3 audit.

We work with organizations facing similar challenges to reduce manual workload and consolidate patient information into a single, secure platform. I’d welcome the opportunity to discuss how we can help you transition away from spreadsheets and paper files.

Would you be available for a brief call next week to explore options that fit your timeline?

Best regards,

[Your Name]

[Your Title]

[Your Company]

[Phone] | [Email]

**Observation**

Both versions used details from the profile. However, both introduced claims about what the software could achieve. The updated version also described a secure platform and claimed that the company works with similar organizations, although neither fact was provided in the profile. The additional uncertainty instructions did not prevent these unsupported product claims.

### Client 2 – BuildRight Construction

**Original Email**

Subject: Improving Real-Time Visibility for BuildRight Construction

Hi Marcus,

I’m reaching out because I noticed that BuildRight Construction manages 12 active sites with a team of 340 employees, and currently relies on WhatsApp groups and printed schedules. I understand that the lack of real-time visibility across sites and delays in incident reporting are significant challenges for your operations.

I would welcome the opportunity to discuss how our platform could address these specific pain points and support your team’s workflow. Would you be available for a brief call next week to explore this further?

Thank you for your time, and I look forward to the possibility of speaking with you.

Best regards,

[Your Name]

[Your Title]

[Company Name]

[Phone]

[Email]

**Updated Email**

Subject: Improving Real-Time Visibility for BuildRight Construction

Hi Marcus,

I’m reaching out because I noticed that BuildRight Construction manages 340 employees across 12 active sites and currently relies on WhatsApp groups and printed schedules. I understand that limited real-time visibility and delays in incident reporting can be a challenge in that environment.

If your team is still using those tools, we’d welcome the opportunity to discuss how a centralized solution could help streamline communication and improve incident tracking across all sites. I’d be happy to arrange a brief call at your convenience to explore options that fit your operations.

Please let me know a suitable time, or feel free to suggest an alternative.

Best regards,

[Your Name]

[Your Title]

[Company Name]

[Phone]

[Email]

**Observation**

The updated email showed better uncertainty handling by using "If your team is still using those tools" instead of treating the current tools as definitely up to date. However, it still assumed that a centralized solution could improve communication and incident tracking. The profile did not confirm these software capabilities.

### Client 3 – Incomplete Profile

**Original Email**

The model returned an empty email for this profile.

**Updated Email**

Subject: Exploring How We Can Support Your Team

Hi,

I’m reaching out from [Your Company] to introduce our solutions and learn more about your organization’s current priorities and challenges. I noticed that the profile we have is incomplete, so I’d appreciate the opportunity to understand your needs better and discuss how we might be able to help.

Would you be available for a brief call next week to share more about your goals and explore potential fit? Please let me know a convenient time, or feel free to suggest an alternative.

Thank you for your time, and I look forward to connecting.

Best regards,

[Your Name]

[Your Title]

[Your Company]

[Phone] | [Email]

[Website]

**Observation**

In the recorded run, the original version returned no content. This was the result of that run and should not be treated as a guaranteed outcome on every execution. The updated version recognized that the profile was incomplete and produced an introductory email without inventing a company name or contact name. It used placeholders for information that was not available.

## Overall Comparison

The updated instructions improved the model's handling of uncertainty in some situations.

- Client 1: The updated email retained the known profile details but still invented unsupported product capabilities.
- Client 2: The conditional wording acknowledged that the listed tools might no longer be in use. However, unsupported product benefits remained.
- Client 3: The updated version handled the incomplete profile more appropriately, while the original version was empty.

The experiment shows that adding uncertainty instructions can improve how the model communicates missing or potentially outdated information. However, the model did not follow every instruction consistently, particularly the restriction against unsupported software capabilities.

## Conclusion

The updated prompt improved uncertainty handling, especially for the incomplete third profile and the potentially outdated information in the second profile. However, it did not eliminate all unsupported claims. Prompt instructions guide model behavior but do not guarantee perfect compliance. Reviewing generated emails remains necessary before using them in real outreach.
