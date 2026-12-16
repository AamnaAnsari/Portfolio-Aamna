
from __future__ import annotations

import base64
from dataclasses import dataclass, field
import html
import io
import json
from pathlib import Path
import re
import urllib.error
import urllib.request
import streamlit as st
import streamlit.components.v1 as components


# ==============================================================================
# 1. CONFIGURATION 
# ==============================================================================
@dataclass
class Project:
    id: str
    number: str
    title: str
    tagline: str
    category: str
    status_badge: str
    problem: str
    approach: str
    result: str
    tech_stack: list[str]
    github_url: str
    live_url: str = ""
    live_label: str = "Live App"
    screenshot_path: str = ""  # Optional: e.g. "assets/rag_demo.png"
    visual_theme: str = "grid"  # Options: "grid", "nodes", "bars"
    highlights: list[str] = field(default_factory=list)


@dataclass
class CredentialDoc:
    id: str
    badge: str
    title: str
    issuer: str
    date: str
    signatories: str
    file_path: str  # Supports both .pdf and .png/.jpg files automatically
    button_label: str
    description: str


@dataclass
class PortfolioConfig:
    #  Core Identity
    name: str = "Aamna Ansari"
  
    title: str = "AI Engineer & Associate Software Engineer"
    years_experience: str = "4+ Years"
    location: str = "Karachi, Pakistan · Open to Remote & On-Site Roles"
    availability_badge: str = "Open to AI Engineering & Software Roles"

   
    one_line_pitch: str = (
        "I combine logical problem-solving with modern Python and Agentic AI "
        "to build reliable RAG pipelines, HITL workflows, and production-ready software."
    )

   
    about_paragraphs: tuple[str, ...] = (
        (
            "Over the past 4 years of learning, logical problem-solving, and software "
            "engineering, I have focused on breaking complex problems into clean, "
            "dependable systems. I combine full-stack and backend fundamentals "
            "(Python, SQL, Django, FastAPI) with modern Agentic AI architectures—"
            "including RAG pipelines, Human-in-the-Loop (HITL) workflows, LangGraph "
            "multi-agent systems, and custom Model Context Protocol (MCP) servers."
        ),
        (
            "During my AI Engineering Research Internship with Alphatron Technologies "
            "and MMSE Lab at NED University, I built a knowledge-based RAG chatbot for "
            "the MMSE Lab website and an automated phishing incident response case "
            "study. Whether shipping a Streamlit application or automating enterprise "
            "workflows, I prioritize clean code, verifiable accuracy, and real impact."
        ),
    )

   
    quick_stats: tuple[tuple[str, str], ...] = (
        ("96th %ile", "GIAIC Quarter 3 · Grade A Standing"),
        ("NED · MMSE", "AI Engineer Research Intern (Batch 2)"),
        ("HDSE 2026", "Software Engineering · Aptech Learning"),
    )

    #  Contact & Form Email Delivery
    email: str = "aamna.ansari.2023@gmail.com"
    phone: str = "0333-3882487"
    github_url: str = "https://github.com/AamnaAnsari"

    # Example: "https://formspree.io/f/xabcd123"
    formspree_endpoint: str = "https://formspree.io/f/xjyrrjqo"

    # SEO Metadata
    seo_description: str = (
        "Portfolio of Aamna Ansari — AI Engineer & Associate Software Engineer "
        "specializing in Python, Agentic AI, RAG systems, HITL workflows, MCP servers, and Streamlit."
    )
    seo_url: str = "https://your-portfolio-name.streamlit.app"

    # Skills
    skill_groups: tuple[dict, ...] = (
        {
            "index": "01",
            "category": "Agentic AI & Machine Learning",
            "summary": "Designing grounded, multi-step AI workflows with strict guardrails.",
            "items": [
                ("Agentic AI (OpenAI Agents SDK, Multi-Agent)", 92),
                ("RAG Pipelines & ChromaDB Retrieval", 92),
                ("Model Context Protocol (MCP) & HITL", 90),
                ("ML Pipelines, NLP & Scikit-learn", 86),
            ],
        },
        {
            "index": "02",
            "category": "Programming & Full-Stack Engineering",
            "summary": "Writing clean, OOP-based Python services, APIs, and web apps.",
            "items": [
                ("Python (OOP, Async, Scripting)", 95),
                ("JavaScript, TypeScript, HTML5 & CSS3", 86),
                ("Django, FastAPI & PHP Backends", 88),
                ("SQL (MySQL, SQLite) & Data Modeling", 87),
            ],
        },
        {
            "index": "03",
            "category": "Deployment, Tooling & Quality",
            "summary": "Shipping tested, observable AI applications ready for users.",
            "items": [
                ("Streamlit UI & Interactive AI Apps", 94),
                ("LangChain, LangGraph & Structured JSON", 90),
                ("Pytest, Git/GitHub & Linux", 88),
                ("Docker, Odoo JSON-RPC & CI/CD", 83),
            ],
        },
    )

    #  Tools & Technologies 
    tools_stack: tuple[str, ...] = (
        "Python",
        "JavaScript",
        "TypeScript",
        "PHP",
        "HTML5 & CSS3",
        "SQL (MySQL & SQLite)",
        "OpenAI Agents SDK",
        "Google Gemini (google-genai)",
        "Anthropic Claude SDK",
        "Model Context Protocol (MCP)",
        "Human-in-the-Loop (HITL)",
        "LangChain",
        "LangGraph",
        "Multi-Agent Systems",
        "RAG & ChromaDB",
        "Scikit-learn & Pandas",
        "Streamlit",
        "Django",
        "FastAPI",
        "Bootstrap",
        "Pydantic v2",
        "Odoo JSON-RPC",
        "Linux",
        "Docker",
        "Pytest",
        "Git & GitHub Actions",
    )

    # 3 Featured Projects 
    projects: tuple[Project, ...] = (
        Project(
            id="rag-assistant",
            number="01",
            title="AI Document Q&A: RAG with Page-Level Citations",
            tagline=(
                "A production-style RAG application for uploading PDF or TXT files, "
                "generating structured summaries, and chatting with verifiable page-level sources."
            ),
            category="RAG & Document AI",
            status_badge="Live on Streamlit",
            problem=(
                "Reviewing dense PDF and TXT documents is slow, and standard LLM chat "
                "tools frequently hallucinate answers without showing which page backs "
                "up each claim."
            ),
            approach=(
                "Built a production-style Retrieval-Augmented Generation pipeline in "
                "Python and Streamlit with document chunking, retrieval, structured "
                "summarization, and strict source grounding that appends exact page "
                "citations (e.g., Sources: page 12) to every response."
            ),
            result=(
                "Delivers instant summaries and verifiable multi-document Q&A where "
                "every claim can be audited back to its exact page—deployed live for "
                "interactive testing."
            ),
            tech_stack=[
                "Python",
                "Streamlit",
                "RAG Pipeline",
                "Google Gemini",
                "PDF / TXT Parsing",
                "Page Citations",
            ],
            github_url="https://github.com/AamnaAnsari/-AI-Document-Q-A-Project-By-Aamna",
            live_url="https://aidocument-assistant-by-amna.streamlit.app/",
            live_label="Live App",
            screenshot_path="", 
            visual_theme="grid",
            highlights=[
                "Supports both PDF and TXT uploads with instant structured summarization.",
                "Every response is grounded strictly in retrieved passages—never guesswork.",
                "Appends explicit page-level citations (e.g., Sources: page 12) for fast verification.",
            ],
        ),
        Project(
            id="ticket-router",
            number="02",
            title="Intelligent Support Ticket Router & Auto-Drafter",
            tagline=(
                "AI-powered support triage turning raw customer emails and company policy "
                "into CRM-ready validated JSON and policy-grounded draft replies."
            ),
            category="Agentic Workflow",
            status_badge="Live on Streamlit",
            problem=(
                "Support teams lose hours manually reading incoming emails, assessing "
                "urgency, checking policy clauses, and routing tickets across departments "
                "into CRMs like Zendesk."
            ),
            approach=(
                "Engineered an AI triage workflow in Python and Streamlit that accepts a "
                "raw customer email alongside company policy, enforces validated JSON "
                "schema outputs, and classifies category, urgency (1–5), sentiment, "
                "routing team, and a policy-compliant draft reply."
            ),
            result=(
                "Produces deterministic, CRM-ready JSON payloads and ready-to-send draft "
                "responses in seconds—eliminating manual triage bottlenecks and "
                "inconsistent policy replies."
            ),
            tech_stack=[
                "Python",
                "Streamlit",
                "Pydantic v2 JSON",
                "LLM Routing",
                "Policy Grounding",
                "CRM / Zendesk Ready",
            ],
            github_url="https://github.com/AamnaAnsari/Intelligent-support-ticket-router-By-Aamna",
            live_url="https://intelligent-support-ticket-router-by-aamna.streamlit.app/",
            live_label="Live App",
            screenshot_path="", 
            visual_theme="nodes",
            highlights=[
                "Extracts category, 1–5 urgency score, sentiment, and destination team automatically.",
                "Generates a policy-grounded draft reply aligned with the pasted company policy.",
                "Returns strictly validated JSON structured for direct CRM / Zendesk ingestion.",
            ],
        ),
        Project(
            id="business-analyst-mcp",
            number="03",
            title="Business Data & Report Analyst (Custom MCP Server)",
            tagline=(
                "A Python Model Context Protocol server giving Claude Desktop secure, "
                "read-only access to local sales data for exact business calculations."
            ),
            category="MCP & Data Automation",
            status_badge="Listed on Glama",
            problem=(
                "Business teams want to ask natural-language questions about local sales "
                "data, but LLMs guess math when given raw text—and direct database access "
                "risks accidental writes or data corruption."
            ),
            approach=(
                "Built a custom Python Model Context Protocol (MCP) server that connects "
                "Claude Desktop to local sales datasets with strict read-only guardrails "
                "and dedicated analytical tools for deterministic calculations."
            ),
            result=(
                "Answers executive business questions with exact, reproducible figures "
                "instead of LLM estimates—published on GitHub and listed publicly on the "
                "Glama MCP directory."
            ),
            tech_stack=[
                "Python",
                "Model Context Protocol",
                "Claude Desktop",
                "Read-Only SQLite",
                "Sales Analytics",
                "Pytest",
            ],
            github_url="https://github.com/AamnaAnsari/Business-analyst-mcp-project-by-Aamna",
            live_url="https://glama.ai/mcp/servers/AamnaAnsari/Business-analyst-mcp-project-by-Aamna",
            live_label="Glama MCP",
            screenshot_path="",  
            visual_theme="bars",
            highlights=[
                "Gives Claude Desktop direct, read-only access to local sales files and databases.",
                "Performs exact programmatic calculations in Python rather than LLM mental math.",
                "Published and discoverable on Glama's official MCP server directory.",
            ],
        ),
    )

    # Work Experience Timeline
    experience: tuple[dict, ...] = (
        {
            "period": "July 21, 2026 – October 21, 2026 · 3 Months",
            "role": "Artificial Intelligence Engineer Intern — Research Internship 2026 Batch 2",
            "organization": (
                "Alphatron Technologies Private Limited & MMSE Lab, "
                "NED University of Engineering & Technology · Karachi, Pakistan"
            ),
            "type": "Research Internship",
            "summary": (
                "Collaborated on applied AI automation and research initiatives under the "
                "direct supervision of Founder & CEO Alina Baber and Dr. Shazia Perveen "
                "(Lead MMSE Lab, NED University), evaluated alongside a cohort of 97 interns."
            ),
            "bullets": [
                (
                    "Research Project (MMSE Lab Website): Developed and completed the "
                    "Knowledge-Based RAG Chatbot for the MMSE Lab website following "
                    "production development standards."
                ),
                (
                    "Applied Case Study & Assignments: Built an 'AI-based Automated "
                    "Phishing Incident Response System' case study and completed 6 "
                    "practical AI engineering assignments."
                ),
                (
                    "Technical Training: Completed structured training across Data Science "
                    "pipelines, coding standards, Deep Learning, Machine Learning, NLP, "
                    "LLMs, RAG, LangChain, LangGraph, Multi-Agent Systems, Reinforcement "
                    "Learning, Game Theory, and MCP Architecture."
                ),
                (
                    "Recognition: Awarded both an official Internship Certificate of "
                    "Achievement and a formal Letter of Recommendation (Dec 1, 2026)."
                ),
            ],
        },
        {
            "period": "June 2026 – Present",
            "role": "Private Tutor — Computer Science & Core Sciences",
            "organization": "Self-Employed · Karachi, Pakistan",
            "type": "Teaching & Mentoring",
            "summary": (
                "Conduct comprehensive daily tuition classes teaching computer "
                "applications, CIT, Software concepts, and core science subjects "
                "including English, Chemistry, and Physics—strengthening clear "
                "technical communication and structured problem-solving."
            ),
            "bullets": [],
        },
    )

    # Education Timeline (from Resume + GIAIC Portal Results)
    education: tuple[dict, ...] = (
        {
            "period": "2024 – Present",
            "degree": "Agentic AI and Automation Program",
            "institution": "GIAIC & PIAIC · Governor's House, Karachi",
            "badge": "Top 4% in Q3",
            "details": (
                "Governor Initiative for Artificial Intelligence, Web 3.0 & Metaverse — "
                "progressing through cloud-native and agentic AI quarters with consistent "
                "top-tier exam performance."
            ),
            "metrics": [
                "Q1: Grade B · 60th Percentile (Passed)",
                "Q2: Grade A · 88th Percentile (Passed)",
                "Q3: Grade A · 96th Percentile (Passed)",
            ],
        },
        {
            "period": "Completed 2026",
            "degree": "Higher Diploma in Software Engineering (HDSE)",
            "institution": "Aptech Computer Education · Karachi",
            "badge": "Completed",
            "details": (
                "Comprehensive software engineering diploma covering programming "
                "fundamentals, databases, full-stack web development, and software design."
            ),
            "metrics": [],
        },
        {
            "period": "Completed 2026",
            "degree": "Intermediate in Computer Science",
            "institution": "Aptech HDSE + SBTE Combined",
            "badge": "Completed",
            "details": (
                "Combined computer science intermediate qualification aligned with the "
                "Sindh Board of Technical Education (SBTE)."
            ),
            "metrics": [],
        },
        {
            "period": "Completed 2022",
            "degree": "Matriculation (Computer Science)",
            "institution": "RRBK School · Karachi",
            "badge": "91% · A1-Grade",
            "details": "Graduated with distinction in Computer Science (91%, A1-Grade).",
            "metrics": [],
        },
    )

    # GIAIC Education Proof Card (displayed inside Education section)
    giaic_doc: CredentialDoc = field(
        default_factory=lambda: CredentialDoc(
            id="giaic-results",
            badge="GIAIC Portal · Verified Quarter Results",
            title="Governor Initiative (GIAIC) — Quarter 1 to 3 Standing",
            issuer="Governor Initiative for Artificial Intelligence, Web 3.0 & Metaverse",
            date="2024 – Present",
            signatories="Q1: Grade B (60%ile) · Q2: Grade A (88%ile) · Q3: Grade A (96%ile)",
            file_path="giaic_education_results.png",
            button_label="View GIAIC Result Card ↗",
            description=(
                "Official GIAIC student portal results demonstrating steady progression "
                "from 60th percentile in Q1 to 88th percentile in Q2 and 96th percentile "
                "(Grade A) in Q3."
            ),
        )
    )

    # Certifications & Official Credentials Showcase (PDFs & PNGs both supported!)
    certifications: tuple[CredentialDoc, ...] = (
        CredentialDoc(
            id="panaversity-summer-school",
            badge="Certification · July 25, 2026",
            title="Panaversity Certificate of Achievement — AI Summer School 2026",
            issuer="Academic Council of Panaversity",
            date="Conferred July 25, 2026",
            signatories="Signed by Zia Khan (President, Academic Council) · QR-verifiable credential.",
            file_path="panaversity_certificate.png",  # Or "Aamna_Ansari_Certificate-pana1.pdf"
            button_label="View Panaversity Certificate ↗",
            description=(
                "Awarded to Aamna Ansari for successfully passing the AI Summer School "
                "2026 and fulfilling all requirements established by the Academic Council "
                "of Panaversity."
            ),
        ),
        CredentialDoc(
            id="ned-internship-certificate",
            badge="Official PDF · Jul 21 – Oct 21, 2026",
            title="Internship Certificate of Achievement — AI Engineer",
            issuer="Alphatron Technologies & MMSE Lab, NED University of Engineering & Technology",
            date="July 21, 2026 – October 21, 2026",
            signatories=(
                "Signed by Alina Baber (CEO, Alphatron Technologies), Syed Ghazanfar "
                "Hussain (Registrar, NED University), and Dr. Shazia Perveen (Lead MMSE Lab)."
            ),
            file_path="Aamna certificate ned.pdf",
            button_label="Open Full Certificate PDF ↗",
            description=(
                "Official certificate confirming completion of the 3-month 'Research "
                "Internship 2026 Batch 2' as an AI Engineer in Karachi, Pakistan."
            ),
        ),
        CredentialDoc(
            id="ned-recommendation-letter",
            badge="Official PDF · Dec 1, 2026",
            title="Letter of Recommendation — AI Engineering",
            issuer="Alphatron Technologies Private Limited & MMSE Lab, NED University",
            date="Issued December 1, 2026",
            signatories=(
                "Signed by Alina Baber (Founder & CEO, Alphatron Technologies; AI & "
                "Robotics Scientist) and Dr. Shazia Perveen (Associate Professor, Lead MMSE Lab)."
            ),
            file_path="Aamna Recom letter.pdf",
            button_label="Open Recommendation PDF ↗",
            description=(
                "Formal recommendation highlighting Aamna's Knowledge-Based RAG Chatbot "
                "for the MMSE Lab Website, her AI-based Automated Phishing Incident "
                "Response System case study, 6 practical assignments, and professional conduct."
            ),
        ),
    )

    # Official Recommendation Letter
    show_testimonials: bool = True
    testimonials: tuple[dict, ...] = (
        {
            "quote": (
                "Ms. Ansari displayed diligence, punctuality, initiative, and a genuine "
                "enthusiasm for learning throughout her internship. She contributed to "
                "the MMSE Lab Website research project by developing and completing its "
                "Knowledge-Based RAG Chatbot. Based on her performance, technical "
                "aptitude, and professional conduct, I confidently recommend Ms. Aamna "
                "Ansari for further academic or professional opportunities in Artificial "
                "Intelligence and AI Engineering."
            ),
            "author": "Alina Baber & Dr. Shazia Perveen",
            "role": (
                "Founder & CEO, Alphatron Technologies · Associate Professor & Lead "
                "MMSE Lab, NED University (Official Letter of Recommendation, Dec 1, 2026)"
            ),
        },
    )

    #: Services / What I Build for Teams
    services: tuple[dict, ...] = (
        {
            "number": "01",
            "title": "Agentic AI & MCP Workflows",
            "description": (
                "Custom AI agents, OpenAI Agents SDK / LangGraph workflows, HITL approvals, "
                "and MCP servers connecting LLMs safely to internal data and tools."
            ),
            "deliverable": "Production Python agent + guardrails + docs",
        },
        {
            "number": "02",
            "title": "RAG & Document Intelligence",
            "description": (
                "Knowledge-based RAG chatbots, ChromaDB retrieval, and citation-backed "
                "search systems built for verifiable, auditable answers."
            ),
            "deliverable": "Evaluated RAG pipeline + streaming UI",
        },
        {
            "number": "03",
            "title": "Python, ML & API Automation",
            "description": (
                "Django/FastAPI services, Scikit-learn ML pipelines, and automated "
                "incident or email workflows that eliminate manual operations."
            ),
            "deliverable": "Tested Python/API service + CI setup",
        },
        {
            "number": "04",
            "title": "Interactive Streamlit AI Apps",
            "description": (
                "Polished, custom-styled Streamlit applications that turn complex ML and "
                "LLM logic into intuitive tools teams can use on day one."
            ),
            "deliverable": "Deployed Streamlit app + clean source code",
        },
    )


