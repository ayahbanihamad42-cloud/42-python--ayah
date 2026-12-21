# Exercise 01 – Reading the Room

## Objective

Compare AI-generated outreach emails written with generic instructions and emails generated using real prospect information.

## Test A – No Data

### Prompt

You are a sales representative at a software company.
Write a short outreach email for a prospect
in the healthcare industry.

### Result

Subject: Helping Healthcare Organizations Improve Efficiency

Hi [Prospect's Name],

I hope you're doing well.

I'm reaching out to introduce [Company Name], a software solutions provider helping healthcare organizations streamline operations, improve efficiency, and enhance patient experiences through innovative technology.

I'd love to learn more about your organization's current challenges and explore how our solutions could support your goals.

Would you be available for a brief 15-minute call next week?

Looking forward to hearing from you.

Best regards,
[Your Name]
Sales Representative
[Company Name]

## Test B – With Real Data

### Prompt

You are a sales representative at a software company.
Here is the profile of a prospect:

Company: MediCare Solutions
Industry: Healthcare
Size: 120 employees
Current tools: Excel, paper-based patient records
Pain point: No centralized patient data system, heavy manual workload
Contact: Sophie Nguyen, Operations Manager
Note: Looking for a solution before their Q3 audit.

Write a short outreach email addressed to Sophie Nguyen.
Reference at least 2 specific details from her profile.
Do not invent any information that is not in the profile.

### Result

Dear Sophie,

I hope you're doing well.

I’m reaching out because I understand that MediCare Solutions currently relies on Excel and paper-based patient records, which can create a heavy manual workload and make centralized patient data management challenging.

Our software solution could help streamline your data management processes and reduce manual work, especially as you prepare for your upcoming Q3 audit.

Would you be available for a short conversation to explore how we could support MediCare Solutions?

Best regards,
Sales Representative

## Observation

Test A produced a generic email with placeholders and assumptions about the software company's capabilities. Test B used actual prospect details to create a more relevant and personalized message, although some claims about the software's capabilities still require supporting information.
## Reading the Room

### Step 1 – Understand What You Have

Company: MediCare Solutions
Industry: Healthcare
Company Size: 120 employees
Current Tools: Excel, Paper-Based Patient Records
Pain Points: No centralized patient data system, Heavy manual workload
Contact Name: Sophie Nguyen
Contact Position: Operations Manager
Inferred Business Need: A centralized patient data management system (based on the stated pain point).
Timeline: Before the Q3 audit
Upcoming Event: Q3 Audit

### Step 2 – Write a Targeted Email (Without System Prompt)

Hi Sophie,

I noticed that MediCare Solutions currently relies on Excel and paper-based patient records to manage patient information.
With 120 employees, handling data manually can create a significant workload.
Our software solution could help address your need for a centralized patient data system.
I'd love to discuss how we can support MediCare Solutions ahead of your Q3 audit.

Best regards,
[Your Name]

### Step 3 – Add the Constraint

#### System Prompt

You are a sales representative. You never invent client information.
You only use what is explicitly provided. If a field is missing,
acknowledge it naturally without making something up.

#### Result With System Prompt

Dear Sophie Nguyen,

I’m reaching out regarding MediCare Solutions and its current use of Excel and paper-based patient records.
I understand that managing patient data without a centralized system creates a heavy manual workload.
With your Q3 audit approaching, finding a suitable solution may be a priority.
Would you be open to discussing how we could help?

Best regards,
Sales Representative

### Comparison

Both emails used specific information from MediCare Solutions' profile, including its current tools and the upcoming Q3 audit.

The email generated with the System Prompt used the client's information directly and avoided adding details about the company's size or unsupported claims about the software. However, it still included the idea that finding a solution may be a priority, which is not explicitly stated as a confirmed priority in the profile.
