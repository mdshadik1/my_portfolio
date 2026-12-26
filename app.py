"""
Mohammad Shadik — Unified Interactive Portfolio & Shadik AI
Single Streamlit application for Streamlit Community Cloud.
"""

from __future__ import annotations

import base64
import os
import sys
from pathlib import Path

import streamlit as st
import streamlit.components.v1 as components
from dotenv import load_dotenv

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
from portfolio_ui import build_portfolio_html  # noqa: E402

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

st.set_page_config(
    page_title="Mohammad Shadik — Interactive Portfolio & Shadik AI",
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


@st.cache_data(show_spinner=False)
def get_profile_image_data_uri() -> str:
    """Return cached base64 data URI for the profile image if available."""
    img_path = get_profile_image_path()
    if not img_path:
        return ""
    encoded = base64.b64encode(img_path.read_bytes()).decode("ascii")
    return f"data:image/jpeg;base64,{encoded}"


@st.cache_data(show_spinner=False)
def get_cached_portfolio_html(profile_data_uri: str) -> str:
    """Cache rendered portfolio HTML across Streamlit reruns."""
    return build_portfolio_html(PORTFOLIO_DATA, profile_data_uri)


def get_resume_path() -> Path | None:
    """Return resume PDF path if available."""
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
    from google import genai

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
            except Exception as err:
                from google.genai import errors as genai_errors

                if isinstance(err, genai_errors.APIError):
                    status = getattr(err, "code", None)
                    if status == 429:
                        reply = "Rate limit reached. Please wait a moment and try again."
                    else:
                        reply = f"Gemini API error ({status or 'unknown'}). Please check your API key or try again."
                else:
                    reply = "Temporary connection issue while reaching Gemini. Please try again shortly."

        st.markdown(reply)
        st.session_state.messages.append({"role": "assistant", "content": reply})


def inject_shell_styles(is_portfolio: bool) -> None:
    """Hide default Streamlit chrome and style the unified shell."""
    padding_css = (
        "padding: 0.65rem 0 0 0 !important; max-width: 100% !important;"
        if is_portfolio
        else "padding: 1.25rem 1.5rem 3rem 1.5rem !important; max-width: 960px !important;"
    )
    st.markdown(
        f"""
        <style>
        @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@600;700&display=swap');

        #MainMenu, footer, header[data-testid="stHeader"] {{
            visibility: hidden;
            height: 0;
        }}

        .stApp {{
            background: linear-gradient(170deg, #070B19 0%, #110B29 50%, #091534 100%);
            color: #FFFFFF;
            font-family: 'Inter', sans-serif;
        }}

        .block-container {{
            {padding_css}
        }}

        div[data-testid="stHorizontalBlock"] {{
            max-width: 1180px;
            margin: 0 auto;
            padding: 0 1rem;
        }}

        div.stButton > button, div.stDownloadButton > button {{
            background: linear-gradient(135deg, rgba(20, 25, 56, 0.95), rgba(28, 16, 62, 0.95));
            color: #F3E8FF;
            border: 1px solid rgba(34, 211, 238, 0.38);
            border-radius: 12px;
            font-weight: 600;
            transition: all 0.2s ease;
        }}

        div.stButton > button:hover, div.stDownloadButton > button:hover {{
            border-color: #22D3EE;
            color: #FFFFFF;
            box-shadow: 0 0 22px rgba(34, 211, 238, 0.32);
        }}

        .shadik-header {{
            display: flex;
            align-items: center;
            gap: 1.2rem;
            background: linear-gradient(135deg, rgba(20, 24, 54, 0.92), rgba(26, 15, 58, 0.88));
            border: 1px solid rgba(34, 211, 238, 0.35);
            border-radius: 18px;
            padding: 1.25rem 1.5rem;
            margin: 0.75rem 0 1.25rem 0;
            box-shadow: 0 12px 36px -12px rgba(139, 92, 246, 0.32);
        }}

        .shadik-avatar {{
            width: 72px;
            height: 72px;
            border-radius: 14px;
            object-fit: cover;
            border: 2px solid rgba(34, 211, 238, 0.6);
            flex-shrink: 0;
        }}

        .ai-welcome {{
            background: linear-gradient(145deg, rgba(19, 24, 50, 0.85), rgba(16, 13, 42, 0.8));
            border: 1px solid rgba(168, 85, 247, 0.3);
            border-radius: 16px;
            padding: 1.25rem 1.5rem;
            margin-bottom: 1rem;
        }}

        [data-testid="stChatMessage"] {{
            background: rgba(16, 20, 44, 0.85);
            border: 1px solid rgba(168, 85, 247, 0.25);
            border-radius: 14px;
            padding: 0.75rem 1rem;
        }}

        iframe {{
            border: none !important;
            width: 100% !important;
            display: block;
        }}
        </style>
        """,
        unsafe_allow_html=True,
    )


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
                <div style="font-size:0.74rem; font-weight:700; letter-spacing:0.08em; text-transform:uppercase; color:#22D3EE; margin-bottom:0.25rem;">
                    Virtual Portfolio Representative
                </div>
                <h1 style="font-family:'Space Grotesk',sans-serif; font-size:1.75rem; margin:0; background:linear-gradient(135deg,#FFFFFF,#38BDF8,#C084FC); -webkit-background-clip:text; color:transparent;">
                    SHADIK AI
                </h1>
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
            <div class="ai-welcome">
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
    if "active_view" not in st.session_state:
        st.session_state.active_view = "Portfolio"
    if "messages" not in st.session_state:
        st.session_state.messages = []
    if "last_interaction_id" not in st.session_state:
        st.session_state.last_interaction_id = None

    is_portfolio = st.session_state.active_view == "Portfolio"
    inject_shell_styles(is_portfolio)

    api_key, model_name = get_gemini_config()
    profile_data_uri = get_profile_image_data_uri()
    resume_path = get_resume_path()

    # Top Mode Switcher + Resume Download
    c1, c2, c3 = st.columns([1.2, 1.2, 1], gap="small")
    with c1:
        if st.button(
            "🚀 Interactive Portfolio" if not is_portfolio else "🚀 Interactive Portfolio (Active)",
            use_container_width=True,
            key="nav_portfolio",
        ):
            st.session_state.active_view = "Portfolio"
            st.rerun()
    with c2:
        if st.button(
            "🤖 Shadik AI Assistant" if is_portfolio else "🤖 Shadik AI Assistant (Active)",
            use_container_width=True,
            key="nav_ai",
        ):
            st.session_state.active_view = "Shadik AI Assistant"
            st.rerun()
    with c3:
        if resume_path:
            st.download_button(
                "📄 Download Resume",
                data=resume_path.read_bytes(),
                file_name="Mohammad_Shadik_Resume.pdf",
                mime="application/pdf",
                use_container_width=True,
            )
        else:
            st.link_button(
                "💻 GitHub Profile",
                PORTFOLIO_DATA["links"]["github"],
                use_container_width=True,
            )

    if is_portfolio:
        portfolio_html = get_cached_portfolio_html(profile_data_uri)
        components.html(portfolio_html, height=4000, scrolling=True)
    else:
        render_ai_view(profile_data_uri, api_key, model_name)


if __name__ == "__main__":
    main()
