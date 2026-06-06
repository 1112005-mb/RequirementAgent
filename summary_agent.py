from tools.ollama_client import ollama_generate


def _fallback_sales_summary(research_data, customer_request):
    return f"""
SALES STAKEHOLDER SUMMARY

Company: {research_data['company_name']}
Nature of Company: {research_data['research'].get('description') or research_data['research'].get('title') or 'Not explicit from public website.'}
Business Domain: {research_data['business_domain']}
Company Size: {research_data['company_size']}

Explicit Customer Ask: {customer_request}

Sales Angle:
This is a qualified requirement-gathering opportunity. Confirm budget, implementation timeline,
decision makers, and whether the requested solution must integrate with existing tools.
""".strip()


def _fallback_technical_summary(research_data, customer_request):
    return f"""
TECHNICAL STAKEHOLDER SUMMARY

Company: {research_data['company_name']}
Nature of Business: {research_data['business_domain']}
Client Requirement: {customer_request}

Technical Breakdown:
- Build a localhost-demoable web workflow with separate research, requirement, and summary agents
- Use an MCP-style research tool to collect website evidence and pass structured data to downstream agents
- Generate a requirements document with functional, data, integration, security, and success-criteria sections
- Save the final document to a local reports folder or a configured Google Drive-synced folder
- Produce separate summaries for Sales and Technical stakeholders from the same researched context

Expected Engineering Deliverables:
- Agent orchestration entry point
- Website research connector/tool
- Structured document generator
- Stakeholder summary generator
- Validation cases for successful research, failed URL handling, and empty customer ask handling
""".strip()


def _sales_prompt(research_data, customer_request):
    research = research_data["research"]
    return f"""
You are the Summary Agent. Create a concise Salesperson summary.

Must include:
- nature of the company
- business domain
- company size
- explicit customer ask/request
- sales qualification angle

Company: {research_data['company_name']}
Website Summary: {research.get('description') or research.get('title') or 'Not available'}
Business Domain: {research_data['business_domain']}
Company Size: {research_data['company_size']}
Customer Ask: {customer_request}
""".strip()


def _technical_prompt(research_data, customer_request):
    research = research_data["research"]
    return f"""
You are the Summary Agent. Create a detailed Technical Person summary.

Must include:
- nature of the business
- specific client requirements
- technical breakdown around expectations
- integrations/data/security/testing/deployment considerations

Company: {research_data['company_name']}
Website Summary: {research.get('description') or research.get('title') or 'Not available'}
Business Domain: {research_data['business_domain']}
Company Size: {research_data['company_size']}
Customer Ask: {customer_request}
""".strip()


def sales_summary(research_data, customer_request, use_llm=False, model="llama3.2"):
    if not use_llm:
        return _fallback_sales_summary(research_data, customer_request)

    try:
        output = ollama_generate(_sales_prompt(research_data, customer_request), model=model)
        return output or _fallback_sales_summary(research_data, customer_request)
    except Exception as error:
        return (
            f"{_fallback_sales_summary(research_data, customer_request)}\n\n"
            f"LLM Status: Ollama sales summary failed, deterministic fallback used.\nError: {error}"
        )


def technical_summary(research_data, customer_request, use_llm=False, model="llama3.2"):
    if not use_llm:
        return _fallback_technical_summary(research_data, customer_request)

    try:
        output = ollama_generate(_technical_prompt(research_data, customer_request), model=model)
        return output or _fallback_technical_summary(research_data, customer_request)
    except Exception as error:
        return (
            f"{_fallback_technical_summary(research_data, customer_request)}\n\n"
            f"LLM Status: Ollama technical summary failed, deterministic fallback used.\nError: {error}"
        )
