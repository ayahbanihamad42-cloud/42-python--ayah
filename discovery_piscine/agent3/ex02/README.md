# Exercise 02 – Python and Groq API

## Objective

Connect a Python outreach script to the Groq API and generate a professional sales email using a client profile and prompt instructions.

Unlike the previous exercises, this exercise uses Python to automate the process instead of manually sending prompts through a chat interface.

## Project Files

- `outreach.py`: Main Python script responsible for loading the client data, calling the API, and generating the HTML page.
- `clients.txt`: Contains the client profiles used as input.
- `style.css`: Provides the styling for the generated email page.
- `README.md`: Documents the exercise and its implementation.
- `SKILLS.md`: Describes the main lessons learned.

The API key is stored in a local `.env` file and is not included in the exercise files.

## Implementation

### 1. Loading the Environment

The script loads the environment variables and retrieves the Groq API key.

The `.env` file is located in the parent `discovery_piscine` directory. The script checks the relevant directories to locate it.

### 2. Reading Client Data

The script reads the client profiles from `clients.txt`.

For Exercise 02, only the first client profile is processed.

### 3. Preparing the Prompts

The script uses two prompts:

- **System Prompt:** Defines the sales representative's role and the rules for writing accurate, professional emails.
- **User Prompt:** Supplies the client profile and asks the model to generate an outreach email using the available information.

The instructions emphasize using confirmed client facts and avoiding invented product features, benefits, or results.

### 4. Calling the Groq API

The `call_ai()` function sends the prompts to the Groq chat completions endpoint.

It:
- Retrieves the API key.
- Builds the JSON request payload.
- Sends the request using Python's `urllib`.
- Reads the generated message content.
- Handles common HTTP and connection errors.

The model used in this implementation is `openai/gpt-oss-120b`.

### 5. Generating the HTML Output

After receiving the email, the script passes the result to `generate_html()`.

The function creates an HTML page containing the generated email. The page uses `style.css` for its presentation and can be opened in a browser.

## Result

The script successfully processed the first client profile and generated an outreach email for MediCare Solutions.

The generated email referenced:
- MediCare Solutions.
- Its 120 employees.
- Its use of Excel and paper-based patient records.
- Its upcoming Q3 audit.

The email also included a professional greeting, a call to action, and a closing.

## Observation

During an earlier run, the generated email content was empty even though the API request completed. A later run returned a valid response and generated the email correctly.

The diagnostic check in the successful run showed a normal stop finish reason and non-empty message content. The exact cause of the earlier empty response was not established.

The generated email also included a suggested benefit of a more unified approach. Since the client profile did not provide verified information about the software's capabilities, this statement should be reviewed before using the email.

## Conclusion

This exercise demonstrates how Python can connect to an AI API and automate the generation of personalized outreach emails.

It also shows the importance of checking API responses and reviewing generated content. A successful API request does not automatically guarantee that the generated email is complete or that every claim is supported by the client profile.