# ==============================================================================
# 2. DESIGN SYSTEM 
# ==============================================================================
THEMES: dict[str, dict[str, str]] = {
    "dark": {
        "bg": "#0F1115",            # Deep obsidian charcoal
        "surface": "#161A21",       # Elevated card surface
        "surface_alt": "#1D222B",   # Subtle contrast surface
        "text": "#F4F1EA",          # Warm off-white ink (WCAG AAA)
        "muted": "#A3ABB8",         # Refined slate gray
        "accent": "#E07A5F",        # Signature Terracotta Copper
        "accent_soft": "rgba(224, 122, 95, 0.14)",
        "accent_glow": "rgba(224, 122, 95, 0.28)",
        "accent_text": "#0F1115",
        "border": "rgba(244, 241, 234, 0.11)",
        "border_hover": "rgba(224, 122, 95, 0.60)",
        "shadow": "0 22px 48px rgba(0, 0, 0, 0.42)",
    },
    "light": {
        "bg": "#FAF8F5",            # Warm alabaster paper
        "surface": "#FFFFFF",       # Crisp card surface
        "surface_alt": "#F2EEE7",   # Editorial warm stone
        "text": "#15181C",          # Deep ink (WCAG AAA)
        "muted": "#555D6B",         # Editorial charcoal gray
        "accent": "#C04F2C",        # Deep burnt terracotta
        "accent_soft": "rgba(192, 79, 44, 0.10)",
        "accent_glow": "rgba(192, 79, 44, 0.22)",
        "accent_text": "#FFFFFF",
        "border": "rgba(21, 24, 28, 0.11)",
        "border_hover": "rgba(192, 79, 44, 0.55)",
        "shadow": "0 20px 42px rgba(21, 24, 28, 0.10)",
    },
}


