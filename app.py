"""
Mohammad Shadik — Unified Personal Portfolio & Shadik AI
Single Streamlit application for Streamlit Community Cloud.
Reuses verified knowledge base and Gemini integration from ai-assistant/.
"""

from __future__ import annotations

import base64
import os
import sys
from pathlib import Path

import streamlit as st
from dotenv import load_dotenv
from google import genai
from google.genai import errors as genai_errors

# Reuse existing ai-assistant knowledge module without duplicating data
ROOT_DIR = Path(__file__).parent
AI_ASSISTANT_DIR = ROOT_DIR / "ai-assistant"
if str(AI_ASSISTANT_DIR) not in sys.path:
    sys.path.insert(0, str(AI_ASSISTANT_DIR))

from portfolio_knowledge import (  # noqa: E402
    PORTFOLIO_DATA,
    SYSTEM_INSTRUCTION,
    build_knowledge_context,
    local_faq_fallback,
)

load_dotenv()
load_dotenv(AI_ASSISTANT_DIR / ".env")

DEFAULT_MODEL = "gemini-helium"
MAX_INPUT_CHARS = 1500

SUGGESTED_QUESTIONS = [
    "Who is Mohammad Shadik?",
    "Tell me about his technical skills.",
    "Explain the AI Data Analyst Agent.",
    "What is ThresholdLab?",
    "Explain India Commerce Intelligence.",
    "Tell me about his internship.",
    "What are his achievements?",
    "How can I contact him?",
]

SKILL_ACCENTS = {
    "Programming & Data Analysis": ("#22D3EE", "rgba(34, 211, 238, 0.14)", "rgba(34, 211, 238, 0.38)"),
    "Database": ("#60A5FA", "rgba(59, 130, 246, 0.14)", "rgba(59, 130, 246, 0.38)"),
    "Business Intelligence": ("#C084FC", "rgba(168, 85, 247, 0.14)", "rgba(168, 85, 247, 0.38)"),
    "AI & Automation": ("#F472B6", "rgba(236, 72, 153, 0.14)", "rgba(236, 72, 153, 0.38)"),
    "Development Tools": ("#2DD4BF", "rgba(45, 212, 191, 0.14)", "rgba(45, 212, 191, 0.38)"),
}

st.set_page_config(
    page_title="Mohammad Shadik — Portfolio & Shadik AI",
    page_icon="✨",
    layout="wide",
    initial_sidebar_state="collapsed",
)


def get_profile_image_path() -> Path | None:
    """Locate the verified dot-matrix profile image."""
    for candidate in (
        AI_ASSISTANT_DIR / "assets" / "profile.jpg",
        ROOT_DIR / "frontend" / "src" / "assets" / "profile.jpg",
    ):
        if candidate.exists():
            return candidate
    return None


def get_profile_image_data_uri() -> str:
    """Return base64 data URI for the profile image if available."""
    img_path = get_profile_image_path()
    if not img_path:
        return ""
    encoded = base64.b64encode(img_path.read_bytes()).decode("ascii")
    return f"data:image/jpeg;base64,{encoded}"


def get_resume_path() -> Path | None:
    """Return resume PDF path if the user has added one."""
    for candidate in (ROOT_DIR / "resume.pdf", ROOT_DIR / "frontend" / "public" / "resume.pdf"):
        if candidate.exists():
            return candidate
    return None


def get_gemini_config() -> tuple[str, str]:
    """Read Gemini API key and model identifier securely from secrets or env."""
    api_key = ""
    model_name = DEFAULT_MODEL

    try:
        if "GEMINI_API_KEY" in st.secrets:
            api_key = str(st.secrets["GEMINI_API_KEY"]).strip()
        if "GEMINI_MODEL" in st.secrets and str(st.secrets["GEMINI_MODEL"]).strip():
            model_name = str(st.secrets["GEMINI_MODEL"]).strip()
    except Exception:
        pass

    if not api_key:
        api_key = os.getenv("GEMINI_API_KEY", "").strip()
    if os.getenv("GEMINI_MODEL", "").strip():
        model_name = os.getenv("GEMINI_MODEL", "").strip()

    return api_key, model_name


