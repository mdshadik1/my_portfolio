# Mohammad Shadik — Personal Portfolio & Shadik AI

[![GitHub](https://img.shields.io/badge/GitHub-mdshadik1-8B5CF6?style=flat-square&logo=github)](https://github.com/mdshadik1)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Mohammad%20Shadik-3B82F6?style=flat-square&logo=linkedin)](https://www.linkedin.com/in/mohammad-shadik-178281278)
[![Email](https://img.shields.io/badge/Email-asifansari02431%40gmail.com-06B6D4?style=flat-square&logo=gmail)](mailto:asifansari02431@gmail.com)

A two-application personal portfolio ecosystem for **Mohammad Shadik** (*Data Analyst | AI Automation Enthusiast*), combining a futuristic interactive portfolio website with an AI-powered virtual portfolio representative.

---

## Quick Links

- **Repository:** [github.com/mdshadik1/my_portfolio](https://github.com/mdshadik1/my_portfolio)
- **GitHub Profile:** [github.com/mdshadik1](https://github.com/mdshadik1)
- **LinkedIn:** [linkedin.com/in/mohammad-shadik-178281278](https://www.linkedin.com/in/mohammad-shadik-178281278)
- **Email:** [asifansari02431@gmail.com](mailto:asifansari02431@gmail.com)
- **Live Portfolio (Vercel):** *Add your deployed Vercel URL here after deployment*
- **Live Shadik AI (Streamlit):** *Add your deployed Streamlit Community Cloud URL here after deployment*

---

## Applications Included

### 1. Personal Portfolio Website (`frontend/`)
Built with **React, Vite, Tailwind CSS, Framer Motion, and Lucide React**:
- **Futuristic Dark UI:** Deep navy and midnight purple layered gradients with electric blue, neon purple, cyan, and magenta highlights.
- **Interactive Experience:** Initial loading curtain, cursor-responsive ambient spotlight, active navbar section indicator, and accessible native `<dialog>` project detail modals.
- **Verified Sections:** Hero, About & Education (B.Tech Bioinformatics, IILM University, 2027), Skills, Featured Projects, Internship Timeline, Achievements (`300+` AWS Student Community), Certifications, and Contact.

### 2. Shadik AI — Virtual Portfolio Assistant (`ai-assistant/`)
Built with **Python, Streamlit, and the Google Gemini API (`google-genai`)**:
- Answers recruiter and visitor questions using a verified portfolio knowledge base ([`ai-assistant/portfolio_knowledge.py`](ai-assistant/portfolio_knowledge.py)).
- Supports multi-turn context via Gemini Interactions API (`gemini-helium`), suggested questions, input validation, rate-limit handling, and a deterministic local FAQ fallback when API credentials are not configured.

---

## Featured Projects & Experience

| Project / Role | Stack | Repository |
|---|---|---|
| **AI Data Analyst Agent** | n8n, Google Gemini API, JavaScript, HTML | [mdshadik1/AI-Data-Analyst-Agent](https://github.com/mdshadik1/AI-Data-Analyst-Agent) |
| **ThresholdLab (Experimentation Platform)** | Python, Pandas, NumPy, SciPy, Statsmodels, Streamlit | [mdshadik1/thresholdproject](https://github.com/mdshadik1/thresholdproject) |
| **India Commerce Intelligence** *(Synthetic Dataset)* | Python, Pandas, NumPy, MySQL, SQL, Tableau | [mdshadik1/India-Commerce-Intelligence](https://github.com/mdshadik1/India-Commerce-Intelligence) |
| **Zidio Development — Data Science Intern** *(July 2025)* | Python, Pandas, ARIMA, SARIMA, Prophet, TensorFlow, Keras, Tableau | [mdshadik1/zidio-internship](https://github.com/mdshadik1/zidio-internship) |

---

## Project Structure

```text
my_portfolio/
├── frontend/                  # React + Vite + Tailwind CSS portfolio
│   ├── public/                # Place resume.pdf here
│   ├── src/
│   │   ├── assets/            # Profile portrait (profile.jpg)
│   │   ├── components/        # Navbar, Hero, About, Skills, Projects, Experience, Achievements, Certifications, Contact, Footer, Toast
│   │   ├── data/portfolio.js  # Centralized editable portfolio configuration
│   │   ├── App.jsx
│   │   └── index.css
│   ├── .env.example
│   ├── package.json
│   └── vercel.json
├── ai-assistant/              # Streamlit + Google Gemini AI assistant
│   ├── assets/                # Profile portrait (profile.jpg)
│   ├── .streamlit/
│   │   ├── config.toml
│   │   └── secrets.toml.example
│   ├── app.py
│   ├── portfolio_knowledge.py
│   ├── requirements.txt
│   └── .env.example
├── .gitignore
└── README.md
```

---

## Local Development

### Portfolio Website (`frontend/`)

```bash
cd frontend
cp .env.example .env
npm install
npm run dev
```

Production build:

```bash
npm run build
```

### Shadik AI (`ai-assistant/`)

```bash
cd ai-assistant
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
cp .env.example .env
# Add your GEMINI_API_KEY in .env
streamlit run app.py
```

---

## Deployment

### Deploy Portfolio on Vercel (`frontend/`)
1. Import [`mdshadik1/my_portfolio`](https://github.com/mdshadik1/my_portfolio) in **Vercel** and set **Root Directory** to `frontend`.
2. Framework Preset: **Vite** (`npm run build`, output directory `dist`).
3. Add environment variable `VITE_SHADIK_AI_URL` pointing to your deployed Streamlit app URL.
4. Deploy and update the **Live Portfolio** link at the top of this README.

### Deploy Shadik AI on Streamlit Community Cloud (`ai-assistant/`)
1. Create a new app in **Streamlit Community Cloud** from [`mdshadik1/my_portfolio`](https://github.com/mdshadik1/my_portfolio).
2. Set **Main file path** to `ai-assistant/app.py`.
3. Add your secrets in **App Settings -> Secrets**:
   ```toml
   GEMINI_API_KEY = "your_actual_gemini_api_key"
   GEMINI_MODEL = "gemini-helium"
   ```
4. Deploy and copy the public URL into `VITE_SHADIK_AI_URL` on Vercel.
