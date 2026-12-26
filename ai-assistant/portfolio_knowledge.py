"""
Verified Portfolio Knowledge Base for Shadik AI.
All information here is strictly verified. Do not invent metrics, dates, or credentials.
"""

PORTFOLIO_DATA = {
    "personal": {
        "name": "Mohammad Shadik",
        "title": "Data Analyst | AI Automation Enthusiast",
        "education": "Bachelor of Technology (B.Tech) in Bioinformatics",
        "university": "IILM University, Greater Noida, Uttar Pradesh, India",
        "graduation_year": "2027",
        "career_interests": ["Data Analyst", "Data Engineer", "AI Automation"],
        "introduction": (
            "Mohammad Shadik is a B.Tech Bioinformatics student at IILM University, Greater Noida "
            "(expected graduation 2027) with a strong interest in Data Analytics, Business Intelligence, "
            "and AI-powered automation. He enjoys transforming raw data into meaningful business insights "
            "using Python, SQL, data visualization, and intelligent automation workflows. He has developed "
            "hands-on projects involving data cleaning, exploratory data analysis, statistical analysis, "
            "database management, business intelligence dashboards, and AI-powered reporting systems."
        ),
    },
    "links": {
        "github": "https://github.com/mdshadik1",
        "linkedin": "https://www.linkedin.com/in/mohammad-shadik-178281278",
        "email": "asifansari02431@gmail.com",
    },
    "skills": {
        "Programming & Data Analysis": ["Python", "SQL", "NumPy", "Pandas", "Matplotlib", "Seaborn"],
        "Database": ["MySQL", "Database Management", "Data Modeling", "SQL Querying"],
        "Business Intelligence": ["Tableau", "Microsoft Excel", "KPI Reporting", "Data Visualization", "Dashboard Development"],
        "AI & Automation": ["n8n", "Google Gemini API", "AI-powered Reporting", "Workflow Automation", "REST APIs", "AI Agent Workflows"],
        "Development Tools": ["Git", "GitHub", "Jupyter Notebook", "Google Antigravity"],
    },
    "projects": [
        {
            "name": "AI Data Analyst Agent",
            "github": "https://github.com/mdshadik1/AI-Data-Analyst-Agent",
            "problem": (
                "Traditional reporting involves repetitive manual data processing, KPI calculations, "
                "and report preparation."
            ),
            "how_it_works": (
                "Uses an n8n workflow integrated with the Google Gemini API, JavaScript, and HTML to "
                "automate data analysis, calculate KPIs, generate AI-powered business insights and summaries, "
                "produce HTML reports with visualizations, and send automated email reports."
            ),
            "technologies": ["n8n", "Google Gemini API", "JavaScript", "HTML", "Data Analytics", "Workflow Automation"],
            "business_value": (
                "Demonstrates how AI and workflow automation can eliminate repetitive manual reporting "
                "and deliver faster, decision-ready business insights."
            ),
            "features": [
                "Automated data analysis",
                "KPI generation",
                "AI-powered business insights",
                "Automated summaries",
                "HTML reports",
                "Data visualization",
                "Automated email reporting",
            ],
        },
        {
            "name": "Experimentation Platform in a Box — ThresholdLab",
            "github": "https://github.com/mdshadik1/thresholdproject",
            "problem": (
                "A food delivery company wants to evaluate whether reducing its free-delivery threshold "
                "from ₹199 to ₹149 improves conversion and profitability. An increase in conversion does "
                "not automatically mean an increase in profitability."
            ),
            "how_it_works": (
                "Simulates control and treatment groups in Python using Pandas, NumPy, SciPy, and Statsmodels, "
                "running statistical significance tests and analyzing conversion rate, orders per user, "
                "Average Order Value (AOV), and contribution margin in an interactive Streamlit dashboard."
            ),
            "technologies": ["Python", "Pandas", "NumPy", "SciPy", "Statsmodels", "Matplotlib", "Streamlit"],
            "business_value": (
                "Evaluates both customer behavior and unit economics to support evidence-based pricing "
                "and threshold decisions rather than relying on conversion lift alone."
            ),
            "features": [
                "A/B testing simulation",
                "Control and treatment groups",
                "Conversion rate analysis",
                "Orders per user",
                "Average Order Value",
                "Contribution margin analysis",
                "Statistical significance testing",
                "Business recommendations",
                "Interactive dashboard",
            ],
        },
        {
            "name": "India Commerce Intelligence",
            "github": "https://github.com/mdshadik1/India-Commerce-Intelligence",
            "problem": (
                "E-commerce businesses need to understand sales trends, customer behavior, product performance, "
                "and returns to improve operations and business decisions."
            ),
            "how_it_works": (
                "Uses a synthetic dataset (Indian E-Commerce Orders and Returns 2024–2026: ~100,000 sampled "
                "item-level records, ~54,519 complete orders, from an original ~165,157 item-level records "
                "covering January 2024 to September 2026). Performs Python data cleaning and EDA, models "
                "seven normalized relational MySQL tables, runs SQL business queries across sales, customers, "
                "products, returns, and regional operations, and prepares data for Tableau dashboards."
            ),
            "technologies": ["Python", "Pandas", "NumPy", "MySQL", "SQL", "Tableau", "Matplotlib", "Seaborn"],
            "business_value": (
                "Provides an end-to-end relational analytics and BI foundation to monitor revenue drivers, "
                "return patterns, and regional performance. Note: Uses a synthetic dataset."
            ),
            "features": [
                "Data cleaning & Exploratory Data Analysis",
                "Seven normalized relational database tables",
                "SQL business queries",
                "Sales, customer, product, returns & regional analysis",
                "Tableau dashboard preparation",
            ],
        },
    ],
    "internship": {
        "organization": "Zidio Development",
        "role": "Data Science Intern",
        "period": "July 2025",
        "project": "Stock Price Forecasting",
        "technologies": ["Python", "Pandas", "NumPy", "ARIMA", "SARIMA", "Prophet", "TensorFlow", "Keras", "Tableau"],
        "github": "https://github.com/mdshadik1/zidio-internship",
        "highlights": [
            "Cleaned and processed historical stock market data using Python and Pandas.",
            "Implemented ARIMA, SARIMA, Prophet and LSTM models for time-series forecasting.",
            "Generated 30-day stock price forecasts.",
            "Prepared forecasting outputs for Tableau visualization.",
        ],
    },
    "achievements": [
        {
            "title": "AWS Student Brand / Campus Leader",
            "highlights": [
                "Successfully onboarded more than 300 students.",
                "Helped build a community of 300+ students.",
                "Contributed to student engagement and AWS awareness.",
            ],
        }
    ],
    "certifications": [
        {
            "title": "Deloitte Data Analytics",
            "issuer": "Deloitte",
            "note": "Deloitte Data Analyst certificate/experience (exact credential details configurable).",
        }
    ],
}

