"""
SHADIK AI — Personal Portfolio Assistant
Built with Python, Streamlit, and the Google Gemini API (google-genai SDK).
"""

import base64
import os
import sys
from pathlib import Path
import streamlit as st
from dotenv import load_dotenv

APP_DIR = Path(__file__).parent
if str(APP_DIR) not in sys.path:
    sys.path.insert(0, str(APP_DIR))

from portfolio_knowledge import (
    PORTFOLIO_DATA,
    SYSTEM_INSTRUCTION,
    build_knowledge_context,
    local_faq_fallback,
)

load_dotenv()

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

DEFAULT_MODEL = "gemini-helium"
MAX_INPUT_CHARS = 1500
PROFILE_IMAGE_PATH = Path(__file__).parent / "assets" / "profile.jpg"


@st.cache_data(show_spinner=False)
def get_profile_image_data_uri() -> str:
    """Return base64 data URI for the profile image if present."""
    if not PROFILE_IMAGE_PATH.exists():
        return ""
    encoded = base64.b64encode(PROFILE_IMAGE_PATH.read_bytes()).decode("ascii")
    return f"data:image/jpeg;base64,{encoded}"

st.set_page_config(
    page_title="Shadik AI — Personal Portfolio Assistant",
    page_icon="✨",
    layout="centered",
    initial_sidebar_state="collapsed",
)

# Premium Dark Theme Styling matching the React Portfolio
st.markdown(
    """
    <style>
    @import url('https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600&family=Space+Grotesk:wght@600;700&display=swap');

    .stApp {
        background-color: #08090D;
        color: #FFFFFF;
        font-family: 'Inter', sans-serif;
    }

    h1, h2, h3 {
        font-family: 'Space Grotesk', sans-serif;
    }

    .shadik-header {
        display: flex;
        align-items: center;
        gap: 1.25rem;
        background: linear-gradient(145deg, rgba(20, 23, 34, 0.92), rgba(16, 18, 26, 0.85));
        border: 1px solid rgba(139, 92, 246, 0.28);
        border-radius: 16px;
        padding: 1.35rem 1.6rem;
        margin-bottom: 1.25rem;
        box-shadow: 0 12px 36px -12px rgba(139, 92, 246, 0.22);
    }

    .shadik-avatar {
        width: 76px;
        height: 76px;
        border-radius: 14px;
        object-fit: cover;
        border: 1px solid rgba(139, 92, 246, 0.45);
        flex-shrink: 0;
        background: #0C0F17;
    }

    @media (max-width: 640px) {
        .shadik-header {
            gap: 0.9rem;
            padding: 1rem 1.15rem;
        }
        .shadik-avatar {
            width: 58px;
            height: 58px;
        }
    }

    .shadik-badge {
        display: inline-block;
        font-size: 0.72rem;
        font-weight: 600;
        letter-spacing: 0.08em;
        text-transform: uppercase;
        color: #C4B5FD;
        background: rgba(139, 92, 246, 0.14);
        border: 1px solid rgba(139, 92, 246, 0.35);
        padding: 0.25rem 0.65rem;
        border-radius: 999px;
        margin-bottom: 0.6rem;
    }

    .shadik-title {
        font-family: 'Space Grotesk', sans-serif;
        font-size: 1.9rem;
        font-weight: 700;
        margin: 0;
        background: linear-gradient(135deg, #FFFFFF 0%, #C4B5FD 50%, #60A5FA 100%);
        -webkit-background-clip: text;
        background-clip: text;
        color: transparent;
    }

    .shadik-subtitle {
        color: #A1A1AA;
        font-size: 0.95rem;
        margin-top: 0.25rem;
        margin-bottom: 0;
    }

    .welcome-card {
        background: #10121A;
        border: 1px solid rgba(255, 255, 255, 0.08);
        border-radius: 14px;
        padding: 1.25rem 1.5rem;
        margin-bottom: 1rem;
        color: #E4E4E7;
        line-height: 1.6;
    }

    div.stButton > button {
        background-color: #141722;
        color: #E4E4E7;
        border: 1px solid rgba(255, 255, 255, 0.1);
        border-radius: 10px;
        font-size: 0.85rem;
        transition: all 0.2s ease;
    }

    div.stButton > button:hover {
        border-color: rgba(139, 92, 246, 0.55);
        color: #FFFFFF;
        background-color: #1B1F2E;
    }

    [data-testid="stChatMessage"] {
        background-color: #10121A;
        border: 1px solid rgba(255, 255, 255, 0.06);
        border-radius: 14px;
        padding: 0.75rem 1rem;
    }
    </style>
    """,
    unsafe_allow_html=True,
)


def get_gemini_config() -> tuple[str, str]:
    """Read Gemini API key and model name securely from Streamlit secrets or environment."""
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

    return interaction.output_text or "I'm sorry, I couldn't generate a response. Please try rephrasing your question."


