# Exercise 03 — Front Page

## Objective

The objective of this exercise was to generate two complete versions of the same news article using the Groq API:

1. A serious journalistic edition.
2. A satirical edition using a dry, deadpan tone.

Both versions cover the launch of Amman's first AI-powered public library in December 2026. The purpose was to explore how prompt instructions can change writing style while preserving the same underlying facts.

## Full Article Prompt

### System Prompt

```text
You are Maya Hassan, a journalist specializing in technology and artificial intelligence for The Digital Observer. You have five years of experience covering AI, emerging technologies, and their impact on everyday life. Your writing style is analytical, clear, engaging, informative, and objective. You prioritize accuracy, clarity, and balanced reporting, making complex technological developments accessible to a broad audience. You must preserve the facts provided by the user and never present invented information as verified fact.
```

### User Prompt — Serious Edition

```text
Here is the event you must cover:

In December 2026, Amman announced the launch of its first AI-powered public library in the city center. The library uses an artificial intelligence assistant to help visitors find books, recommend reading materials, and answer educational questions. The project aims to make learning more accessible to students and young people. During its opening week, visitors explored the new technology and shared their experiences.

Write a complete journalistic article about this event.

The article must include:
- A punchy, specific headline.
- An introduction of 2 to 3 sentences explaining the launch and its significance.
- A body of 3 to 4 short, informative paragraphs covering the library's AI features, educational purpose, and opening-week visitor experience.
- A closing quote from a person involved in or visiting the library, introduced naturally.

Maintain a serious, analytical, informative, and objective journalistic tone. Keep the article coherent and avoid repeating the same information. Do not invent statistics, dates, names, or factual claims. The closing quote must be clearly identified as an illustrative fictional quote, not a real verified statement.

Return only the article text, with the headline first, followed by the introduction, body paragraphs, and closing quote. Do not include explanations or notes about your writing process.
```

### User Prompt — Satirical Edition

```text
Here is the same event. Rewrite it as dry, deadpan satire:

In December 2026, Amman announced the launch of its first AI-powered public library in the city center. The library uses an artificial intelligence assistant to help visitors find books, recommend reading materials, and answer educational questions. The project aims to make learning more accessible to students and young people. During its opening week, visitors explored the new technology and shared their experiences.

Write a complete journalistic article about this exact event in a dry, deadpan satirical tone.

The article must include:
- A punchy, satirical headline.
- An introduction of 2 to 3 sentences using restrained irony.
- A body of 3 to 4 short paragraphs retelling the same facts with subtle absurdist detachment.
- A closing quote from a person involved in or visiting the library, introduced naturally and framed with dry irony.

Keep exactly the same underlying facts as the serious version. The satire must come from the language, tone, and framing only. Do not invent additional events, statistics, names, or factual claims. The closing quote must be clearly identified as an illustrative fictional quote, not a real verified statement.

Maintain the structure of a complete news article. Avoid exaggerated comedy, jokes that change the facts, and repeated information. Return only the article text, with the headline first, followed by the introduction, body paragraphs, and closing quote. Do not include explanations or notes about your writing process.
```

## Results and Comparison

The Python script successfully generated both article editions and injected their content into `index.html`.

### Serious Edition

The serious prompt instructed the model to use an analytical, informative, and objective journalistic style. It requested a clear headline, a short introduction, several informative paragraphs, and a closing illustrative quote.

### Satirical Edition

The satirical prompt used the same event description and article structure but instructed the model to use dry, deadpan satire and restrained irony.

### What Changed?

The main difference between the two prompts was the requested tone and framing. The serious version focused on presenting the event as informative news, while the satirical version was instructed to approach the same facts with subtle irony.

The prompts explicitly required both versions to preserve the same underlying facts and avoid inventing additional events or statistics.

## Prompt Engineering Lessons

1. **Separate role and task:** The system prompt defines the journalist's identity and writing principles, while the user prompt defines the specific article and its requirements.
2. **Be specific about structure:** Defining the headline, introduction, body, and closing quote helps produce a more organized article.
3. **Control style without changing facts:** Changing tone instructions while keeping the event description identical makes it easier to compare different writing styles.

## Model Configuration Note

The original model specified in the provided template was `llama-3.3-70b-versatile`. It returned an HTTP 404 model-not-found error.

The configuration was updated to:

```python
GROQ_MODEL = "openai/gpt-oss-120b"
```

The `.env` loading path was also adjusted to locate the API key in the project root directory. The original API request structure and article-generation workflow were preserved.

## Output

The script generated `index.html`, displaying the serious and satirical editions side by side.

The exercise demonstrated how carefully designed prompts can produce different writing styles from the same source information.
