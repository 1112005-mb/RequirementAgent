import streamlit as st

from agents.research_agent import research_company
from agents.requirement_agent import generate_requirements
from agents.summary_agent import sales_summary
from agents.summary_agent import technical_summary
from pathlib import Path


REPORT_DIR = Path("reports")


def save_report(company_name, requirements, sales, technical, drive_folder):
    safe_company_name = "".join(
        character for character in company_name if character.isalnum() or character in (" ", "-", "_")
    ).strip().replace(" ", "_")
    target_dir = Path(drive_folder).expanduser() if drive_folder else REPORT_DIR
    target_dir.mkdir(parents=True, exist_ok=True)
    report_path = target_dir / f"{safe_company_name or 'company'}_requirements.txt"
    report_path.write_text(
        "\n\n".join([requirements, sales, technical]),
        encoding="utf-8",
    )
    return report_path

st.title("Requirement Gathering Agentic System")
st.caption("Three-agent workflow: Research Agent -> Requirement Agent -> Summary Agent")

company_name = st.text_input("Company Name", placeholder="Example: Xero")

website_url = st.text_input("Company Website URL", placeholder="https://www.xero.com/nz/")

customer_request = st.text_area(
    "Customer Request",
    placeholder="Example: Need a CRM dashboard for managing customers"
)

use_llm = st.toggle(
    "Use Ollama LLM",
    value=True,
    help="Uses a local Ollama model for requirement and summary generation."
)

ollama_model = st.text_input(
    "Ollama Model",
    value="llama3.2",
    help="Example: llama3.2, llama3.1, mistral, qwen2.5"
)

drive_folder = st.text_input(
    "Google Drive Folder Path",
    placeholder="Optional: C:/Users/<you>/Google Drive/Requirement Reports"
)

if st.button("Start Research", type="primary"):
    if not company_name or not website_url or not customer_request:
        st.error("Please enter company name, website URL, and customer request.")
        st.stop()

    with st.spinner("Researching company..."):

        research_data = research_company(
            company_name,
            website_url
        )

        requirements = generate_requirements(
            research_data,
            customer_request,
            use_llm=use_llm,
            model=ollama_model
        )

        sales = sales_summary(
            research_data,
            customer_request,
            use_llm=use_llm,
            model=ollama_model
        )

        technical = technical_summary(
            research_data,
            customer_request,
            use_llm=use_llm,
            model=ollama_model
        )

        st.success("Research Complete")

        st.subheader("Research Profile")
        st.json(
            {
                "business_domain": research_data["business_domain"],
                "company_size": research_data["company_size"],
                "evidence": research_data["evidence"],
                "tool_status": research_data["research"].get("status"),
                "llm_enabled": use_llm,
                "llm_model": ollama_model,
            }
        )

        st.subheader("Requirements Document")
        st.text(requirements)

        st.subheader("Salesperson Summary")
        st.text(sales)

        st.subheader("Technical Summary")
        st.text(technical)

        saved_path = save_report(company_name, requirements, sales, technical, drive_folder)

        st.success(f"Document saved successfully: {saved_path}")
