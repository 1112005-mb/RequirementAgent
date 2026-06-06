# Live Demo Script

Use this during the Innovate Now assessment to keep the walkthrough crisp.

## 1. Show Cursor Setup

- Open `.cursor/rules/requirement-agent.mdc`.
- Explain that the rules enforce the three-agent separation, MCP-style research boundary, role-specific summaries, graceful failure handling, and Google Drive/local report saving.

## 2. Show Agent Files

- `agents/research_agent.py`: profiles the company from website evidence.
- `tools/mcp_web_tool.py`: simulates an MCP research tool by returning structured website data.
- `agents/requirement_agent.py`: creates the requirements document.
- `agents/summary_agent.py`: creates Sales and Technical summaries.
- `streamlit_app.py`: orchestrates the workflow and saves the output.

## 3. Run The App

```powershell
pip install -r requirements.txt
ollama pull llama3.2
streamlit run streamlit_app.py
```

Suggested demo input:

- Company Name: `Xero`
- Company Website URL: `https://www.xero.com/nz/`
- Customer Request: `Build a dashboard for managing customer accounts, invoices, and sales follow-ups.`

## 4. Explain The Flow

1. User enters company name, website URL, and customer ask.
2. Research Agent calls the MCP-style web tool.
3. Requirement Agent uses Ollama, when enabled, to generate a structured document.
4. Summary Agent uses Ollama, when enabled, to create two different stakeholder summaries.
5. App saves the combined output to `reports/` or a Google Drive synced folder.

## 5. Validation Talking Points

- Empty input fields show a validation error.
- Invalid URLs do not crash the app; the research status becomes `failed`.
- Sales summary includes company nature, business domain, company size, and ask.
- Technical summary includes business context, requirement breakdown, and expected deliverables.
- Generated report can be opened from the configured output folder.
