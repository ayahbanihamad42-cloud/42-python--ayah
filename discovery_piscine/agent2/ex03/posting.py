"""
posting.py
----------
Base script for Agentic 2x0 - Two Minds, One Voice

This script:
  1. Loads your API key from the .env file
  2. Reads job briefs from jobs.txt
  3. Sends each brief to the AI with your combined prompts
  4. Injects the results into index.html as job postings

Unlike profile.py from the previous project, this script has THREE sections
to fill in: a system prompt, a style reference, and a user prompt.

Your only task: fill in those three sections below.
Do not modify anything else unless you know what you are doing.

Usage:
    python3 posting.py
"""

import os
import re
import sys
import html
import json
import urllib.request
import urllib.error


# ============================================================
# Configuration
# ============================================================

GROQ_URL   = "https://api.groq.com/openai/v1/chat/completions"
GROQ_MODEL = "openai/gpt-oss-120b"
TEMPERATURE    = 0.5   # Balanced: consistent structure, some creative flexibility
MAX_TOKENS     = 1600

SCRIPT_DIR            = os.path.dirname(os.path.abspath(__file__))
HTML_OUTPUT_FILE      = os.path.join(SCRIPT_DIR, "index.html")
HTML_JOBS_PLACEHOLDER = "<!-- JOB_POSTINGS -->"
JOBS_FILE             = os.path.join(SCRIPT_DIR, "jobs.txt")
JOB_SEPARATOR         = "---"

HTML_TEMPLATE = """\
<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Job Postings</title>
    <link rel="stylesheet" href="style.css">
</head>
<body>

    <header class="site-header">
        <div class="header-inner">
            <p class="publication-label">Communications</p>
            <h1 class="publication-name">We're Hiring</h1>
            <p class="publication-tagline">Come build something worth building.</p>
        </div>
    </header>

    <main class="container">
        <div class="postings-list">
            <!-- JOB_POSTINGS -->
        </div>
    </main>

    <footer class="site-footer">
        <p>Agentic 2x0 &mdash; Two Minds, One Voice &mdash; Discovery Piscine AI</p>
    </footer>

</body>
</html>
"""


# ============================================================
# Load .env
# ============================================================