def generate_ai_response(user_prompt: str, api_key: str, model_name: str) -> str:
    """Call Google Gemini Interactions API with portfolio knowledge and conversation state."""
    client = genai.Client(api_key=api_key)
    knowledge_context = build_knowledge_context()
    full_system_instruction = f"{SYSTEM_INSTRUCTION}\n\n{knowledge_context}"

    kwargs = {
        "model": model_name,
        "system_instruction": full_system_instruction,
        "input": user_prompt,
    }
    prev_id = st.session_state.get("last_interaction_id")
    if prev_id:
        kwargs["previous_interaction_id"] = prev_id

    interaction = client.interactions.create(**kwargs)
    st.session_state.last_interaction_id = interaction.id
    return interaction.output_text or "I'm sorry, I couldn't generate a response. Please try rephrasing."


def handle_user_query(prompt: str, api_key: str, model_name: str) -> None:
    """Validate input, append user message, and generate Gemini or FAQ fallback reply."""
    cleaned = prompt.strip()
    if not cleaned:
        st.warning("Please enter a question before sending.")
        return
    if len(cleaned) > MAX_INPUT_CHARS:
        st.warning(f"Please keep your question under {MAX_INPUT_CHARS} characters.")
        return

    st.session_state.messages.append({"role": "user", "content": cleaned})
    with st.chat_message("user"):
        st.markdown(cleaned)

    with st.chat_message("assistant"):
        if not api_key:
            reply = local_faq_fallback(cleaned)
            st.markdown(reply)
            st.session_state.messages.append({"role": "assistant", "content": reply})
            return

        with st.spinner("Thinking..."):
            try:
                reply = generate_ai_response(cleaned, api_key, model_name)
            except genai_errors.APIError as err:
                status = getattr(err, "code", None)
                if status == 429:
                    reply = "Rate limit reached. Please wait a moment and try again."
                else:
                    reply = f"Gemini API error ({status or 'unknown'}). Please check your API key or try again."
            except Exception:
                reply = "Temporary connection issue while reaching Gemini. Please try again shortly."

        st.markdown(reply)
        st.session_state.messages.append({"role": "assistant", "content": reply})


