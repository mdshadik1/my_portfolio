# Mohammad Shadik — Portfolio (Vercel) & Shadik AI

[![GitHub](https://img.shields.io/badge/GitHub-mdshadik1-8B5CF6?style=flat-square&logo=github)](https://github.com/mdshadik1)
[![LinkedIn](https://img.shields.io/badge/LinkedIn-Mohammad%20Shadik-3B82F6?style=flat-square&logo=linkedin)](https://www.linkedin.com/in/mohammad-shadik-178281278)
[![Email](https://img.shields.io/badge/Email-asifansari02431%40gmail.com-06B6D4?style=flat-square&logo=gmail)](mailto:asifansari02431@gmail.com)

Fast, interactive personal portfolio for **Mohammad Shadik** (*Data Analyst | AI Automation Enthusiast*) built with **React, Vite, Tailwind CSS, and Framer Motion** (`frontend/`), paired with **Shadik AI** (`ai-assistant/`).

---

## Quick Links

- **Live Portfolio (Vercel):** [my-portfolio-ppnp96u0j-mdshadik1.vercel.app](https://my-portfolio-ppnp96u0j-mdshadik1.vercel.app)
- **GitHub Repository:** [github.com/mdshadik1/my_portfolio](https://github.com/mdshadik1/my_portfolio)
- **GitHub Profile:** [github.com/mdshadik1](https://github.com/mdshadik1)
- **LinkedIn:** [linkedin.com/in/mohammad-shadik-178281278](https://www.linkedin.com/in/mohammad-shadik-178281278)
- **Email:** [asifansari02431@gmail.com](mailto:asifansari02431@gmail.com)

---

## Deploy Portfolio to Vercel (Fastest)

1. Go to [vercel.com/new](https://vercel.com/new) and import **`mdshadik1/my_portfolio`**.
2. Set **Root Directory** to `frontend`.
3. Keep **Framework Preset** as **Vite**:
   - **Build Command:** `npm run build`
   - **Output Directory:** `dist`
4. *(Optional)* Add Environment Variable `VITE_SHADIK_AI_URL` pointing to your deployed Shadik AI URL (`ai-assistant/app.py` on Streamlit Community Cloud).
5. Click **Deploy**.

---

## Optional: Deploy Shadik AI on Streamlit Community Cloud

1. Go to [share.streamlit.io](https://share.streamlit.io/) -> **New app**.
2. Repository: `mdshadik1/my_portfolio`, Branch: `main`, **Main file path**: `ai-assistant/app.py`.
3. In **Advanced settings -> Secrets**, add:
   ```toml
   GEMINI_API_KEY = "your_actual_gemini_api_key"
   GEMINI_MODEL = "gemini-helium"
   ```
4. Copy the deployed Streamlit URL into `VITE_SHADIK_AI_URL` on Vercel and redeploy.