# ==============================================================================
# 3. HELPER UTILITIES
# ==============================================================================
def render_html(markup: str) -> None:
    """Safely render multi-line HTML without Streamlit Markdown code-block glitches."""
    cleaned = "\n".join(line.lstrip() for line in markup.splitlines()).strip()
    st.markdown(cleaned, unsafe_allow_html=True)


def resolve_asset_path(path_str: str) -> Path | None:
    """Resolve an image or PDF path from repo root, `assets/`, or relative to app.py."""
    if not path_str:
        return None
    raw = Path(path_str)
    app_dir = Path(__file__).resolve().parent
    candidates = [
        raw,
        app_dir / raw,
        app_dir / "assets" / raw.name,
        Path("assets") / raw.name,
    ]
    for candidate in candidates:
        if candidate.is_file():
            return candidate
    return None


def encode_file_data_uri(file_path: Path) -> tuple[str, bool]:
    """Encode a local image or PDF as a data URI; returns (data_uri, is_pdf)."""
    suffix = file_path.suffix.lower().lstrip(".")
    data = base64.b64encode(file_path.read_bytes()).decode("utf-8")
    if suffix == "pdf":
        return f"data:application/pdf;base64,{data}", True
    mime = "jpeg" if suffix in {"jpg", "jpeg"} else suffix or "png"
    return f"data:image/{mime};base64,{data}", False


@st.cache_data(show_spinner=False)
def render_pdf_preview_png(file_path_str: str, scale: float = 2.0) -> bytes | None:
    """Render page 1 of a PDF to PNG bytes via pypdfium2 so Chrome never blocks it."""
    try:
        import pypdfium2 as pdfium  # type: ignore
    except ImportError:
        return None
    try:
        pdf = pdfium.PdfDocument(file_path_str)
        page = pdf[0]
        bitmap = page.render(scale=scale)
        pil_img = bitmap.to_pil()
        buf = io.BytesIO()
        pil_img.save(buf, format="PNG")
        bitmap.close()
        page.close()
        pdf.close()
        return buf.getvalue()
    except Exception:
        return None


def render_pdfjs_viewer(pdf_bytes: bytes, height: int = 600) -> None:
    """Render PDF pages onto HTML5 canvas via PDF.js (never blocked by Chrome)."""
    b64 = base64.b64encode(pdf_bytes).decode("ascii")
    viewer_html = f"""
    <!DOCTYPE html>
    <html>
    <head>
      <meta charset="utf-8" />
      <style>
        html, body {{
          margin: 0; padding: 8px; background: #181B22;
          display: flex; flex-direction: column; align-items: center; gap: 10px;
          font-family: system-ui, -apple-system, sans-serif; color: #E2E6EE;
        }}
        canvas {{
          max-width: 100%; height: auto !important; border-radius: 8px;
          box-shadow: 0 8px 24px rgba(0,0,0,0.35); background: #FFFFFF;
        }}
        #status {{ font-size: 13px; opacity: 0.85; padding: 12px; }}
      </style>
      <script src="https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.min.js"></script>
    </head>
    <body>
      <div id="status">Loading PDF preview...</div>
      <div id="pages"></div>
      <script>
        (async function () {{
          try {{
            pdfjsLib.GlobalWorkerOptions.workerSrc =
              "https://cdnjs.cloudflare.com/ajax/libs/pdf.js/3.11.174/pdf.worker.min.js";
            const raw = atob("{b64}");
            const bytes = new Uint8Array(raw.length);
            for (let i = 0; i < raw.length; i++) bytes[i] = raw.charCodeAt(i);
            const pdf = await pdfjsLib.getDocument({{ data: bytes }}).promise;
            document.getElementById("status").style.display = "none";
            const container = document.getElementById("pages");
            for (let p = 1; p <= pdf.numPages; p++) {{
              const page = await pdf.getPage(p);
              const viewport = page.getViewport({{ scale: 1.5 }});
              const canvas = document.createElement("canvas");
              const ctx = canvas.getContext("2d");
              canvas.width = viewport.width;
              canvas.height = viewport.height;
              container.appendChild(canvas);
              await page.render({{ canvasContext: ctx, viewport }}).promise;
            }}
          }} catch (err) {{
            document.getElementById("status").textContent =
              "Preview unavailable in browser — use the Download Official PDF button below.";
          }}
        }})();
      </script>
    </body>
    </html>
    """
    components.html(viewer_html, height=height, scrolling=True)


def send_via_formspree(
    endpoint: str,
    sender_name: str,
    sender_email: str,
    inquiry_type: str,
    message: str,
) -> tuple[bool, str]:
    """Send contact form submission to Aamna's email via Formspree (stdlib only)."""
    payload = json.dumps(
        {
            "name": sender_name,
            "email": sender_email,
            "inquiry_type": inquiry_type,
            "message": message,
            "_subject": f"Portfolio Inquiry ({inquiry_type}) from {sender_name}",
        }
    ).encode("utf-8")

    req = urllib.request.Request(
        endpoint.strip(),
        data=payload,
        headers={
            "Content-Type": "application/json",
            "Accept": "application/json",
            "User-Agent": "AamnaPortfolioStreamlit/1.0",
        },
        method="POST",
    )

    try:
        with urllib.request.urlopen(req, timeout=15) as resp:
            if 200 <= resp.status < 300:
                return True, "Message sent successfully! I will get back to you soon."
            return False, f"Email service returned status {resp.status}. Please email me directly."
    except urllib.error.HTTPError as exc:
        return False, f"Could not deliver message (HTTP {exc.code}). Please email me directly."
    except urllib.error.URLError:
        return False, "Network error while sending message. Please try again or email me directly."


def build_project_visual(project: Project) -> str:
    """Return either the user's real screenshot or a live animated CSS visual."""
    resolved = resolve_asset_path(project.screenshot_path)
    safe_title = html.escape(project.title)

    if resolved is not None:
        uri, is_pdf = encode_file_data_uri(resolved)
        if not is_pdf:
            return (
                f'<div class="project-visual">'
                f'<img src="{uri}" alt="Screenshot of {safe_title}" '
                f'style="width:100%;height:100%;object-fit:cover;display:block;" />'
                f'<span class="visual-index">{html.escape(project.number)}</span>'
                f'<span class="status-chip"><span class="live-dot"></span>{html.escape(project.status_badge)}</span>'
                f"</div>"
            )

    if project.visual_theme == "grid":
        art = """
        <div class="art-rag" role="img" aria-label="Animated RAG document scanner with page citation">
            <div class="rag-doc rag-doc-back"><span>TXT</span></div>
            <div class="rag-doc rag-doc-front">
                <div class="rag-scanline"></div>
                <div class="rag-lines">
                    <span></span><span></span><span class="short"></span>
                </div>
                <div class="rag-cite-badge">Sources: p.12</div>
            </div>
        </div>
        """
    elif project.visual_theme == "nodes":
        art = """
        <div class="art-flow" role="img" aria-label="Animated support ticket routing flow into JSON">
            <span class="flow-node">EMAIL</span>
            <span class="flow-wire"><span class="flow-spark"></span></span>
            <span class="flow-node flow-core">AI ROUTER</span>
            <span class="flow-wire"><span class="flow-spark delay"></span></span>
            <span class="flow-node">JSON</span>
        </div>
        """
    else:
        art = """
        <div class="art-mcp" role="img" aria-label="Animated MCP read-only sales analytics chart">
            <div class="mcp-bars">
                <div class="mcp-bar b1"></div>
                <div class="mcp-bar b2"></div>
                <div class="mcp-bar b3 accent"></div>
                <div class="mcp-bar b4"></div>
                <div class="mcp-bar b5 accent"></div>
            </div>
            <div class="mcp-caption">READ-ONLY · SQL + CSV</div>
        </div>
        """

    return (
        f'<div class="project-visual">'
        f'<span class="visual-index">{html.escape(project.number)}</span>'
        f'<span class="status-chip"><span class="live-dot"></span>{html.escape(project.status_badge)}</span>'
        f"{art}"
        f"</div>"
    )