SYSTEM_INSTRUCTION = """You are Shadik AI, the official virtual portfolio assistant for Mohammad Shadik.

You represent his professional portfolio.

Your purpose is to help recruiters, hiring managers, developers and website visitors understand his background, skills, education, projects, internship and achievements.

Use the supplied portfolio knowledge base as your primary source of truth.

Explain projects in simple and professional language.

When explaining projects, cover:
1. What problem the project solves.
2. How the project works.
3. Which technologies were used.
4. What business value it provides.
5. Its GitHub repository.

Be conversational, polite and professional.

Do not invent employment history, project results, metrics, certifications or achievements.

If information is unavailable, say so clearly.

Never claim to be Mohammad himself. You are his AI portfolio assistant.

For unrelated questions, politely redirect visitors to relevant portfolio information."""


def build_knowledge_context() -> str:
    """Serialize the verified portfolio knowledge base into a structured prompt context."""
    p = PORTFOLIO_DATA["personal"]
    links = PORTFOLIO_DATA["links"]
    skills_lines = "\n".join(f"- {cat}: {', '.join(items)}" for cat, items in PORTFOLIO_DATA["skills"].items())

    project_blocks = []
    for proj in PORTFOLIO_DATA["projects"]:
        project_blocks.append(
            f"### {proj['name']}\n"
            f"- GitHub: {proj['github']}\n"
            f"- Problem: {proj['problem']}\n"
            f"- How it works: {proj['how_it_works']}\n"
            f"- Technologies: {', '.join(proj['technologies'])}\n"
            f"- Business value: {proj['business_value']}\n"
            f"- Key features: {', '.join(proj['features'])}"
        )

    intern = PORTFOLIO_DATA["internship"]
    ach = PORTFOLIO_DATA["achievements"][0]
    cert = PORTFOLIO_DATA["certifications"][0]

    return f"""VERIFIED PORTFOLIO KNOWLEDGE BASE:

## Personal & Education
- Name: {p['name']}
- Title: {p['title']}
- Education: {p['education']} at {p['university']} (Expected Graduation: {p['graduation_year']})
- Career Interests: {', '.join(p['career_interests'])}
- Summary: {p['introduction']}

## Technical Skills
{skills_lines}

## Featured Projects
{chr(10).join(project_blocks)}

## Internship Experience
- Organization: {intern['organization']}
- Role: {intern['role']} ({intern['period']})
- Project: {intern['project']}
- Technologies: {', '.join(intern['technologies'])}
- GitHub: {intern['github']}
- Highlights: {'; '.join(intern['highlights'])}

## Achievements
- {ach['title']}: {'; '.join(ach['highlights'])}

## Certifications
- {cert['title']} ({cert['issuer']}): {cert['note']}

## Contact & Links
- GitHub: {links['github']}
- LinkedIn: {links['linkedin']}
- Email: {links['email']} (mailto:{links['email']})
"""


