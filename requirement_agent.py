from datetime import datetime

from tools.ollama_client import ollama_generate


def _bullet_list(items):
    return "\n".join(f"- {item}" for item in items)


def _request_focus(customer_request):
    request = customer_request.lower()
    focus = []
    if "dashboard" in request:
        focus.extend(["Role-based dashboard views", "KPI cards and trend charts", "Filterable operational reports"])
    if "crm" in request or "customer" in request:
        focus.extend(["Customer profile management", "Deal or interaction tracking", "Customer search and segmentation"])
    if "integration" in request or "api" in request:
        focus.extend(["API integration layer", "Scheduled data synchronization", "Integration error monitoring"])
    if "report" in request:
        focus.extend(["Report builder", "Export to CSV/PDF", "Saved report templates"])

    if not focus:
        focus = [
            "Requirement discovery workshop",
            "Core workflow digitisation",
            "Role-based access and auditability",
        ]

    return list(dict.fromkeys(focus))


def _fallback_requirements(data, customer_request):
    research = data["research"]
    evidence = data.get("evidence") or ["No public evidence extracted."]
    functional_requirements = _request_focus(customer_request)
    created_on = datetime.now().strftime("%Y-%m-%d %H:%M")

    requirements = f"""
REQUIREMENT GATHERING DOCUMENT

Generated On: {created_on}
Company Name: {data['company_name']}
Website: {data['website']}
Research Status: {research.get('status', 'unknown')}

1. Business Profile
Nature of Company:
{research.get('description') or research.get('title') or 'Public website summary was not available.'}

Business Domain:
{data['business_domain']}

Estimated Company Size:
{data['company_size']}

Website Evidence Used:
{_bullet_list(evidence)}

2. Explicit Customer Ask
{customer_request}

3. Functional Requirements
{_bullet_list(functional_requirements)}
- User authentication and role-based permissions
- Admin configuration for users, roles, and master data
- Activity history for key business records

4. Data And Integration Requirements
- Capture core company, customer, user, and transaction entities relevant to the request
- Provide import/export support for onboarding and reporting
- Expose integration-ready API boundaries for future systems
- Maintain validation rules, audit logs, and backup-ready data storage

5. Technical Requirements
- Web application deployable on localhost for demo and cloud-ready for production
- Streamlit prototype layer for interview demonstration
- Modular three-agent design: Research Agent, Requirement Agent, Summary Agent
- MCP-style research tool used by Research Agent for connected website analysis
- Secure session handling, input validation, and environment-based configuration
- Responsive UI for business and technical stakeholders

6. Non-Functional Requirements
- Reliability: graceful handling when a website cannot be scraped
- Security: no hard-coded secrets; user and document access controlled externally
- Usability: summaries must be concise and role-specific
- Maintainability: agents and tools remain separated by responsibility

7. Success Criteria
- Company profile is researched from the provided website URL
- Requirement document is generated and saved locally or to a configured Google Drive folder
- Salesperson summary includes nature of company, domain, size, and explicit ask
- Technical summary includes business context, requirements, and implementation expectations
- Candidate can demonstrate Cursor rules, prompts, MCP tool flow, and validation steps
"""

    return requirements.strip()


def _requirements_prompt(data, customer_request):
    research = data["research"]
    evidence = "\n".join(f"- {item}" for item in data.get("evidence", []))
    return f"""
You are the Requirement Agent in a 3-agent requirement-gathering system.

Create a professional requirement gathering document for a New Zealand client.
Use only the provided research context and customer ask. Be specific, structured, and practical.
Keep the output concise enough for a live demo.

Company Name: {data['company_name']}
Website: {data['website']}
Business Domain: {data['business_domain']}
Estimated Company Size: {data['company_size']}
Research Status: {research.get('status', 'unknown')}
Website Description: {research.get('description') or research.get('title') or 'Not available'}
Website Evidence:
{evidence or '- No public evidence extracted'}

Explicit Customer Ask:
{customer_request}

Return exactly these sections:
1. Business Profile
2. Explicit Customer Ask
3. Functional Requirements
4. Data And Integration Requirements
5. Technical Requirements
6. Non-Functional Requirements
7. Success Criteria
8. Assumptions And Open Questions
""".strip()


def generate_requirements(data, customer_request, use_llm=False, model="llama3.2"):
    if not use_llm:
        return _fallback_requirements(data, customer_request)

    try:
        llm_output = ollama_generate(_requirements_prompt(data, customer_request), model=model)
        if llm_output:
            return llm_output
    except Exception as error:
        fallback = _fallback_requirements(data, customer_request)
        return f"{fallback}\n\nLLM Status: Ollama generation failed, deterministic fallback used.\nError: {error}"

    return _fallback_requirements(data, customer_request)