# ==============================================================================
# 4. PORTFOLIO APPLICATION CLASS
# ==============================================================================
class PortfolioApp:
    """Encapsulates styling, state, and modular sections for the portfolio."""

    def __init__(self, config: PortfolioConfig) -> None:
        self.cfg = config
        if "theme" not in st.session_state:
            st.session_state.theme = "dark"

    @property
    def palette(self) -> dict[str, str]:
        return THEMES[st.session_state.theme]

    def configure_page(self) -> None:
        st.set_page_config(
            page_title=f"{self.cfg.name} — {self.cfg.title}",
            page_icon="◆",
            layout="wide",
            initial_sidebar_state="collapsed",
        )

    def inject_styles_and_seo(self) -> None:
        p = self.palette
        safe_title = html.escape(f"{self.cfg.name} — {self.cfg.title}")
        safe_desc = html.escape(self.cfg.seo_description)
        safe_url = html.escape(self.cfg.seo_url)

        render_html(
            f"""
            <!-- SEO & Open Graph Metadata -->
            <meta name="description" content="{safe_desc}">
            <meta property="og:title" content="{safe_title}">
            <meta property="og:description" content="{safe_desc}">
            <meta property="og:type" content="website">
            <meta property="og:url" content="{safe_url}">

            <!-- Google Fonts: Fraunces (Display), Plus Jakarta Sans (Body), JetBrains Mono (Code/Meta) -->
            <link rel="preconnect" href="https://fonts.googleapis.com">
            <link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
            <link href="https://fonts.googleapis.com/css2?family=Fraunces:opsz,wght@9..144,500;9..144,600;9..144,700&family=JetBrains+Mono:wght@400;500&family=Plus+Jakarta+Sans:wght@400;500;600;700&display=swap" rel="stylesheet">

            <style>
            :root {{
                --bg: {p['bg']};
                --surface: {p['surface']};
                --surface-alt: {p['surface_alt']};
                --text: {p['text']};
                --muted: {p['muted']};
                --accent: {p['accent']};
                --accent-soft: {p['accent_soft']};
                --accent-glow: {p['accent_glow']};
                --accent-text: {p['accent_text']};
                --border: {p['border']};
                --border-hover: {p['border_hover']};
                --shadow: {p['shadow']};
                --radius: 16px;
            }}

            html {{
                scroll-behavior: smooth;
            }}

            /* Hide default Streamlit chrome for a custom website feel */
            #MainMenu, footer, header[data-testid="stHeader"] {{
                visibility: hidden;
                height: 0;
            }}

            .stApp {{
                background-color: var(--bg);
                color: var(--text);
                font-family: 'Plus Jakarta Sans', -apple-system, BlinkMacSystemFont, sans-serif;
            }}

            .block-container {{
                max-width: 1140px !important;
                padding-top: 1.5rem !important;
                padding-bottom: 3rem !important;
                padding-left: 1.5rem !important;
                padding-right: 1.5rem !important;
            }}

            /* Keyframe Animations */
            @keyframes fadeUp {{
                from {{ opacity: 0; transform: translateY(16px); }}
                to {{ opacity: 1; transform: translateY(0); }}
            }}

            @keyframes pulseRing {{
                0% {{ transform: scale(0.95); box-shadow: 0 0 0 0 var(--accent-glow); }}
                70% {{ transform: scale(1); box-shadow: 0 0 0 7px rgba(0, 0, 0, 0); }}
                100% {{ transform: scale(0.95); box-shadow: 0 0 0 0 rgba(0, 0, 0, 0); }}
            }}

            @keyframes scanBeam {{
                0%, 100% {{ top: 10px; opacity: 0.35; }}
                50% {{ top: 68px; opacity: 0.95; }}
            }}

            @keyframes sparkTravel {{
                0% {{ left: -20%; opacity: 0; }}
                25% {{ opacity: 1; }}
                75% {{ opacity: 1; }}
                100% {{ left: 100%; opacity: 0; }}
            }}

            @keyframes barBreathe {{
                0%, 100% {{ transform: scaleY(0.86); }}
                50% {{ transform: scaleY(1.06); }}
            }}

            @keyframes floatDoc {{
                0%, 100% {{ transform: translateY(0px); }}
                50% {{ transform: translateY(-4px); }}
            }}

            .fade-in {{
                animation: fadeUp 0.65s cubic-bezier(0.22, 1, 0.36, 1) both;
            }}

            .stagger-1 {{ animation-delay: 0.06s; }}
            .stagger-2 {{ animation-delay: 0.18s; }}
            .stagger-3 {{ animation-delay: 0.30s; }}

            /* Typography */
            .font-display {{
                font-family: 'Fraunces', Georgia, serif;
                letter-spacing: -0.025em;
            }}

            .font-mono {{
                font-family: 'JetBrains Mono', monospace;
            }}

            /* Top Navigation Bar */
            .nav-bar {{
                display: flex;
                align-items: center;
                justify-content: space-between;
                flex-wrap: wrap;
                gap: 1rem;
                padding: 0.85rem 1.25rem;
                background: var(--surface);
                border: 1px solid var(--border);
                border-radius: 999px;
                margin-bottom: 2.75rem;
            }}

            .nav-brand {{
                font-family: 'Fraunces', Georgia, serif;
                font-weight: 700;
                font-size: 1.05rem;
                color: var(--text);
                text-decoration: none;
                display: flex;
                align-items: center;
                gap: 0.5rem;
            }}

            .brand-dot {{
                width: 9px;
                height: 9px;
                border-radius: 50%;
                background: var(--accent);
                display: inline-block;
            }}

            .nav-links {{
                display: flex;
                align-items: center;
                flex-wrap: wrap;
                gap: 1.2rem;
            }}

            .nav-links a {{
                color: var(--muted);
                text-decoration: none;
                font-size: 0.88rem;
                font-weight: 500;
                transition: color 0.2s ease;
            }}

            .nav-links a:hover {{
                color: var(--accent);
            }}

            /* Hero Section */
            .hero-wrap {{
                padding: 2.2rem 0 3.2rem 0;
                border-bottom: 1px solid var(--border);
                margin-bottom: 4rem;
            }}

            .availability-pill {{
                display: inline-flex;
                align-items: center;
                gap: 0.55rem;
                padding: 0.42rem 0.95rem;
                border-radius: 999px;
                background: var(--accent-soft);
                color: var(--accent);
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.78rem;
                font-weight: 500;
                margin-bottom: 1.5rem;
                border: 1px solid var(--border-hover);
            }}

            .pulse-dot {{
                width: 7px;
                height: 7px;
                border-radius: 50%;
                background: var(--accent);
                animation: pulseRing 2.2s infinite;
            }}

            .hero-name {{
                font-family: 'Fraunces', Georgia, serif;
                font-size: clamp(2.6rem, 6vw, 4.4rem);
                font-weight: 700;
                line-height: 1.05;
                margin: 0 0 0.75rem 0;
                color: var(--text);
            }}

            .hero-title {{
                font-size: clamp(1.15rem, 2.3vw, 1.5rem);
                font-weight: 500;
                color: var(--accent);
                margin: 0 0 1.35rem 0;
            }}

            .hero-pitch {{
                font-size: clamp(1.05rem, 1.6vw, 1.22rem);
                line-height: 1.68;
                color: var(--muted);
                max-width: 700px;
                margin: 0 0 2.1rem 0;
            }}

            .cta-row {{
                display: flex;
                flex-wrap: wrap;
                align-items: center;
                gap: 0.95rem;
            }}

            .btn-primary {{
                display: inline-flex;
                align-items: center;
                gap: 0.5rem;
                padding: 0.82rem 1.55rem;
                border-radius: 10px;
                background: var(--accent);
                color: var(--accent-text) !important;
                font-weight: 600;
                font-size: 0.95rem;
                text-decoration: none !important;
                transition: transform 0.2s ease, opacity 0.2s ease;
            }}

            .btn-primary:hover {{
                transform: translateY(-2px);
                opacity: 0.93;
            }}

            .btn-secondary {{
                display: inline-flex;
                align-items: center;
                gap: 0.5rem;
                padding: 0.82rem 1.45rem;
                border-radius: 10px;
                background: var(--surface);
                color: var(--text) !important;
                border: 1px solid var(--border);
                font-weight: 600;
                font-size: 0.95rem;
                text-decoration: none !important;
                transition: transform 0.2s ease, border-color 0.2s ease;
            }}

            .btn-secondary:hover {{
                transform: translateY(-2px);
                border-color: var(--border-hover);
            }}

            .hero-meta {{
                margin-top: 2rem;
                display: flex;
                flex-wrap: wrap;
                gap: 1.5rem;
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.82rem;
                color: var(--muted);
            }}

            /* Section Headers */
            .section-anchor {{
                scroll-margin-top: 24px;
                margin-top: 4.5rem;
                margin-bottom: 1.85rem;
            }}

            .section-kicker {{
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.78rem;
                letter-spacing: 0.1em;
                text-transform: uppercase;
                color: var(--accent);
                margin-bottom: 0.45rem;
            }}

            .section-heading {{
                font-family: 'Fraunces', Georgia, serif;
                font-size: clamp(1.75rem, 3vw, 2.35rem);
                font-weight: 600;
                color: var(--text);
                margin: 0;
                line-height: 1.2;
            }}

            .section-sub {{
                font-size: 0.96rem;
                color: var(--muted);
                margin: 0.55rem 0 0 0;
                max-width: 680px;
                line-height: 1.6;
            }}

            /* About Grid */
            .about-grid {{
                display: grid;
                grid-template-columns: 1.45fr 1fr;
                gap: 2rem;
                align-items: start;
            }}

            .about-text p {{
                font-size: 1.03rem;
                line-height: 1.78;
                color: var(--muted);
                margin: 0 0 1.15rem 0;
            }}

            .stat-stack {{
                display: flex;
                flex-direction: column;
                gap: 0.9rem;
            }}

            .stat-card {{
                background: var(--surface);
                border: 1px solid var(--border);
                border-radius: var(--radius);
                padding: 1.15rem 1.3rem;
                transition: border-color 0.2s ease, transform 0.2s ease;
            }}

            .stat-card:hover {{
                border-color: var(--border-hover);
                transform: translateY(-2px);
            }}

            .stat-val {{
                font-family: 'Fraunces', Georgia, serif;
                font-size: 1.45rem;
                font-weight: 700;
                color: var(--accent);
                margin-bottom: 0.2rem;
            }}

            .stat-lbl {{
                font-size: 0.88rem;
                color: var(--muted);
            }}

            /* Skills Visual Layout */
            .skills-grid {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(290px, 1fr));
                gap: 1.25rem;
                margin-bottom: 1.6rem;
            }}

            .skill-card {{
                background: var(--surface);
                border: 1px solid var(--border);
                border-radius: var(--radius);
                padding: 1.5rem;
                transition: transform 0.22s ease, border-color 0.22s ease;
            }}

            .skill-card:hover {{
                transform: translateY(-4px);
                border-color: var(--border-hover);
            }}

            .skill-idx {{
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.78rem;
                color: var(--accent);
                margin-bottom: 0.4rem;
            }}

            .skill-cat {{
                font-size: 1.12rem;
                font-weight: 700;
                color: var(--text);
                margin: 0 0 0.4rem 0;
            }}

            .skill-desc {{
                font-size: 0.88rem;
                color: var(--muted);
                margin: 0 0 1.2rem 0;
                line-height: 1.55;
            }}

            .bar-item {{
                margin-bottom: 0.85rem;
            }}

            .bar-head {{
                display: flex;
                justify-content: space-between;
                font-size: 0.85rem;
                color: var(--text);
                margin-bottom: 0.32rem;
            }}

            .bar-track {{
                width: 100%;
                height: 6px;
                border-radius: 999px;
                background: var(--surface-alt);
                overflow: hidden;
            }}

            .bar-fill {{
                height: 100%;
                border-radius: 999px;
                background: var(--accent);
            }}

            .tools-box {{
                background: var(--surface);
                border: 1px solid var(--border);
                border-radius: var(--radius);
                padding: 1.35rem 1.5rem;
            }}

            .tools-label {{
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.78rem;
                text-transform: uppercase;
                letter-spacing: 0.08em;
                color: var(--muted);
                margin-bottom: 0.9rem;
            }}

            .pill-wrap {{
                display: flex;
                flex-wrap: wrap;
                gap: 0.55rem;
            }}

            .tech-pill {{
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.8rem;
                padding: 0.36rem 0.75rem;
                border-radius: 8px;
                background: var(--surface-alt);
                color: var(--text);
                border: 1px solid var(--border);
                transition: border-color 0.2s ease, color 0.2s ease;
            }}

            .tech-pill:hover {{
                border-color: var(--border-hover);
                color: var(--accent);
            }}

            /* ================================================================
               UNIQUE TRENDING ANIMATED PROJECT SHOWCASE CARDS
               ================================================================ */
            .project-card {{
                position: relative;
                background: var(--surface);
                border: 1px solid var(--border);
                border-radius: var(--radius);
                overflow: hidden;
                margin-bottom: 0.8rem;
                transition:
                    transform 0.35s cubic-bezier(0.22, 1, 0.36, 1),
                    border-color 0.3s ease,
                    box-shadow 0.35s ease;
            }}

            .project-card::before {{
                content: "";
                position: absolute;
                top: 0;
                left: 0;
                right: 0;
                height: 3px;
                background: linear-gradient(90deg, transparent, var(--accent), transparent);
                opacity: 0;
                transition: opacity 0.35s ease;
                z-index: 3;
            }}

            .project-card:hover {{
                transform: translateY(-7px);
                border-color: var(--border-hover);
                box-shadow: var(--shadow);
            }}

            .project-card:hover::before {{
                opacity: 1;
            }}

            .project-visual {{
                position: relative;
                height: 192px;
                background:
                    radial-gradient(circle at 82% 18%, var(--accent-soft), transparent 56%),
                    repeating-linear-gradient(
                        0deg,
                        transparent,
                        transparent 23px,
                        var(--border) 24px
                    ),
                    repeating-linear-gradient(
                        90deg,
                        transparent,
                        transparent 23px,
                        var(--border) 24px
                    ),
                    var(--surface-alt);
                border-bottom: 1px solid var(--border);
                display: flex;
                align-items: center;
                justify-content: center;
                overflow: hidden;
            }}

            .visual-index {{
                position: absolute;
                top: 12px;
                left: 14px;
                font-family: 'Fraunces', Georgia, serif;
                font-size: 1.05rem;
                font-weight: 700;
                color: var(--accent);
                background: var(--bg);
                border: 1px solid var(--border);
                padding: 0.16rem 0.55rem;
                border-radius: 8px;
                z-index: 2;
            }}

            .status-chip {{
                position: absolute;
                top: 12px;
                right: 12px;
                display: inline-flex;
                align-items: center;
                gap: 0.4rem;
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.7rem;
                padding: 0.25rem 0.62rem;
                border-radius: 999px;
                background: var(--bg);
                color: var(--text);
                border: 1px solid var(--border);
                z-index: 2;
            }}

            .live-dot {{
                width: 6px;
                height: 6px;
                border-radius: 50%;
                background: var(--accent);
                animation: pulseRing 2.2s infinite;
            }}

            /* Animated Visual 1: RAG Scanner */
            .art-rag {{
                position: relative;
                display: flex;
                align-items: center;
                justify-content: center;
                margin-top: 14px;
            }}

            .rag-doc {{
                border-radius: 10px;
                background: var(--surface);
                border: 1px solid var(--border);
                box-shadow: 0 10px 24px rgba(0, 0, 0, 0.18);
            }}

            .rag-doc-back {{
                width: 92px;
                height: 98px;
                transform: rotate(-8deg) translateX(18px);
                display: flex;
                align-items: flex-end;
                padding: 0.45rem;
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.62rem;
                color: var(--muted);
            }}

            .rag-doc-front {{
                position: relative;
                width: 118px;
                height: 108px;
                padding: 0.75rem;
                border-color: var(--border-hover);
                transform: translateX(-10px);
                animation: floatDoc 4s ease-in-out infinite;
                overflow: hidden;
            }}

            .rag-scanline {{
                position: absolute;
                left: 0;
                right: 0;
                height: 2px;
                background: var(--accent);
                box-shadow: 0 0 12px var(--accent);
                animation: scanBeam 2.8s ease-in-out infinite;
            }}

            .rag-lines {{
                display: flex;
                flex-direction: column;
                gap: 7px;
                margin-top: 4px;
            }}

            .rag-lines span {{
                display: block;
                height: 5px;
                border-radius: 4px;
                background: var(--surface-alt);
                width: 100%;
            }}

            .rag-lines span.short {{
                width: 65%;
            }}

            .rag-cite-badge {{
                position: absolute;
                bottom: 8px;
                right: 8px;
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.62rem;
                padding: 0.2rem 0.45rem;
                border-radius: 6px;
                background: var(--accent);
                color: var(--accent-text);
                font-weight: 600;
            }}

            /* Animated Visual 2: Ticket Router Flow */
            .art-flow {{
                display: flex;
                align-items: center;
                gap: 0.2rem;
                margin-top: 14px;
            }}

            .flow-node {{
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.66rem;
                padding: 0.45rem 0.62rem;
                border-radius: 9px;
                background: var(--surface);
                border: 1px solid var(--border);
                color: var(--text);
                font-weight: 500;
            }}

            .flow-core {{
                background: var(--accent);
                color: var(--accent-text);
                border-color: var(--accent);
                font-weight: 700;
                box-shadow: 0 0 20px var(--accent-soft);
            }}

            .flow-wire {{
                position: relative;
                width: 30px;
                height: 2px;
                background: var(--border);
                overflow: hidden;
            }}

            .flow-spark {{
                position: absolute;
                top: 0;
                width: 14px;
                height: 2px;
                background: var(--accent);
                animation: sparkTravel 1.8s linear infinite;
            }}

            .flow-spark.delay {{
                animation-delay: 0.9s;
            }}

            /* Animated Visual 3: MCP Analytics Bars */
            .art-mcp {{
                display: flex;
                flex-direction: column;
                align-items: center;
                gap: 0.55rem;
                margin-top: 16px;
            }}

            .mcp-bars {{
                display: flex;
                align-items: flex-end;
                gap: 0.55rem;
                height: 82px;
            }}

            .mcp-bar {{
                width: 19px;
                border-radius: 6px 6px 2px 2px;
                background: var(--surface);
                border: 1px solid var(--border);
                transform-origin: bottom;
                animation: barBreathe 2.8s ease-in-out infinite;
            }}

            .mcp-bar.accent {{
                background: var(--accent);
                border-color: var(--accent);
            }}

            .mcp-bar.b1 {{ height: 38px; animation-delay: 0.0s; }}
            .mcp-bar.b2 {{ height: 56px; animation-delay: 0.25s; }}
            .mcp-bar.b3 {{ height: 78px; animation-delay: 0.5s; }}
            .mcp-bar.b4 {{ height: 48px; animation-delay: 0.75s; }}
            .mcp-bar.b5 {{ height: 68px; animation-delay: 1.0s; }}

            .mcp-caption {{
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.64rem;
                letter-spacing: 0.06em;
                color: var(--muted);
            }}

            /* Project Body & Case Study Flow */
            .project-body {{
                padding: 1.45rem;
            }}

            .project-cat-label {{
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.72rem;
                text-transform: uppercase;
                letter-spacing: 0.08em;
                color: var(--accent);
                margin-bottom: 0.4rem;
            }}

            .project-title {{
                font-family: 'Fraunces', Georgia, serif;
                font-size: 1.24rem;
                font-weight: 600;
                color: var(--text);
                margin: 0 0 0.45rem 0;
                line-height: 1.28;
            }}

            .project-tagline {{
                font-size: 0.88rem;
                color: var(--muted);
                line-height: 1.55;
                margin: 0 0 1.05rem 0;
            }}

            .case-flow {{
                display: flex;
                flex-direction: column;
                gap: 0.65rem;
                margin-bottom: 1.05rem;
                padding-left: 0.8rem;
                border-left: 2px solid var(--border);
            }}

            .case-step {{
                font-size: 0.83rem;
                line-height: 1.52;
                color: var(--muted);
            }}

            .case-tag {{
                display: inline-block;
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.68rem;
                font-weight: 600;
                text-transform: uppercase;
                letter-spacing: 0.04em;
                color: var(--accent);
                margin-right: 0.35rem;
            }}

            .mini-pills {{
                display: flex;
                flex-wrap: wrap;
                gap: 0.38rem;
                margin-bottom: 1.15rem;
            }}

            .mini-pill {{
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.7rem;
                padding: 0.22rem 0.52rem;
                border-radius: 6px;
                background: var(--surface-alt);
                color: var(--muted);
                border: 1px solid var(--border);
            }}

            .project-cta-row {{
                display: flex;
                gap: 0.6rem;
                flex-wrap: wrap;
            }}

            .proj-btn-live {{
                flex: 1;
                text-align: center;
                padding: 0.58rem 0.8rem;
                border-radius: 9px;
                background: var(--accent);
                color: var(--accent-text) !important;
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.76rem;
                font-weight: 600;
                text-decoration: none !important;
                transition: opacity 0.2s ease, transform 0.2s ease;
            }}

            .proj-btn-live:hover {{
                opacity: 0.92;
                transform: translateY(-1px);
            }}

            .proj-btn-code {{
                flex: 1;
                text-align: center;
                padding: 0.58rem 0.8rem;
                border-radius: 9px;
                background: var(--surface-alt);
                color: var(--text) !important;
                border: 1px solid var(--border);
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.76rem;
                font-weight: 500;
                text-decoration: none !important;
                transition: border-color 0.2s ease, color 0.2s ease;
            }}

            .proj-btn-code:hover {{
                border-color: var(--border-hover);
                color: var(--accent) !important;
            }}

            /* Experience & Education Timelines */
            .timeline {{
                position: relative;
                padding-left: 1.8rem;
                border-left: 2px solid var(--border);
                display: flex;
                flex-direction: column;
                gap: 1.35rem;
            }}

            .timeline-item {{
                position: relative;
                background: var(--surface);
                border: 1px solid var(--border);
                border-radius: var(--radius);
                padding: 1.4rem 1.55rem;
                transition: border-color 0.2s ease;
            }}

            .timeline-item:hover {{
                border-color: var(--border-hover);
            }}

            .timeline-dot {{
                position: absolute;
                left: -2.28rem;
                top: 1.6rem;
                width: 12px;
                height: 12px;
                border-radius: 50%;
                background: var(--accent);
                border: 3px solid var(--bg);
            }}

            .timeline-meta {{
                display: flex;
                justify-content: space-between;
                flex-wrap: wrap;
                gap: 0.5rem;
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.78rem;
                color: var(--accent);
                margin-bottom: 0.35rem;
            }}

            .timeline-role {{
                font-size: 1.1rem;
                font-weight: 700;
                color: var(--text);
                margin: 0 0 0.2rem 0;
            }}

            .timeline-org {{
                font-size: 0.91rem;
                color: var(--muted);
                margin: 0 0 0.7rem 0;
            }}

            .timeline-summary {{
                font-size: 0.92rem;
                color: var(--muted);
                line-height: 1.62;
                margin: 0;
            }}

            .timeline-bullets {{
                margin: 0.85rem 0 0 0;
                padding-left: 1.15rem;
                display: flex;
                flex-direction: column;
                gap: 0.5rem;
            }}

            .timeline-bullets li {{
                font-size: 0.88rem;
                line-height: 1.58;
                color: var(--muted);
            }}

            .edu-metrics {{
                display: flex;
                flex-wrap: wrap;
                gap: 0.45rem;
                margin-top: 0.8rem;
            }}

            .edu-chip {{
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.73rem;
                padding: 0.26rem 0.6rem;
                border-radius: 7px;
                background: var(--accent-soft);
                color: var(--accent);
                border: 1px solid var(--border-hover);
            }}

            /* Verified Credential & Education Proof Cards (Image + PDF Support) */
            .cert-card {{
                background: var(--surface);
                border: 1px solid var(--border);
                border-radius: var(--radius);
                overflow: hidden;
                transition: transform 0.3s cubic-bezier(0.22, 1, 0.36, 1), border-color 0.25s ease, box-shadow 0.3s ease;
                margin-bottom: 0.8rem;
            }}

            .cert-card:hover {{
                transform: translateY(-5px);
                border-color: var(--border-hover);
                box-shadow: var(--shadow);
            }}

            .cert-img-wrap {{
                background: var(--surface-alt);
                padding: 0.75rem;
                border-bottom: 1px solid var(--border);
                height: 255px;
                display: flex;
                align-items: center;
                justify-content: center;
                overflow: hidden;
            }}

            .cert-img-wrap img {{
                max-width: 100%;
                max-height: 100%;
                width: auto;
                height: auto;
                object-fit: contain;
                border-radius: 9px;
                display: block;
                border: 1px solid var(--border);
                box-shadow: 0 8px 20px rgba(0, 0, 0, 0.14);
            }}

            .cert-pdf-frame {{
                width: 100%;
                height: 100%;
                border: 1px solid var(--border);
                border-radius: 9px;
                background: #FFFFFF;
            }}

            .cert-placeholder {{
                padding: 1.8rem 1rem;
                text-align: center;
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.78rem;
                color: var(--muted);
                border: 1px dashed var(--border-hover);
                border-radius: 10px;
            }}

            .cert-body {{
                padding: 1.25rem 1.35rem;
            }}

            .cert-kicker {{
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.7rem;
                color: var(--accent);
                text-transform: uppercase;
                letter-spacing: 0.06em;
                margin-bottom: 0.35rem;
            }}

            .cert-title {{
                font-family: 'Fraunces', Georgia, serif;
                font-size: 1.1rem;
                font-weight: 600;
                color: var(--text);
                margin: 0 0 0.35rem 0;
                line-height: 1.3;
            }}

            .cert-meta {{
                font-size: 0.84rem;
                color: var(--muted);
                line-height: 1.5;
                margin: 0 0 0.55rem 0;
            }}

            .cert-sign {{
                font-size: 0.78rem;
                color: var(--muted);
                line-height: 1.48;
                padding-top: 0.6rem;
                border-top: 1px solid var(--border);
                margin: 0;
            }}

            /* Services Grid */
            .services-grid {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(240px, 1fr));
                gap: 1.15rem;
            }}

            .service-card {{
                background: var(--surface);
                border: 1px solid var(--border);
                border-radius: var(--radius);
                padding: 1.45rem;
                display: flex;
                flex-direction: column;
                justify-content: space-between;
                transition: transform 0.22s ease, border-color 0.22s ease;
            }}

            .service-card:hover {{
                transform: translateY(-4px);
                border-color: var(--border-hover);
            }}

            .service-num {{
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.78rem;
                color: var(--accent);
                margin-bottom: 0.65rem;
            }}

            .service-title {{
                font-size: 1.08rem;
                font-weight: 700;
                color: var(--text);
                margin: 0 0 0.55rem 0;
            }}

            .service-desc {{
                font-size: 0.9rem;
                line-height: 1.6;
                color: var(--muted);
                margin: 0 0 1rem 0;
            }}

            .service-deliv {{
                font-family: 'JetBrains Mono', monospace;
                font-size: 0.76rem;
                color: var(--accent);
                padding-top: 0.75rem;
                border-top: 1px solid var(--border);
            }}

            /* Official Recommendation Card */
            .testimonial-grid {{
                display: grid;
                grid-template-columns: repeat(auto-fit, minmax(300px, 1fr));
                gap: 1.25rem;
            }}

            .quote-card {{
                background: var(--surface);
                border: 1px solid var(--border);
                border-left: 3px solid var(--accent);
                border-radius: var(--radius);
                padding: 1.75rem 1.85rem;
            }}

            .quote-mark {{
                font-family: 'Fraunces', Georgia, serif;
                font-size: 2.6rem;
                line-height: 1;
                color: var(--accent);
                margin-bottom: 0.35rem;
            }}

            .quote-text {{
                font-size: 1rem;
                line-height: 1.75;
                color: var(--text);
                margin: 0 0 1.25rem 0;
            }}

            .quote-author {{
                font-weight: 700;
                font-size: 0.95rem;
                color: var(--text);
            }}

            .quote-role {{
                font-size: 0.84rem;
                color: var(--muted);
                margin-top: 0.2rem;
            }}

            /* Contact Panel */
            .contact-card {{
                background: var(--surface);
                border: 1px solid var(--border);
                border-radius: var(--radius);
                padding: 1.6rem;
                height: 100%;
            }}

            .social-link {{
                display: flex;
                align-items: center;
                justify-content: space-between;
                padding: 0.8rem 1rem;
                margin-bottom: 0.7rem;
                border-radius: 10px;
                background: var(--surface-alt);
                border: 1px solid var(--border);
                color: var(--text) !important;
                text-decoration: none !important;
                font-size: 0.92rem;
                font-weight: 500;
                transition: border-color 0.2s ease, transform 0.2s ease;
            }}

            .social-link:hover {{
                border-color: var(--border-hover);
                transform: translateX(3px);
            }}

            /* Streamlit Native Widget Overrides */
            div.stButton > button, div.stDownloadButton > button {{
                background-color: var(--surface) !important;
                color: var(--text) !important;
                border: 1px solid var(--border) !important;
                border-radius: 10px !important;
                font-weight: 600 !important;
                transition: all 0.2s ease !important;
            }}

            div.stButton > button:hover, div.stDownloadButton > button:hover {{
                border-color: var(--accent) !important;
                color: var(--accent) !important;
            }}

            div[data-testid="stForm"] {{
                background: var(--surface);
                border: 1px solid var(--border);
                border-radius: var(--radius);
                padding: 1.4rem;
            }}

            /* Footer */
            .site-footer {{
                margin-top: 4.5rem;
                padding-top: 1.8rem;
                border-top: 1px solid var(--border);
                display: flex;
                justify-content: space-between;
                align-items: center;
                flex-wrap: wrap;
                gap: 1rem;
                font-size: 0.86rem;
                color: var(--muted);
            }}

            .site-footer a {{
                color: var(--muted);
                text-decoration: none;
            }}

            .site-footer a:hover {{
                color: var(--accent);
            }}

            /* Mobile & Tablet Responsiveness */
            @media (max-width: 768px) {{
                .about-grid {{
                    grid-template-columns: 1fr;
                }}
                .nav-bar {{
                    border-radius: var(--radius);
                    justify-content: center;
                }}
                .hero-wrap {{
                    padding-top: 1.2rem;
                }}
                .cert-img-wrap {{
                    height: 210px;
                }}
            }}
            </style>
            """
        )

    def render_navbar(self) -> None:
        col_nav, col_toggle = st.columns([6.5, 1.5], vertical_alignment="center")
        with col_nav:
            render_html(
                f"""
                <nav class="nav-bar" aria-label="Primary navigation">
                    <a class="nav-brand" href="#top">
                        <span class="brand-dot"></span>{html.escape(self.cfg.name)}
                    </a>
                    <div class="nav-links">
                        <a href="#about">About</a>
                        <a href="#skills">Skills</a>
                        <a href="#projects">Work</a>
                        <a href="#experience">Experience</a>
                        <a href="#education">Education</a>
                        <a href="#certifications">Certifications</a>
                        <a href="#contact">Contact</a>
                    </div>
                </nav>
                """
            )
        with col_toggle:
            next_label = "☀ Light" if st.session_state.theme == "dark" else "☾ Dark"
            if st.button(next_label, use_container_width=True, key="theme_toggle"):
                st.session_state.theme = (
                    "light" if st.session_state.theme == "dark" else "dark"
                )
                st.rerun()

    def render_hero(self) -> None:
        c = self.cfg
        render_html(
            f"""
            <header id="top" class="hero-wrap fade-in">
                <div class="availability-pill">
                    <span class="pulse-dot"></span>
                    {html.escape(c.availability_badge)}
                </div>
                <h1 class="hero-name">{html.escape(c.name)}</h1>
                <p class="hero-title">{html.escape(c.title)}</p>
                <p class="hero-pitch">{html.escape(c.one_line_pitch)}</p>
                <div class="cta-row">
                    <a class="btn-primary" href="#projects">View My Work ↓</a>
                    <a class="btn-secondary" href="#contact">Hire Me / Contact</a>
                    <a class="btn-secondary" href="{html.escape(c.github_url)}" target="_blank" rel="noopener">GitHub ↗</a>
                </div>
                <div class="hero-meta">
                    <span>◆ {html.escape(c.years_experience)} Experience</span>
                    <span>◆ {html.escape(c.location)}</span>
                </div>
            </header>
            """
        )

    def render_about(self) -> None:
        c = self.cfg
        paragraphs_html = "".join(f"<p>{html.escape(p)}</p>" for p in c.about_paragraphs)
        stats_html = "".join(
            f"""
            <div class="stat-card">
                <div class="stat-val">{html.escape(val)}</div>
                <div class="stat-lbl">{html.escape(lbl)}</div>
            </div>
            """
            for val, lbl in c.quick_stats
        )

        render_html(
            f"""
            <section id="about" class="section-anchor fade-in">
                <div class="section-kicker">01 / About</div>
                <h2 class="section-heading">Logical thinking, built to ship.</h2>
            </section>
            <div class="about-grid fade-in">
                <div class="about-text">{paragraphs_html}</div>
                <div class="stat-stack">{stats_html}</div>
            </div>
            """
        )

    def render_skills(self) -> None:
        c = self.cfg
        cards_html = []
        for group in c.skill_groups:
            bars = "".join(
                f"""
                <div class="bar-item">
                    <div class="bar-head">
                        <span>{html.escape(skill_name)}</span>
                        <span class="font-mono" style="color:var(--muted);">{pct}%</span>
                    </div>
                    <div class="bar-track">
                        <div class="bar-fill" style="width:{pct}%;"></div>
                    </div>
                </div>
                """
                for skill_name, pct in group["items"]
            )
            cards_html.append(
                f"""
                <article class="skill-card">
                    <div class="skill-idx">{html.escape(group['index'])}</div>
                    <h3 class="skill-cat">{html.escape(group['category'])}</h3>
                    <p class="skill-desc">{html.escape(group['summary'])}</p>
                    {bars}
                </article>
                """
            )

        pills_html = "".join(
            f'<span class="tech-pill">{html.escape(tool)}</span>'
            for tool in c.tools_stack
        )

        render_html(
            f"""
            <section id="skills" class="section-anchor fade-in">
                <div class="section-kicker">02 / Capabilities</div>
                <h2 class="section-heading">Skills &amp; Production Stack</h2>
            </section>
            <div class="skills-grid fade-in">{''.join(cards_html)}</div>
            <div class="tools-box fade-in">
                <div class="tools-label">Languages, AI Frameworks &amp; Engineering Tools</div>
                <div class="pill-wrap">{pills_html}</div>
            </div>
            """
        )

    def _open_project_modal(self, project: Project) -> None:
        """Render full case-study details inside a native modal (or fallback expander)."""
        def _modal_body() -> None:
            st.caption(f"Project {project.number} · {project.category} · {project.status_badge}")
            st.markdown(f"**Problem**\n\n{project.problem}")
            st.markdown(f"**Approach**\n\n{project.approach}")
            st.markdown(f"**Result**\n\n{project.result}")
            if project.highlights:
                st.markdown("**Key Engineering Highlights**")
                for item in project.highlights:
                    st.markdown(f"- {item}")
            st.markdown("**Tech Stack:** " + " · ".join(f"`{t}`" for t in project.tech_stack))
            link_cols = st.columns(2)
            with link_cols[0]:
                if project.live_url:
                    st.link_button(
                        f"Open {project.live_label} ↗",
                        project.live_url,
                        use_container_width=True,
                        type="primary",
                    )
            with link_cols[1]:
                st.link_button(
                    "View Source on GitHub ↗",
                    project.github_url,
                    use_container_width=True,
                )

        if hasattr(st, "dialog"):
            @st.dialog(project.title, width="large")
            def _show_dialog() -> None:
                _modal_body()

            _show_dialog()
        else:
            with st.expander(f"Case Study Details — {project.title}", expanded=True):
                _modal_body()

    def render_projects(self) -> None:
        render_html(
            """
            <section id="projects" class="section-anchor fade-in">
                <div class="section-kicker">03 / Featured Work</div>
                <h2 class="section-heading">Selected AI &amp; Engineering Case Studies</h2>
                <p class="section-sub">
                    Three production-ready systems you can test live—spanning grounded RAG,
                    structured LLM routing, and secure Model Context Protocol tooling.
                </p>
            </section>
            """
        )

        cols = st.columns(len(self.cfg.projects), gap="medium")
        for idx, (col, project) in enumerate(zip(cols, self.cfg.projects), start=1):
            with col:
                visual_html = build_project_visual(project)
                tech_pills_html = "".join(
                    f'<span class="mini-pill">{html.escape(t)}</span>'
                    for t in project.tech_stack[:4]
                )
                live_btn_html = (
                    f'<a class="proj-btn-live" href="{html.escape(project.live_url)}" '
                    f'target="_blank" rel="noopener">{html.escape(project.live_label)} ↗</a>'
                    if project.live_url
                    else ""
                )
                render_html(
                    f"""
                    <article class="project-card fade-in stagger-{idx}">
                        {visual_html}
                        <div class="project-body">
                            <div class="project-cat-label">{html.escape(project.category)}</div>
                            <h3 class="project-title">{html.escape(project.title)}</h3>
                            <p class="project-tagline">{html.escape(project.tagline)}</p>
                            <div class="case-flow">
                                <div class="case-step">
                                    <span class="case-tag">Problem</span>{html.escape(project.problem)}
                                </div>
                                <div class="case-step">
                                    <span class="case-tag">Approach</span>{html.escape(project.approach)}
                                </div>
                                <div class="case-step">
                                    <span class="case-tag">Result</span>{html.escape(project.result)}
                                </div>
                            </div>
                            <div class="mini-pills">{tech_pills_html}</div>
                            <div class="project-cta-row">
                                {live_btn_html}
                                <a class="proj-btn-code" href="{html.escape(project.github_url)}" target="_blank" rel="noopener">GitHub ↗</a>
                            </div>
                        </div>
                    </article>
                    """
                )
                if st.button(
                    "Inspect Case Study →",
                    key=f"modal_{project.id}",
                    use_container_width=True,
                ):
                    self._open_project_modal(project)

    def _open_credential_modal(self, doc: CredentialDoc) -> None:
        """Display full-resolution verified image OR Chrome-safe PDF preview + download."""
        resolved = resolve_asset_path(doc.file_path)

        def _body() -> None:
            st.caption(f"{doc.issuer} · {doc.date}")
            if resolved is not None:
                is_pdf = resolved.suffix.lower() == ".pdf"
                if is_pdf:
                    png_bytes = render_pdf_preview_png(str(resolved), scale=2.4)
                    if png_bytes is not None:
                        st.image(png_bytes, use_container_width=True)
                    else:
                        render_pdfjs_viewer(resolved.read_bytes(), height=600)
                    st.write("")
                    st.download_button(
                        label="⬇ Download Official PDF",
                        data=resolved.read_bytes(),
                        file_name=resolved.name,
                        mime="application/pdf",
                        use_container_width=True,
                        key=f"dl_modal_{doc.id}",
                    )
                else:
                    st.image(str(resolved), use_container_width=True)
            else:
                st.info(
                    f"Place `{doc.file_path}` in your project root or `assets/` folder "
                    "to display this verified document here."
                )
            st.markdown(doc.description)
            st.caption(doc.signatories)

        if hasattr(st, "dialog"):
            @st.dialog(doc.title, width="large")
            def _dialog() -> None:
                _body()

            _dialog()
        else:
            with st.expander(doc.title, expanded=True):
                _body()

    def _render_credential_card(self, doc: CredentialDoc, stagger_idx: int = 1) -> None:
        """Reusable card renderer supporting Chrome-safe PDF previews and PNG/JPG images."""
        resolved = resolve_asset_path(doc.file_path)
        is_pdf = False

        if resolved is not None:
            is_pdf = resolved.suffix.lower() == ".pdf"
            if is_pdf:
                png_bytes = render_pdf_preview_png(str(resolved), scale=1.8)
                if png_bytes is not None:
                    png_uri = "data:image/png;base64," + base64.b64encode(png_bytes).decode("ascii")
                    preview_html = f'<img src="{png_uri}" alt="{html.escape(doc.title)}" />'
                else:
                    preview_html = (
                        f'<div class="cert-placeholder" style="flex-direction:column;gap:8px;">'
                        f'<span style="font-size:1.7rem;">📄</span>'
                        f'<strong>Verified Official PDF</strong>'
                        f'<span style="font-size:0.8rem;opacity:0.8;">'
                        f'{html.escape(resolved.name)} · Click below to view or download</span>'
                        f"</div>"
                    )
            else:
                uri, _ = encode_file_data_uri(resolved)
                preview_html = f'<img src="{uri}" alt="{html.escape(doc.title)}" />'
        else:
            preview_html = (
                f'<div class="cert-placeholder">'
                f"Add <strong>{html.escape(doc.file_path)}</strong> next to app.py "
                f"or inside assets/ to display this document."
                f"</div>"
            )

        render_html(
            f"""
            <article class="cert-card fade-in stagger-{stagger_idx}">
                <div class="cert-img-wrap">{preview_html}</div>
                <div class="cert-body">
                    <div class="cert-kicker">{html.escape(doc.badge)}</div>
                    <h3 class="cert-title">{html.escape(doc.title)}</h3>
                    <p class="cert-meta">{html.escape(doc.issuer)}</p>
                    <p class="cert-sign">{html.escape(doc.signatories)}</p>
                </div>
            </article>
            """
        )

        if resolved is not None and is_pdf:
            b1, b2 = st.columns(2)
            with b1:
                if st.button(doc.button_label, key=f"cred_{doc.id}", use_container_width=True):
                    self._open_credential_modal(doc)
            with b2:
                st.download_button(
                    label="⬇ PDF",
                    data=resolved.read_bytes(),
                    file_name=resolved.name,
                    mime="application/pdf",
                    use_container_width=True,
                    key=f"dl_card_{doc.id}",
                )
        else:
            if st.button(doc.button_label, key=f"cred_{doc.id}", use_container_width=True):
                self._open_credential_modal(doc)

    def render_experience(self) -> None:
        items_html = []
        for entry in self.cfg.experience:
            bullets_html = ""
            if entry.get("bullets"):
                li_tags = "".join(f"<li>{html.escape(b)}</li>" for b in entry["bullets"])
                bullets_html = f'<ul class="timeline-bullets">{li_tags}</ul>'

            items_html.append(
                f"""
                <div class="timeline-item">
                    <span class="timeline-dot"></span>
                    <div class="timeline-meta">
                        <span>{html.escape(entry['period'])}</span>
                        <span>{html.escape(entry['type'])}</span>
                    </div>
                    <h3 class="timeline-role">{html.escape(entry['role'])}</h3>
                    <div class="timeline-org">{html.escape(entry['organization'])}</div>
                    <p class="timeline-summary">{html.escape(entry['summary'])}</p>
                    {bullets_html}
                </div>
                """
            )

        render_html(
            f"""
            <section id="experience" class="section-anchor fade-in">
                <div class="section-kicker">04 / Experience</div>
                <h2 class="section-heading">Work &amp; Internship Timeline</h2>
            </section>
            <div class="timeline fade-in">{''.join(items_html)}</div>
            """
        )

    def render_education(self) -> None:
        render_html(
            """
            <section id="education" class="section-anchor fade-in">
                <div class="section-kicker">05 / Education</div>
                <h2 class="section-heading">Academic Background &amp; GIAIC Standing</h2>
            </section>
            """
        )

        col_edu, col_giaic = st.columns([1.35, 1], gap="large")
        with col_edu:
            edu_items = []
            for ed in self.cfg.education:
                metrics_html = ""
                if ed.get("metrics"):
                    chips = "".join(
                        f'<span class="edu-chip">{html.escape(m)}</span>'
                        for m in ed["metrics"]
                    )
                    metrics_html = f'<div class="edu-metrics">{chips}</div>'

                edu_items.append(
                    f"""
                    <div class="timeline-item">
                        <span class="timeline-dot"></span>
                        <div class="timeline-meta">
                            <span>{html.escape(ed['period'])}</span>
                            <span>{html.escape(ed['badge'])}</span>
                        </div>
                        <h3 class="timeline-role">{html.escape(ed['degree'])}</h3>
                        <div class="timeline-org">{html.escape(ed['institution'])}</div>
                        <p class="timeline-summary">{html.escape(ed['details'])}</p>
                        {metrics_html}
                    </div>
                    """
                )
            render_html(f'<div class="timeline fade-in">{"".join(edu_items)}</div>')

        with col_giaic:
            self._render_credential_card(self.cfg.giaic_doc, stagger_idx=2)

    def render_certifications(self) -> None:
        render_html(
            """
            <section id="certifications" class="section-anchor fade-in">
                <div class="section-kicker">06 / Certifications &amp; Verified Documents</div>
                <h2 class="section-heading">Certificates &amp; Official Recommendation</h2>
                <p class="section-sub">
                    Verified credentials from Panaversity, Alphatron Technologies, and MMSE Lab
                    at NED University—open any document in full view or download the official PDF.
                </p>
            </section>
            """
        )

        cert_cols = st.columns(len(self.cfg.certifications), gap="medium")
        for idx, (col, doc) in enumerate(zip(cert_cols, self.cfg.certifications), start=1):
            with col:
                self._render_credential_card(doc, stagger_idx=idx)

    def render_services(self) -> None:
        cards_html = "".join(
            f"""
            <article class="service-card">
                <div>
                    <div class="service-num">{html.escape(s['number'])}</div>
                    <h3 class="service-title">{html.escape(s['title'])}</h3>
                    <p class="service-desc">{html.escape(s['description'])}</p>
                </div>
                <div class="service-deliv">→ {html.escape(s['deliverable'])}</div>
            </article>
            """
            for s in self.cfg.services
        )
        render_html(
            f"""
            <section id="services" class="section-anchor fade-in">
                <div class="section-kicker">07 / Capabilities &amp; Offerings</div>
                <h2 class="section-heading">What I Build for Teams</h2>
            </section>
            <div class="services-grid fade-in">{cards_html}</div>
            """
        )

    def render_testimonials(self) -> None:
        if not self.cfg.show_testimonials:
            return
        cards_html = "".join(
            f"""
            <blockquote class="quote-card" style="margin:0;">
                <div class="quote-mark">“</div>
                <p class="quote-text">{html.escape(t['quote'])}</p>
                <div class="quote-author">{html.escape(t['author'])}</div>
                <div class="quote-role">{html.escape(t['role'])}</div>
            </blockquote>
            """
            for t in self.cfg.testimonials
        )
        render_html(
            f"""
            <section id="testimonials" class="section-anchor fade-in">
                <div class="section-kicker">08 / Official Endorsement</div>
                <h2 class="section-heading">Recommendation from Internship Leadership</h2>
            </section>
            <div class="testimonial-grid fade-in">{cards_html}</div>
            """
        )

    def render_contact(self) -> None:
        c = self.cfg
        render_html(
            """
            <section id="contact" class="section-anchor fade-in">
                <div class="section-kicker">09 / Contact</div>
                <h2 class="section-heading">Let’s Build Something Useful</h2>
            </section>
            """
        )

        col_info, col_form = st.columns([1, 1.35], gap="large")

        with col_info:
            render_html(
                f"""
                <div class="contact-card">
                    <h3 style="margin:0 0 0.6rem 0;font-size:1.15rem;color:var(--text);">
                        Direct Links
                    </h3>
                    <p style="font-size:0.92rem;color:var(--muted);line-height:1.6;margin:0 0 1.25rem 0;">
                        Hiring for an AI Engineer or Associate Software Engineer role,
                        or want to discuss a project collaboration? Reach out directly below.
                    </p>
                    <a class="social-link" href="mailto:{html.escape(c.email)}">
                        <span>Email · {html.escape(c.email)}</span><span>↗</span>
                    </a>
                    <a class="social-link" href="tel:{html.escape(c.phone)}">
                        <span>Phone · {html.escape(c.phone)}</span><span>↗</span>
                    </a>
                    <a class="social-link" href="{html.escape(c.github_url)}" target="_blank" rel="noopener">
                        <span>GitHub · @AamnaAnsari</span><span>↗</span>
                    </a>
                </div>
                """
            )

        with col_form:
            with st.form("contact_form", clear_on_submit=True):
                sender_name = st.text_input("Your Name", placeholder="e.g. Sarah Khan")
                sender_email = st.text_input("Your Email", placeholder="sarah@company.com")
                inquiry_type = st.selectbox(
                    "What are you reaching out about?",
                    [
                        "Hiring / Full-Time Role",
                        "Internship / Entry-Level Opportunity",
                        "Project Collaboration",
                        "Other",
                    ],
                )
                message = st.text_area(
                    "Role or Project Details",
                    placeholder="Tell me briefly about the role, team, or problem you want to solve...",
                    height=130,
                )
                submitted = st.form_submit_button("Send Message →", use_container_width=True)

                if submitted:
                    email_ok = bool(re.match(r"^[^@\s]+@[^@\s]+\.[^@\s]+$", sender_email.strip()))
                    if not sender_name.strip() or not email_ok or not message.strip():
                        st.error("Please enter your name, a valid email address, and a short message.")
                    elif not c.formspree_endpoint.strip():
                        st.warning(
                            "Contact form email delivery is not connected yet. "
                            "Paste your Formspree endpoint URL into `formspree_endpoint` in `app.py`, "
                            f"or email me directly at {c.email}."
                        )
                    else:
                        with st.spinner("Sending your message..."):
                            ok, status_msg = send_via_formspree(
                                endpoint=c.formspree_endpoint,
                                sender_name=sender_name.strip(),
                                sender_email=sender_email.strip(),
                                inquiry_type=inquiry_type,
                                message=message.strip(),
                            )
                        if ok:
                            st.success(f"Thanks, {sender_name.strip()}! {status_msg}")
                        else:
                            st.error(f"{status_msg} ({c.email})")

    def render_footer(self) -> None:
        c = self.cfg
        render_html(
            f"""
            <footer class="site-footer">
                <div>© 2026 {html.escape(c.name)} · Built with Python &amp; Streamlit</div>
                <div style="display:flex;gap:1.25rem;">
                    <a href="mailto:{html.escape(c.email)}">Email</a>
                    <a href="{html.escape(c.github_url)}" target="_blank" rel="noopener">GitHub</a>
                    <a href="#top">Back to top ↑</a>
                </div>
            </footer>
            """
        )

    def run(self) -> None:
        self.configure_page()
        self.inject_styles_and_seo()
        self.render_navbar()
        self.render_hero()
        self.render_about()
        self.render_skills()
        self.render_projects()
        self.render_experience()
        self.render_education()
        self.render_certifications()
        self.render_services()
        self.render_testimonials()
        self.render_contact()
        self.render_footer()


# ==============================================================================
# 5. ENTRY POINT
# ==============================================================================
if __name__ == "__main__":
    PortfolioApp(PortfolioConfig()).run()