def load_env() -> None:
    """Load key=value pairs from .env into os.environ."""
    script_dir = os.path.dirname(os.path.abspath(__file__))
    parent_dir = os.path.dirname(script_dir)
    discovery_dir = os.path.dirname(parent_dir)
    candidates = [
        os.path.join(script_dir, ".env"),
        os.path.join(parent_dir, ".env"),
        os.path.join(discovery_dir, ".env"),

    ]

    filepath = None
    for candidate in candidates:
        if os.path.exists(candidate):
            filepath = candidate
            break

    if filepath is None:
        print()
        print("  [ERROR] .env file not found.")
        print()
        print("  Create a file named '.env' in one of these folders:")
        print(f"    - {script_dir}/")
        print(f"    - {parent_dir}/")
        print()
        print("  Add this line inside it:")
        print()
        print("         GROQ_API_KEY=your_key_here")
        print()
        print("  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        for line_number, line in enumerate(f, start=1):
            line = line.strip()
            if not line or line.startswith("#"):
                continue
            if "=" not in line:
                print(f"  [WARNING] .env line {line_number} is not valid. Skipping.")
                continue
            key, value = line.split("=", 1)
            os.environ[key.strip()] = value.strip()


# ============================================================
# Validate API key
# ============================================================

def get_api_key() -> str:
    """Read and validate the Groq API key."""
    key = os.environ.get("GROQ_API_KEY", "").strip()

    if not key or key == "your_key_here":
        print()
        print("  [ERROR] GROQ_API_KEY is missing or still set to the placeholder.")
        print("  Open .env and set your real key.")
        print("  Get a free key at: https://console.groq.com")
        print("  Need help? Ask a member of the organisation.")
        print()
        sys.exit(1)

    return key


# ============================================================
# Groq API call
# ============================================================

def call_ai(system_prompt: str, user_prompt: str) -> str:
    """
    Send a system prompt and a user prompt to the AI via Groq.

    Note: temperature is set to 0.5 here — a balance between
    the creativity needed for engaging copy (higher temp)
    and the consistency needed for structured output (lower temp).
    """
    api_key = get_api_key()

    payload = json.dumps({
        "model":    GROQ_MODEL,
        "messages": [
            {"role": "system", "content": system_prompt.strip()},
            {"role": "user",   "content": user_prompt.strip()},
        ],
        "temperature": TEMPERATURE,
        "max_tokens":  MAX_TOKENS,
    }).encode("utf-8")

    req = urllib.request.Request(
        GROQ_URL,
        data=payload,
        headers={
            "Authorization": f"Bearer {api_key}",
            "Content-Type":  "application/json",
            "User-Agent":    "python-urllib/3",
        },
    )

    print()
    print("  Sending your prompt to the AI...")

    try:
        with urllib.request.urlopen(req, timeout=30) as resp:
            data    = json.loads(resp.read().decode("utf-8"))
            content = data["choices"][0]["message"]["content"].strip()
    except urllib.error.HTTPError as e:
        status = e.code
        body   = e.read().decode("utf-8")

        if status == 401:
            print()
            print("  [ERROR] Authentication failed (HTTP 401).")
            print("  Your API key is invalid or has been revoked.")
            print("  Go to https://console.groq.com and check your key.")
            print()
        elif status == 429:
            print()
            print("  [ERROR] Too many requests too quickly (HTTP 429).")
            print("  Wait 60 seconds and try again.")
            print()
        else:
            print()
            print(f"  [ERROR] Unexpected API response (HTTP {status}).")
            print(f"  Details: {body}")
            print()
            print("  If this keeps happening, ask a member of the organisation for help.")
            print()
        sys.exit(1)
    except OSError:
        print()
        print("  [ERROR] Could not connect to api.groq.com.")
        print("  Check your internet connection and try again.")
        print()
        sys.exit(1)

    print("  Response received.")
    print()

    return content


# ============================================================
# Read job briefs from file
# ============================================================

def load_jobs(filepath: str = JOBS_FILE) -> list:
    """
    Read job briefs from a text file.
    Briefs are separated by '---' on its own line.
    Returns a list of brief strings.
    """
    if not os.path.exists(filepath):
        print()
        print(f"  [ERROR] '{filepath}' not found.")
        print(f"  Make sure '{filepath}' is in the same folder as posting.py.")
        print(f"  If you need help, ask a member of the organisation.")
        print()
        sys.exit(1)

    with open(filepath, "r", encoding="utf-8") as f:
        content = f.read()

    # Split only on '---' that stands alone on its own line; ignore comment lines
    raw_chunks = re.split(r'^---$', content, flags=re.MULTILINE)
    jobs = []
    for chunk in raw_chunks:
        clean_lines = [l for l in chunk.split('\n') if not l.strip().startswith('#')]
        clean = '\n'.join(clean_lines).strip()
        if clean:
            jobs.append(clean)

    if not jobs:
        print(f"  [ERROR] No job briefs found in '{filepath}'.")
        sys.exit(1)

    return jobs


# ============================================================
# Generate index.html
# ============================================================

def format_inline(text: str) -> str:
    """Escape HTML and convert basic inline Markdown."""
    text = html.escape(text, quote=True)
    text = re.sub(r"`([^`]+)`", r"<code>\1</code>", text)
    text = re.sub(r"\*\*(.+?)\*\*", r"<strong>\1</strong>", text)
    text = re.sub(r"(?<!\*)\*([^*]+)\*(?!\*)", r"<em>\1</em>", text)
    return text


def markdown_to_html(content: str) -> str:
    """Convert basic Markdown headings, paragraphs and lists."""
    output = []
    paragraph = []
    list_type = None

    def flush_paragraph():
        if paragraph:
            output.append("<p>" + " ".join(paragraph) + "</p>")
            paragraph.clear()

    def close_list():
        nonlocal list_type
        if list_type:
            output.append(f"</{list_type}>")
            list_type = None

    for raw_line in content.splitlines():
        line = raw_line.strip()

        if not line:
            flush_paragraph()
            close_list()
            continue

        heading = re.match(r"^(#{1,6})\s+(.+)$", line)
        if heading:
            flush_paragraph()
            close_list()
            level = len(heading.group(1))
            output.append(
                f"<h{level}>{format_inline(heading.group(2))}</h{level}>"
            )
            continue

        bullet = re.match(r"^[-*+]\s+(.+)$", line)
        numbered = re.match(r"^\d+[.)]\s+(.+)$", line)

        if bullet or numbered:
            flush_paragraph()
            required_type = "ul" if bullet else "ol"

            if list_type != required_type:
                close_list()
                output.append(f"<{required_type}>")
                list_type = required_type

            item = bullet.group(1) if bullet else numbered.group(1)
            output.append(f"<li>{format_inline(item)}</li>")
            continue

        close_list()
        paragraph.append(format_inline(line))

    flush_paragraph()
    close_list()
    return "\n".join(output)


def generate_html(postings: list, html_file: str = HTML_OUTPUT_FILE) -> None:
    """Generate the HTML page with formatted and escaped job postings."""
    html_postings = []

    for i, posting_content in enumerate(postings, start=1):
        formatted_content = markdown_to_html(posting_content)
        html_postings.append(
            f'        <div class="posting">\n'
            f'            <div class="posting-number">Position {i}</div>\n'
            f'            {formatted_content}\n'
            f'        </div>'
        )

    all_postings = "\n\n".join(html_postings)
    page = HTML_TEMPLATE.replace(HTML_JOBS_PLACEHOLDER, all_postings)

    with open(html_file, "w", encoding="utf-8") as f:
        f.write(page)

    print(f"  {len(postings)} posting(s) written to '{html_file}'.")
    print(f"  Open '{html_file}' in your browser to see the results.")
    print()


# ============================================================
# YOUR PROMPTS -- edit only this section
# ============================================================
#
# This script has THREE sections to fill in:
#
# SYSTEM_PROMPT      The rules the AI must follow: structure constraints
#                    from your HR SKILLS.md and your hierarchy instruction
#                    (which takes priority when style and structure conflict).
#
# STYLE_REFERENCE    Paste the most relevant part of your journalist
#                    SKILLS.md here — your bio, persona description, or
#                    the system prompt you used in the first project.
#                    This excerpt is added directly to the system prompt,
#                    giving the AI a concrete example to model from.
#
# USER_PROMPT_TEMPLATE  The actual request for each job brief.
#                    Like in the previous project, {job_brief} is replaced
#                    automatically with each brief at runtime.
#
# Reminder: temperature is 0.5 — balanced between style and structure.
#           You have 50 free API calls per day.
# ============================================================

SYSTEM_PROMPT = """
You are a professional communications specialist writing job postings for the same company.

For every job brief, produce TWO complete versions of the job posting:
1. English version.
2. Arabic version.

Both versions must communicate exactly the same information and preserve the same company voice.

Follow this structure in BOTH languages:
1. A compelling title that clearly names the position.
2. A company pitch of no more than two sentences.
3. A clearly organized requirements section, separating Required qualifications from Nice to have qualifications.
4. Relevant job details, including team, contract type, location, start date, and salary, only when provided in the brief.
5. A concise closing call to action.

Instruction hierarchy:
HR accuracy and factual information always have the highest priority.
Maya Hassan's journalistic style should improve engagement, clarity, and readability without changing the facts.
Never invent company details, benefits, qualifications, responsibilities, locations, salaries, or application instructions.
Do not omit important information from the job brief.
If information is missing, do not make assumptions.
Keep both language versions professional, clear, engaging, and concise.

Language requirements:
Write the complete English version first.
Then write the complete Arabic version.
Use natural, professional Arabic rather than literal or awkward translation.
Preserve job titles and technical terms accurately.
Keep the same structure, meaning, and level of detail in both versions.
Do not mix the two languages within either version, except for standard technical terms and proper names.
"""
STYLE_REFERENCE = """
Maya Hassan is a technology and artificial intelligence journalist at The Digital Observer with five years of experience covering AI, emerging technologies, and their impact on everyday life. She specializes in exploring complex technical developments and explaining them through accessible, engaging, and informative stories. Her work focuses on accuracy, objectivity, and helping readers understand how technology is shaping the world.

Her writing style is analytical, clear, engaging, informative, and objective.

Apply the same journalistic voice consistently in both English and Arabic. The Arabic version should sound natural and professionally written while preserving the clarity, accuracy, and engaging approach of the original style.
"""
USER_PROMPT_TEMPLATE = """
Create two complete versions of a professional and engaging job posting based only on the following job brief.

First, write the complete English version.
Second, write the complete Arabic version.

Clearly label the sections:
ENGLISH VERSION
النسخة العربية

Job brief:
{job_brief}

Both versions must follow the system instructions, preserve all facts and requirements, and communicate the same information. Do not add unsupported details.
"""
# ============================================================
# Run
# ============================================================

if __name__ == "__main__":
    load_env()

    jobs = load_jobs()
    print(f"\n  Found {len(jobs)} job brief(s) in '{JOBS_FILE}'.")

    # Build the full system prompt combining rules and style reference
    full_system_prompt = SYSTEM_PROMPT.strip() + "\n\nStyle reference:\n" + STYLE_REFERENCE.strip()

    # Exercise 03: process all job briefs
    postings = []

    for i, job_brief in enumerate(jobs, start=1):
        print(f"\n  Processing job {i}/{len(jobs)}...")
        user_prompt = USER_PROMPT_TEMPLATE.format(job_brief=job_brief)
        result = call_ai(full_system_prompt, user_prompt)
        postings.append(result)

    print()
    generate_html(postings)