def inject_styles() -> None:
    """Inject futuristic cyberpunk + SaaS dark gradient CSS."""
    st.markdown(
        """
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@600;700&display=swap');

        .stApp {
            background: radial-gradient(circle at 12% 10%, rgba(124, 58, 237, 0.22), transparent 36%),
                        radial-gradient(circle at 88% 18%, rgba(6, 182, 212, 0.18), transparent 38%),
                        radial-gradient(circle at 50% 85%, rgba(236, 72, 153, 0.12), transparent 42%),
                        linear-gradient(160deg, #070B19 0%, #110B29 48%, #09132E 100%);
            color: #FFFFFF;
            font-family: 'Inter', sans-serif;
        }

        .block-container {
            max-width: 1180px;
            padding-top: 1.5rem;
            padding-bottom: 3rem;
        }

        h1, h2, h3, h4 {
            font-family: 'Space Grotesk', sans-serif !important;
        }

        .hero-card {
            background: linear-gradient(135deg, rgba(19, 24, 54, 0.85), rgba(24, 15, 56, 0.82));
            border: 1px solid rgba(34, 211, 238, 0.28);
            border-radius: 24px;
            padding: 2.2rem;
            box-shadow: 0 20px 55px -20px rgba(139, 92, 246, 0.4);
            margin-bottom: 1.5rem;
        }

        .availability-pill {
            display: inline-block;
            padding: 0.35rem 0.9rem;
            border-radius: 999px;
            font-size: 0.78rem;
            font-weight: 600;
            color: #A5F3FC;
            background: rgba(6, 182, 212, 0.14);
            border: 1px solid rgba(34, 211, 238, 0.38);
            margin-bottom: 1rem;
        }

        .hero-name {
            font-family: 'Space Grotesk', sans-serif;
            font-size: 0.9rem;
            font-weight: 700;
            letter-spacing: 0.18em;
            text-transform: uppercase;
            color: #C4B5FD;
            margin-bottom: 0.5rem;
        }

        .hero-headline {
            font-family: 'Space Grotesk', sans-serif;
            font-size: clamp(1.9rem, 3.6vw, 3.1rem);
            font-weight: 700;
            line-height: 1.12;
            margin: 0.35rem 0 1rem 0;
            background: linear-gradient(135deg, #FFFFFF 0%, #E2D9F3 32%, #38BDF8 70%, #EC4899 100%);
            -webkit-background-clip: text;
            background-clip: text;
            color: transparent;
        }

        .hero-sub {
            color: rgba(226, 217, 243, 0.88);
            font-size: 1.04rem;
            line-height: 1.65;
            margin-bottom: 1.25rem;
        }

        .avatar-ring {
            display: inline-block;
            padding: 3px;
            border-radius: 24px;
            background: linear-gradient(135deg, #22D3EE, #3B82F6, #A855F7, #EC4899);
            box-shadow: 0 0 32px rgba(34, 211, 238, 0.25), 0 0 28px rgba(168, 85, 247, 0.3);
        }

        .avatar-ring img {
            display: block;
            width: 100%;
            max-width: 280px;
            border-radius: 21px;
            background: #0B0E1D;
        }

        .section-badge {
            display: inline-block;
            padding: 0.28rem 0.75rem;
            border-radius: 999px;
            font-size: 0.74rem;
            font-weight: 600;
            letter-spacing: 0.06em;
            text-transform: uppercase;
            color: #A5F3FC;
            background: rgba(6, 182, 212, 0.12);
            border: 1px solid rgba(34, 211, 238, 0.32);
            margin-bottom: 0.5rem;
        }

        .section-title {
            font-family: 'Space Grotesk', sans-serif;
            font-size: 1.85rem;
            font-weight: 700;
            margin: 0 0 0.4rem 0;
            background: linear-gradient(135deg, #FFFFFF 0%, #38BDF8 55%, #C084FC 100%);
            -webkit-background-clip: text;
            background-clip: text;
            color: transparent;
        }

        .glass-panel {
            background: linear-gradient(145deg, rgba(19, 24, 50, 0.8), rgba(16, 13, 42, 0.75));
            border: 1px solid rgba(168, 85, 247, 0.25);
            border-radius: 18px;
            padding: 1.35rem 1.5rem;
            margin-bottom: 1rem;
        }

        .pill {
            display: inline-block;
            padding: 0.28rem 0.7rem;
            margin: 0.2rem 0.28rem 0.2rem 0;
            border-radius: 8px;
            font-size: 0.78rem;
            font-weight: 500;
            color: #E2D9F3;
            background: rgba(9, 13, 32, 0.85);
            border: 1px solid rgba(168, 85, 247, 0.28);
        }

        .link-row a {
            display: inline-block;
            margin-right: 0.6rem;
            margin-top: 0.4rem;
            padding: 0.45rem 0.9rem;
            border-radius: 10px;
            font-size: 0.84rem;
            font-weight: 600;
            text-decoration: none;
            color: #FFFFFF;
            background: rgba(18, 23, 46, 0.9);
            border: 1px solid rgba(56, 189, 248, 0.35);
        }

        .link-row a:hover {
            border-color: #22D3EE;
            background: rgba(34, 211, 238, 0.16);
        }

        .shadik-header {
            display: flex;
            align-items: center;
            gap: 1.2rem;
            background: linear-gradient(135deg, rgba(20, 24, 54, 0.92), rgba(26, 15, 58, 0.88));
            border: 1px solid rgba(34, 211, 238, 0.35);
            border-radius: 18px;
            padding: 1.25rem 1.5rem;
            margin-bottom: 1.2rem;
            box-shadow: 0 12px 36px -12px rgba(139, 92, 246, 0.32);
        }

        .shadik-avatar {
            width: 72px;
            height: 72px;
            border-radius: 14px;
            object-fit: cover;
            border: 2px solid rgba(34, 211, 238, 0.6);
            flex-shrink: 0;
        }

        div.stButton > button {
            background: linear-gradient(135deg, rgba(20, 25, 54, 0.95), rgba(25, 16, 56, 0.95));
            color: #F3E8FF;
            border: 1px solid rgba(168, 85, 247, 0.38);
            border-radius: 12px;
            font-weight: 600;
            transition: all 0.2s ease;
        }

        div.stButton > button:hover {
            border-color: #22D3EE;
            color: #FFFFFF;
            box-shadow: 0 0 18px rgba(34, 211, 238, 0.25);
        }

        [data-testid="stChatMessage"] {
            background: rgba(16, 20, 44, 0.85);
            border: 1px solid rgba(168, 85, 247, 0.22);
            border-radius: 14px;
            padding: 0.75rem 1rem;
        }

        @media (max-width: 768px) {
            .hero-card {
                padding: 1.4rem;
            }
            .avatar-ring img {
                max-width: 210px;
                margin: 0 auto;
            }
        }
        </style>
        """,
        unsafe_allow_html=True,
    )


