# Requirement Gathering Agentic System

This project is a localhost Streamlit demo for the Innovate Now technical assessment. It implements a three-agent workflow that researches a company website, generates a structured requirements document, and produces separate summaries for Sales and Technical stakeholders.

## Agent Workflow

1. Research Agent
   - Input: company name and website URL.
   - Tool: `tools/mcp_web_tool.py`, an MCP-style web research connector.
   - Output: business domain, estimated company size, website evidence, and structured page data.

2. Requirement Agent
   - Input: research profile and explicit customer request.
   - Output: a structured requirement gathering document with business context, functional requirements, technical requirements, non-functional requirements, and success criteria.

3. Summary Agent
   - Input: same researched context and customer request.
   - Output: two role-tailored summaries:
     - Salesperson: nature of company, domain, size, and explicit ask.
     - Technical person: business context, client requirements, and technical implementation expectations.

## MCP Tooling Explanation

`tools/mcp_web_tool.py` simulates the connected MCP tool used by the Research Agent. In a production Cursor setup this can be replaced by a real MCP web-search, browser, or scraping server. For the assessment demo, the tool makes an HTTP request, parses the page with BeautifulSoup, removes scripts/styles, and returns structured evidence:

- URL
- page title
- meta description
- headings
- useful links
- body text sample
- success or failure status

This gives downstream agents structured context instead of unprocessed website text.

## Run Locally

```powershell
pip install -r requirements.txt
streamlit run streamlit_app.py
```

## Optional Ollama LLM Setup

The app can run as an AI/LLM-based project using a local Ollama model.

Install Ollama, then run:

```powershell
ollama pull llama3.2
ollama serve
```

In the Streamlit app:

- Keep "Use Ollama LLM" enabled.
- Use model name `llama3.2`, or enter another local Ollama model you have pulled.

When Ollama is enabled, the Requirement Agent and Summary Agent call the local LLM. If Ollama is not running or the model is unavailable, the app falls back to deterministic generation so the live demo does not crash.

Open the Streamlit localhost URL and enter:

- Company Name: `Xero`
- Company Website URL: `https://www.xero.com/nz/`
- Customer Request: `Build a dashboard for managing customer accounts, invoices, and sales follow-ups.`

## Google Drive Saving

The app saves generated documents to `reports/` by default. To save into Google Drive during the demo, enter a local Google Drive synced folder path in the "Google Drive Folder Path" field, for example:

```text
C:/Users/<you>/Google Drive/Requirement Reports
```

This satisfies the Google Drive save requirement without needing API credentials during the live interview. If API-based upload is required later, the save function in `streamlit_app.py` is the integration point.

## Cursor Configuration And Prompting

Recommended Cursor setup for the interview:

- Add the project folder as context.
- Show `.cursor/rules/requirement-agent.mdc`.
- Explain that the rule file keeps the three agents separated by responsibility.
- Explain that external research must go through the MCP-style tool.
- Explain that stakeholder summaries must be role-specific and must not reuse the same text.

Prompt strategy used in this implementation:

- Research prompt logic: identify company nature, domain, size signals, and website evidence.
- Requirement prompt logic: convert the customer ask into functional, data, integration, technical, and success criteria.
- Summary prompt logic: tailor the same facts differently for Sales and Technical audiences.

## Validation Checklist

Use these cases before the live interview:

- Valid website URL generates a research profile and requirements document.
- Invalid URL still returns a graceful failure status and does not crash the app.
- Empty fields show a validation error.
- Sales summary includes company nature, domain, size, and customer ask.
- Technical summary includes business context, requirements, and technical expectations.
- Report is saved under `reports/` or the configured Google Drive folder.

## Files To Discuss In Interview

- `streamlit_app.py`: orchestration, UI, validation, and report saving.
- `agents/research_agent.py`: company profiling and evidence extraction.
- `agents/requirement_agent.py`: structured requirement document generation.
- `agents/summary_agent.py`: stakeholder-specific summaries.
- `tools/mcp_web_tool.py`: MCP-style connected research tool.
- `tools/ollama_client.py`: local Ollama LLM connector.
