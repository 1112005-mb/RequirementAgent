from tools.mcp_web_tool import mcp_web_research


DOMAIN_KEYWORDS = {
    "Accounting / Finance": ["accounting", "payroll", "invoice", "bookkeeper", "tax", "payment"],
    "Retail / Ecommerce": ["shop", "store", "retail", "ecommerce", "order", "checkout"],
    "Healthcare": ["health", "clinic", "patient", "medical", "care"],
    "Education": ["school", "student", "learning", "course", "training"],
    "Construction / Property": ["construction", "property", "real estate", "building"],
    "Technology / SaaS": ["software", "platform", "app", "cloud", "api", "automation"],
}


def _infer_business_domain(text):
    lower_text = text.lower()
    scored_domains = []
    for domain, keywords in DOMAIN_KEYWORDS.items():
        score = sum(1 for keyword in keywords if keyword in lower_text)
        if score:
            scored_domains.append((score, domain))

    if not scored_domains:
        return "General business services"

    return sorted(scored_domains, reverse=True)[0][1]


def _infer_company_size(text):
    lower_text = text.lower()
    if any(term in lower_text for term in ["enterprise", "global", "thousands of", "worldwide"]):
        return "Large or enterprise-scale"
    if any(term in lower_text for term in ["mid-sized", "medium", "teams", "customers across"]):
        return "Mid-sized"
    if any(term in lower_text for term in ["small business", "startup", "local", "owner-operated"]):
        return "Small to mid-sized"
    return "Not explicit from website; assume mid-sized for this assessment workflow"


def _extract_evidence(research):
    evidence = []
    for item in [research.get("description", ""), *research.get("headings", [])]:
        if item and item not in evidence:
            evidence.append(item)
    return evidence[:8]


def research_company(company_name, website_url):

    web_profile = mcp_web_research(website_url)
    research_text = " ".join(
        [
            web_profile.get("title", ""),
            web_profile.get("description", ""),
            " ".join(web_profile.get("headings", [])),
            web_profile.get("text", ""),
        ]
    )

    return {
        "company_name": company_name,
        "website": website_url,
        "business_domain": _infer_business_domain(research_text),
        "company_size": _infer_company_size(research_text),
        "evidence": _extract_evidence(web_profile),
        "research": web_profile,
    }