def handle_user_query(prompt: str, api_key: str, model_name: str) -> None:
    """Validate input, append user message, and generate either live Gemini or fallback FAQ response."""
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
                        reply = (
                            "I'm currently receiving too many requests (rate limit reached). "
                            "Please wait a moment and try again."
                        )
                    else:
                        reply = (
                            f"I encountered a Gemini API error ({status or 'unknown'}). "
                            "Please check your API configuration or try again shortly."
                        )
                else:
                    reply = (
                        "I ran into a temporary connection issue while reaching Gemini. "
                        "Please try again in a moment."
                    )

        st.markdown(reply)
        st.session_state.messages.append({"role": "assistant", "content": reply})


# Initialize session state
if "messages" not in st.session_state:
    st.session_state.messages = []
if "last_interaction_id" not in st.session_state:
    st.session_state.last_interaction_id = None

api_key, model_name = get_gemini_config()

# Header
profile_data_uri = get_profile_image_data_uri()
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
            <span class="shadik-badge">Virtual Portfolio Representative</span>
            <h1 class="shadik-title">SHADIK AI</h1>
            <p class="shadik-subtitle">Your Personal Portfolio Assistant.</p>
        </div>
    </div>
    """,
    unsafe_allow_html=True,
)

# Sidebar with Quick Links & Controls
with st.sidebar:
    if PROFILE_IMAGE_PATH.exists():
        st.image(str(PROFILE_IMAGE_PATH), width=110)
    st.markdown("### Mohammad Shadik")
    st.caption("Data Analyst | AI Automation Enthusiast")
    st.markdown(f"- [GitHub]({PORTFOLIO_DATA['links']['github']})")
    st.markdown(f"- [LinkedIn]({PORTFOLIO_DATA['links']['linkedin']})")
    st.markdown(f"- [Email](mailto:{PORTFOLIO_DATA['links']['email']})")
    st.markdown("#### Projects")
    st.markdown("- [AI Data Analyst Agent](https://github.com/mdshadik1/AI-Data-Analyst-Agent)")
    st.markdown("- [ThresholdLab](https://github.com/mdshadik1/thresholdproject)")
    st.markdown("- [India Commerce Intelligence](https://github.com/mdshadik1/India-Commerce-Intelligence)")
    st.markdown("- [Zidio Stock Price Forecasting](https://github.com/mdshadik1/zidio-internship)")
    st.divider()
    if api_key:
        st.success(f"Live Gemini AI Active (`{model_name}`)")
    else:
        st.warning("Local FAQ Mode (API Key Missing)")
    if st.button("Clear Conversation", use_container_width=True):
        st.session_state.messages = []
        st.session_state.last_interaction_id = None
        st.rerun()

# Setup notice when API key is missing
if not api_key:
    st.info(
        "**Gemini API key not configured.** Running in **Local FAQ Mode** using verified portfolio data. "
        "To enable live Gemini responses, set `GEMINI_API_KEY` in `ai-assistant/.env` locally "
        "or in Streamlit Community Cloud Secrets."
    )

# Welcome Screen when chat is empty
if not st.session_state.messages:
    st.markdown(
        """
        <div class="welcome-card">
            <p style="font-size: 1.15rem; font-weight: 600; margin-bottom: 0.6rem;">Hey there! 👋</p>
            <p style="margin-bottom: 0.6rem;">
                I'm Shadik AI, your virtual guide to Mohammad Shadik's portfolio.
            </p>
            <p style="margin-bottom: 0.6rem;">
                I can help you explore his background, technical skills, projects, internship and achievements.
            </p>
            <p style="margin-bottom: 0; color: #C4B5FD; font-weight: 500;">
                What would you like to know?
            </p>
        </div>
        """,
        unsafe_allow_html=True,
    )

    st.caption("Suggested questions:")
    col1, col2 = st.columns(2)
    queued_question = None
    for idx, question in enumerate(SUGGESTED_QUESTIONS):
        target_col = col1 if idx % 2 == 0 else col2
        if target_col.button(question, key=f"suggest_{idx}", use_container_width=True):
            queued_question = question

    if queued_question:
        handle_user_query(queued_question, api_key, model_name)
        st.rerun()
else:
    # Top bar clear button when conversation has started
    _, right_col = st.columns([4, 1.5])
    if right_col.button("Clear Chat", use_container_width=True):
        st.session_state.messages = []
        st.session_state.last_interaction_id = None
        st.rerun()

# Render conversation history
for msg in st.session_state.messages:
    with st.chat_message(msg["role"]):
        st.markdown(msg["content"])

# Chat input
if prompt := st.chat_input("Ask about Mohammad Shadik's skills, projects, or experience..."):
    handle_user_query(prompt, api_key, model_name)
