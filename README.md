# Mohammad Shadik — Portfolio & Shadik AI (Streamlit)

[![GitHub](https://img.shields.io/badge/GitHub-mdshadik1-8B5CF6?style=flat-square&logo=github)](https://github.com/mdshadik1)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Mohammad%20Shadik-3B82F6?style=flat-square&logo=linkedin)](https://www.linkedin.com/in/mohammad-shadik-178281278)
[![Email](https://img.shields.io/badge/Email-asifansari02431%40gmail.com-06B6D4?style=flat-square&logo=gmail)](mailto:asifansari02431@gmail.com)

A unified **Streamlit** personal portfolio and AI assistant for **Mohammad Shadik** (*Data Analyst | AI Automation Enthusiast*), ready for single-app deployment on **Streamlit Community Cloud**.

---

## Quick Links

- **GitHub Repository:** [github.com/mdshadik1/shadik-portfolio](https://github.com/mdshadik1/shadik-portfolio)
- **GitHub Profile:** [github.com/mdshadik1](https://github.com/mdshadik1)
- **LinkedIn:** [linkedin.com/in/mohammad-shadik-178281278](https://www.linkedin.com/in/mohammad-shadik-178281278)
- **Email:** [asifansari02431@gmail.com](mailto:asifansari02431@gmail.com)
- **Live Streamlit App:** *Add your deployed Streamlit Community Cloud URL here after deployment*

---

## Features

- **Unified Portfolio & AI Experience (`app.py`):** Seamless switcher between the full interactive portfolio and **Shadik AI** in one Streamlit app.
- **Futuristic Dark Theme:** Deep navy and midnight purple gradients with electric blue, neon purple, cyan, and magenta highlights (`.streamlit/config.toml`).
- **Verified Portfolio Content:**
  - **About & Education:** B.Tech Bioinformatics, IILM University, Greater Noida (Expected Graduation: 2027).
  - **Technical Skills:** Python, SQL, MySQL, Pandas, NumPy, Matplotlib, Seaborn, Tableau, Excel, n8n, Google Gemini API, REST APIs, Git/GitHub.
  - **Featured Projects:**
    - [AI Data Analyst Agent](https://github.com/mdshadik1/AI-Data-Analyst-Agent)
    - [ThresholdLab (Experimentation Platform in a Box)](https://github.com/mdshadik1/thresholdproject)
    - [India Commerce Intelligence](https://github.com/mdshadik1/India-Commerce-Intelligence) *(Synthetic Dataset)*
  - **Internship Experience:** [Zidio Development — Data Science Intern (July 2025)](https://github.com/mdshadik1/zidio-internship) (*Stock Price Forecasting*).
  - **Achievements & Certifications:** AWS Student Brand / Campus Leader (`300+` students), Deloitte Data Analytics.
- **Integrated Shadik AI:** Powered by `google-genai` (`gemini-helium`) using the verified knowledge base in [`ai-assistant/portfolio_knowledge.py`](ai-assistant/portfolio_knowledge.py), with automatic Local FAQ fallback when no API key is set.

---

## Run Locally

```bash
# Using the existing virtual environment (or create a new one)
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt

# Optional: add your Gemini API key
cp .streamlit/secrets.toml.example .streamlit/secrets.toml
# Edit .streamlit/secrets.toml and set GEMINI_API_KEY

streamlit run app.py
```

---

## Deploy to Streamlit Community Cloud

1. Push this repository to [`github.com/mdshadik1/shadik-portfolio`](https://github.com/mdshadik1/shadik-portfolio).
2. Go to [share.streamlit.io](https://share.streamlit.io/) and click **New app**.
3. Select repository `mdshadik1/shadik-portfolio`, branch `main`, and **Main file path**: `app.py`.
4. Open **Advanced settings -> Secrets** and paste:
   ```toml
   GEMINI_API_KEY = "your_actual_gemini_api_key"
   GEMINI_MODEL = "gemini-helium"
   ```
5. Click **Deploy** and add your live URL to the **Quick Links** section above.