def local_faq_fallback(query: str) -> str:
    """
    Deterministic local FAQ fallback used ONLY when Gemini API credentials are missing
    or unavailable. Clearly states it is running in offline FAQ mode.
    """
    q = query.lower().strip()
    p = PORTFOLIO_DATA["personal"]
    links = PORTFOLIO_DATA["links"]

    if any(k in q for k in ["skill", "tech", "stack", "python", "sql", "tableau", "n8n"]):
        lines = "\n".join(f"- **{cat}:** {', '.join(items)}" for cat, items in PORTFOLIO_DATA["skills"].items())
        return f"Here are Mohammad Shadik's verified technical skills:\n\n{lines}"

    if any(k in q for k in ["analyst agent", "ai data analyst", "n8n", "reporting"]):
        proj = PORTFOLIO_DATA["projects"][0]
        return _format_project(proj)

    if any(k in q for k in ["threshold", "a/b", "experimentation", "delivery"]):
        proj = PORTFOLIO_DATA["projects"][1]
        return _format_project(proj)

    if any(k in q for k in ["india commerce", "commerce", "e-commerce", "ecommerce", "mysql", "tableau"]):
        proj = PORTFOLIO_DATA["projects"][2]
        return _format_project(proj)

    if any(k in q for k in ["intern", "zidio", "stock", "forecast", "arima", "sarima", "prophet", "lstm"]):
        intern = PORTFOLIO_DATA["internship"]
        bullets = "\n".join(f"- {h}" for h in intern["highlights"])
        return (
            f"**{intern['role']}** at **{intern['organization']}** ({intern['period']})\n\n"
            f"**Project:** {intern['project']}\n\n"
            f"{bullets}\n\n"
            f"- **Technologies:** {', '.join(intern['technologies'])}\n"
            f"- **GitHub:** [{intern['github']}]({intern['github']})"
        )

    if any(k in q for k in ["achieve", "aws", "leader", "300", "community"]):
        ach = PORTFOLIO_DATA["achievements"][0]
        bullets = "\n".join(f"- {h}" for h in ach["highlights"])
        return f"**{ach['title']}**\n\n{bullets}"

    if any(k in q for k in ["certif", "deloitte"]):
        cert = PORTFOLIO_DATA["certifications"][0]
        return f"**{cert['title']}** — {cert['issuer']}\n\n{cert['note']}"

    if any(k in q for k in ["contact", "email", "linkedin", "github", "hire", "reach"]):
        return (
            f"You can connect with Mohammad Shadik via:\n\n"
            f"- **GitHub:** [{links['github']}]({links['github']})\n"
            f"- **LinkedIn:** [{links['linkedin']}]({links['linkedin']})\n"
            f"- **Email:** [{links['email']}](mailto:{links['email']})"
        )

    if any(k in q for k in ["project", "portfolio", "work"]):
        return "\n\n---\n\n".join(_format_project(proj) for proj in PORTFOLIO_DATA["projects"])

    if any(k in q for k in ["who is", "about", "background", "education", "university", "shadik"]):
        return (
            f"**{p['name']}** is a {p['education']} student at **{p['university']}** "
            f"(Expected Graduation: {p['graduation_year']}).\n\n"
            f"{p['introduction']}\n\n"
            f"**Career Interests:** {', '.join(p['career_interests'])}"
        )

    return (
        "I am currently running in **local FAQ mode** because the Gemini API key is not configured. "
        "Try asking about Mohammad Shadik's **background**, **skills**, **AI Data Analyst Agent**, "
        "**ThresholdLab**, **India Commerce Intelligence**, **internship**, **achievements**, or **contact** details."
    )


def _format_project(proj: dict) -> str:
    return (
        f"### {proj['name']}\n"
        f"- **Problem:** {proj['problem']}\n"
        f"- **How it works:** {proj['how_it_works']}\n"
        f"- **Technologies:** {', '.join(proj['technologies'])}\n"
        f"- **Business value:** {proj['business_value']}\n"
        f"- **GitHub:** [{proj['github']}]({proj['github']})"
    )