def render_portfolio_view(profile_data_uri: str) -> None:
    """Render the complete personal portfolio sections."""
    p = PORTFOLIO_DATA["personal"]
    links = PORTFOLIO_DATA["links"]

    # HERO SECTION
    hero_left, hero_right = st.columns([1.45, 1], gap="large")
    with hero_left:
        st.markdown(
            f"""
            <div class="hero-card">
                <span class="availability-pill">● Open to Internship &amp; Entry-Level Opportunities</span>
                <div class="hero-name">{p['name']} &bull; {p['title']}</div>
                <h1 class="hero-headline">Transforming Data Into Decisions. Building Intelligent Solutions.</h1>
                <p class="hero-sub">
                    I turn complex data into meaningful business insights and build intelligent automation solutions
                    that make decision-making smarter and faster.
                </p>
                <div class="link-row">
                    <a href="{links['github']}" target="_blank" rel="noopener noreferrer">GitHub ↗</a>
                    <a href="{links['linkedin']}" target="_blank" rel="noopener noreferrer">LinkedIn ↗</a>
                    <a href="mailto:{links['email']}">Email ✉</a>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

        cta1, cta2 = st.columns(2)
        with cta1:
            if st.button("✨ Talk to Shadik AI", use_container_width=True, key="hero_ai_btn"):
                st.session_state.active_view = "Shadik AI Assistant"
                st.rerun()
        with cta2:
            resume_path = get_resume_path()
            if resume_path:
                st.download_button(
                    "📄 Download Resume",
                    data=resume_path.read_bytes(),
                    file_name="Mohammad_Shadik_Resume.pdf",
                    mime="application/pdf",
                    use_container_width=True,
                )
            else:
                if st.button("📄 Download Resume", use_container_width=True, key="hero_resume_missing"):
                    st.info("Add your resume PDF at `resume.pdf` in the repository root to enable downloads.")

    with hero_right:
        if profile_data_uri:
            st.markdown(
                f"""
                <div style="display:flex; justify-content:center; align-items:center; padding-top:0.5rem;">
                    <div class="avatar-ring">
                        <img src="{profile_data_uri}" alt="{p['name']}" />
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.divider()

    # ABOUT & EDUCATION SECTION
    st.markdown('<span class="section-badge">About &amp; Education</span>', unsafe_allow_html=True)
    st.markdown('<h2 class="section-title">Analytical Thinking Meets Intelligent Automation</h2>', unsafe_allow_html=True)

    about_col, edu_col = st.columns([1.35, 1], gap="large")
    with about_col:
        interests_html = "".join(f'<span class="pill">{role}</span>' for role in p["career_interests"])
        st.markdown(
            f"""
            <div class="glass-panel">
                <p style="color:#E2D9F3; line-height:1.7; margin-bottom:1rem;">
                    {p['introduction']}
                </p>
                <p style="color:#E2D9F3; line-height:1.7; margin-bottom:1rem;">
                    My goal is to combine analytical thinking, technology and automation to solve real-world business problems.
                </p>
                <div style="font-size:0.75rem; font-weight:700; text-transform:uppercase; letter-spacing:0.08em; color:#22D3EE; margin-bottom:0.4rem;">
                    Career Interests
                </div>
                <div>{interests_html}</div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with edu_col:
        st.markdown(
            f"""
            <div class="glass-panel" style="border-color: rgba(34, 211, 238, 0.35);">
                <div style="font-size:0.75rem; font-weight:700; text-transform:uppercase; letter-spacing:0.08em; color:#C084FC;">
                    Education
                </div>
                <h3 style="color:#FFFFFF; margin:0.45rem 0 0.35rem 0; font-size:1.25rem;">
                    {p['education']}
                </h3>
                <p style="color:#38BDF8; font-weight:600; margin-bottom:0.4rem;">
                    {p['university']}
                </p>
                <p style="color:#E2D9F3; font-size:0.9rem; margin-bottom:0.75rem;">
                    Expected Graduation: <strong>{p['graduation_year']}</strong>
                </p>
                <p style="color:rgba(226, 217, 243, 0.72); font-size:0.82rem; line-height:1.55; margin:0;">
                    Combining computational life-science foundations with hands-on SQL, Python, Business Intelligence, and AI-assisted workflow automation.
                </p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.divider()

    # TECHNICAL SKILLS SECTION
    st.markdown('<span class="section-badge">Technical Stack</span>', unsafe_allow_html=True)
    st.markdown('<h2 class="section-title">Skills &amp; Technologies</h2>', unsafe_allow_html=True)

    skill_items = list(PORTFOLIO_DATA["skills"].items())
    for row_start in range(0, len(skill_items), 3):
        cols = st.columns(3, gap="medium")
        for col_idx, (cat, items) in enumerate(skill_items[row_start : row_start + 3]):
            accent, bg, border = SKILL_ACCENTS.get(cat, ("#A855F7", "rgba(168, 85, 247, 0.14)", "rgba(168, 85, 247, 0.35)"))
            pills_html = "".join(
                f'<span class="pill" style="border-color:{border}; background:{bg}; color:#FFFFFF;">{skill}</span>'
                for skill in items
            )
            with cols[col_idx]:
                st.markdown(
                    f"""
                    <div class="glass-panel" style="border-color:{border}; min-height: 175px;">
                        <h4 style="color:{accent}; margin:0 0 0.75rem 0; font-size:1.05rem;">{cat}</h4>
                        <div>{pills_html}</div>
                    </div>
                    """,
                    unsafe_allow_html=True,
                )

    st.divider()

    # FEATURED PROJECTS SECTION
    st.markdown('<span class="section-badge">Featured Work</span>', unsafe_allow_html=True)
    st.markdown('<h2 class="section-title">Featured Analytics &amp; AI Projects</h2>', unsafe_allow_html=True)

    proj_cols = st.columns(3, gap="medium")
    for idx, proj in enumerate(PORTFOLIO_DATA["projects"]):
        tech_html = "".join(f'<span class="pill">{t}</span>' for t in proj["technologies"])
        features_html = "".join(f"<li style='margin-bottom:0.3rem;'>{f}</li>" for f in proj["features"])
        synthetic_badge = (
            '<span style="display:inline-block; margin-left:0.4rem; padding:0.15rem 0.55rem; border-radius:999px; font-size:0.7rem; background:rgba(245,158,11,0.16); border:1px solid rgba(245,158,11,0.45); color:#FCD34D;">Synthetic Dataset</span>'
            if "India Commerce" in proj["name"]
            else ""
        )
        with proj_cols[idx]:
            st.markdown(
                f"""
                <div class="glass-panel" style="border-color:rgba(56,189,248,0.3); height:100%;">
                    <h3 style="color:#FFFFFF; margin:0 0 0.45rem 0; font-size:1.18rem;">
                        {proj['name']} {synthetic_badge}
                    </h3>
                    <p style="color:#E2D9F3; font-size:0.88rem; line-height:1.55;">
                        <strong>Problem:</strong> {proj['problem']}
                    </p>
                    <p style="color:rgba(226,217,243,0.85); font-size:0.86rem; line-height:1.55;">
                        <strong>Solution:</strong> {proj['how_it_works']}
                    </p>
                    <div style="margin:0.7rem 0;">{tech_html}</div>
                    <details style="margin-top:0.5rem; color:#C4B5FD; font-size:0.84rem;">
                        <summary style="cursor:pointer; font-weight:600; color:#38BDF8;">Key Features &amp; Value</summary>
                        <p style="margin-top:0.5rem; color:#E2D9F3;">{proj['business_value']}</p>
                        <ul style="padding-left:1.1rem; color:#E2D9F3;">{features_html}</ul>
                    </details>
                    <div class="link-row" style="margin-top:0.85rem;">
                        <a href="{proj['github']}" target="_blank" rel="noopener noreferrer">View GitHub ↗</a>
                    </div>
                </div>
                """,
                unsafe_allow_html=True,
            )

    st.divider()

    # INTERNSHIP EXPERIENCE, ACHIEVEMENTS & CERTIFICATIONS
    exp_col, ach_col = st.columns([1.25, 1], gap="large")
    with exp_col:
        st.markdown('<span class="section-badge">Experience</span>', unsafe_allow_html=True)
        st.markdown('<h2 class="section-title">Internship Experience</h2>', unsafe_allow_html=True)
        intern = PORTFOLIO_DATA["internship"]
        intern_bullets = "".join(f"<li style='margin-bottom:0.35rem;'>{h}</li>" for h in intern["highlights"])
        intern_tags = "".join(f'<span class="pill">{t}</span>' for t in intern["technologies"])
        st.markdown(
            f"""
            <div class="glass-panel" style="border-left: 3px solid #22D3EE;">
                <div style="display:flex; justify-content:space-between; flex-wrap:wrap; gap:0.5rem;">
                    <div>
                        <h3 style="color:#FFFFFF; margin:0; font-size:1.25rem;">{intern['role']}</h3>
                        <p style="color:#C084FC; font-weight:600; margin:0.2rem 0;">{intern['organization']}</p>
                    </div>
                    <span class="pill" style="border-color:rgba(34,211,238,0.45); color:#A5F3FC;">{intern['period']}</span>
                </div>
                <p style="color:#38BDF8; font-weight:600; margin:0.75rem 0 0.45rem 0;">
                    Project: {intern['project']}
                </p>
                <ul style="padding-left:1.15rem; color:#E2D9F3; font-size:0.9rem; line-height:1.55;">
                    {intern_bullets}
                </ul>
                <div style="margin-top:0.7rem;">{intern_tags}</div>
                <div class="link-row" style="margin-top:0.75rem;">
                    <a href="{intern['github']}" target="_blank" rel="noopener noreferrer">View GitHub ↗</a>
                </div>
            </div>
            """,
            unsafe_allow_html=True,
        )

    with ach_col:
        st.markdown('<span class="section-badge">Achievements &amp; Credentials</span>', unsafe_allow_html=True)
        st.markdown('<h2 class="section-title">Leadership &amp; Certifications</h2>', unsafe_allow_html=True)
        ach = PORTFOLIO_DATA["achievements"][0]
        ach_bullets = "".join(f"<li style='margin-bottom:0.3rem;'>{h}</li>" for h in ach["highlights"])
        cert = PORTFOLIO_DATA["certifications"][0]
        st.markdown(
            f"""
            <div class="glass-panel" style="border-color:rgba(236,72,153,0.35);">
                <div style="font-size:2.2rem; font-weight:700; font-family:'Space Grotesk',sans-serif; background:linear-gradient(135deg,#22D3EE,#C084FC); -webkit-background-clip:text; color:transparent;">
                    300+ Students
                </div>
                <h4 style="color:#FFFFFF; margin:0.2rem 0 0.5rem 0;">{ach['title']}</h4>
                <ul style="padding-left:1.15rem; color:#E2D9F3; font-size:0.88rem; margin-bottom:0;">
                    {ach_bullets}
                </ul>
            </div>
            <div class="glass-panel" style="border-color:rgba(45,212,191,0.35);">
                <div style="font-size:0.74rem; font-weight:700; text-transform:uppercase; letter-spacing:0.06em; color:#2DD4BF;">
                    Certification
                </div>
                <h4 style="color:#FFFFFF; margin:0.3rem 0 0.2rem 0;">{cert['title']}</h4>
                <p style="color:#38BDF8; font-size:0.88rem; margin:0;">Issued by {cert['issuer']}</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

    st.divider()

    # CONTACT & AI INVITATION SECTION
    st.markdown(
        f"""
        <div class="hero-card" style="text-align:center;">
            <span class="section-badge">Get In Touch</span>
            <h2 class="section-title" style="font-size:2rem;">Let's Build Something Meaningful Together.</h2>
            <p style="color:#E2D9F3; max-width:640px; margin:0.6rem auto 1.25rem auto; line-height:1.6;">
                I'm open to entry-level opportunities, internships, collaborations and interesting projects
                in Data Analytics, Data Engineering and AI Automation.
            </p>
            <div class="link-row">
                <a href="mailto:{links['email']}">📧 {links['email']}</a>
                <a href="{links['github']}" target="_blank" rel="noopener noreferrer">GitHub ↗</a>
                <a href="{links['linkedin']}" target="_blank" rel="noopener noreferrer">LinkedIn ↗</a>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )
    if st.button("🤖 Have Questions? Chat with Shadik AI Now", use_container_width=True, key="footer_ai_btn"):
        st.session_state.active_view = "Shadik AI Assistant"
        st.rerun()


def render_ai_view(profile_data_uri: str, api_key: str, model_name: str) -> None:
    """Render the integrated Shadik AI chat interface."""
    avatar_html = (
        f'<img src="{profile_data_uri}" alt="Mohammad Shadik" class="shadik-avatar" />'
        if profile_data_uri
        else ""
    )
    st.markdown(
        f"""
        <div class="shadik-header">
            {avatar_html}
            <div>
                <span class="section-badge" style="margin-bottom:0.35rem;">Virtual Portfolio Representative</span>
                <h1 class="section-title" style="margin:0;">SHADIK AI</h1>
                <p style="color:#E2D9F3; font-size:0.92rem; margin:0.2rem 0 0 0;">
                    Ask anything about Mohammad Shadik's background, skills, projects, internship, or contact info.
                </p>
            </div>
        </div>
        """,
        unsafe_allow_html=True,
    )

    if not api_key:
        st.info(
            "**Gemini API key not configured.** Running in **Local FAQ Mode** using verified portfolio data. "
            "Set `GEMINI_API_KEY` in `.streamlit/secrets.toml` (or Streamlit Community Cloud Secrets) for live Gemini responses."
        )

    if not st.session_state.messages:
        st.markdown(
            """
            <div class="glass-panel">
                <p style="font-size:1.1rem; font-weight:600; margin-bottom:0.5rem;">Hey there! 👋</p>
                <p style="color:#E2D9F3; margin-bottom:0.5rem;">
                    I'm Shadik AI, your virtual guide to Mohammad Shadik's portfolio.
                    I can help you explore his background, technical skills, projects, internship and achievements.
                </p>
                <p style="color:#38BDF8; font-weight:600; margin:0;">What would you like to know?</p>
            </div>
            """,
            unsafe_allow_html=True,
        )

        st.caption("Suggested questions:")
        col1, col2 = st.columns(2)
        queued = None
        for idx, question in enumerate(SUGGESTED_QUESTIONS):
            target_col = col1 if idx % 2 == 0 else col2
            if target_col.button(question, key=f"suggest_{idx}", use_container_width=True):
                queued = question
        if queued:
            handle_user_query(queued, api_key, model_name)
            st.rerun()
    else:
        _, clear_col = st.columns([4, 1.4])
        if clear_col.button("Clear Chat", use_container_width=True, key="clear_chat_top"):
            st.session_state.messages = []
            st.session_state.last_interaction_id = None
            st.rerun()

    for msg in st.session_state.messages:
        with st.chat_message(msg["role"]):
            st.markdown(msg["content"])

    if prompt := st.chat_input("Ask about Mohammad Shadik's skills, projects, internship, or contact..."):
        handle_user_query(prompt, api_key, model_name)


def main() -> None:
    inject_styles()

    if "active_view" not in st.session_state:
        st.session_state.active_view = "Portfolio"
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "last_interaction_id" not in st.session_state:
        st.session_state.last_interaction_id = None

    api_key, model_name = get_gemini_config()
    profile_data_uri = get_profile_image_data_uri()
    profile_path = get_profile_image_path()

    # Sidebar quick navigation & links
    with st.sidebar:
        if profile_path:
            st.image(str(profile_path), width=110)
        st.markdown("### Mohammad Shadik")
        st.caption("Data Analyst | AI Automation Enthusiast")
        links = PORTFOLIO_DATA["links"]
        st.markdown(f"- [GitHub]({links['github']})")
        st.markdown(f"- [LinkedIn]({links['linkedin']})")
        st.markdown(f"- [Email](mailto:{links['email']})")
        st.divider()
        if api_key:
            st.success(f"Gemini AI Active (`{model_name}`)")
        else:
            st.warning("Local FAQ Mode (API Key Missing)")
        if st.button("Clear AI Chat", use_container_width=True):
            st.session_state.messages = []
            st.session_state.last_interaction_id = None
            st.rerun()

    # Top Navigation Switcher
    nav_col1, nav_col2 = st.columns(2, gap="small")
    with nav_col1:
        if st.button(
            "🚀 Portfolio Overview" if st.session_state.active_view != "Portfolio" else "🚀 Portfolio Overview (Active)",
            use_container_width=True,
            key="nav_portfolio",
        ):
            st.session_state.active_view = "Portfolio"
            st.rerun()
    with nav_col2:
        if st.button(
            "🤖 Shadik AI Assistant"
            if st.session_state.active_view != "Shadik AI Assistant"
            else "🤖 Shadik AI Assistant (Active)",
            use_container_width=True,
            key="nav_ai",
        ):
            st.session_state.active_view = "Shadik AI Assistant"
            st.rerun()

    if st.session_state.active_view == "Portfolio":
        render_portfolio_view(profile_data_uri)
    else:
        render_ai_view(profile_data_uri, api_key, model_name)


if __name__ == "__main__":
    main()
