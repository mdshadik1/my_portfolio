/**
 * Centralized Portfolio Configuration
 * Edit your personal details, social links, projects, certifications, and assets here.
 * Never store private API keys or secrets in this file.
 */

export const PERSONAL_INFO = {
  fullName: "Mohammad Shadik",
  shortName: "Shadik",
  title: "Data Analyst | AI Automation Enthusiast",
  headline: "Transforming Data Into Decisions. Building Intelligent Solutions.",
  supportingText:
    "I turn complex data into meaningful business insights and build intelligent automation solutions that make decision-making smarter and faster.",
  availabilityLabel: "Open to Internship & Entry-Level Opportunities",
  location: "Greater Noida, Uttar Pradesh, India",
  careerInterests: ["Data Analyst", "Data Engineer", "AI Automation"],
  introduction: [
    "I am a B.Tech Bioinformatics student with a strong interest in Data Analytics, Business Intelligence and AI-powered automation.",
    "I enjoy transforming raw data into meaningful business insights using Python, SQL, data visualization and intelligent automation workflows.",
    "I have developed hands-on projects involving data cleaning, exploratory data analysis, statistical analysis, database management, business intelligence dashboards and AI-powered reporting systems.",
    "My goal is to combine analytical thinking, technology and automation to solve real-world business problems.",
  ],
};

export const SOCIAL_LINKS = {
  github: "https://github.com/mdshadik1",
  linkedin: "https://www.linkedin.com/in/mohammad-shadik-178281278",
  email: "asifansari02431@gmail.com",
};

export const EDUCATION = {
  degree: "Bachelor of Technology (B.Tech) in Bioinformatics",
  university: "IILM University, Greater Noida",
  location: "Greater Noida, Uttar Pradesh, India",
  graduationYear: "2027",
  status: "Expected Graduation: 2027",
};

export const SKILLS_CATEGORIES = [
  {
    id: "programming",
    title: "Programming & Data Analysis",
    description: "Core languages and libraries for cleaning, exploring, and analyzing structured datasets.",
    skills: ["Python", "SQL", "NumPy", "Pandas", "Matplotlib", "Seaborn"],
  },
  {
    id: "database",
    title: "Database & Modeling",
    description: "Relational schema design, normalization, and analytical SQL querying.",
    skills: ["MySQL", "Database Management", "Data Modeling", "SQL Querying"],
  },
  {
    id: "bi",
    title: "Business Intelligence",
    description: "Translating metrics into executive dashboards and decision-ready KPI reports.",
    skills: ["Tableau", "Microsoft Excel", "KPI Reporting", "Data Visualization", "Dashboard Development"],
  },
  {
    id: "ai",
    title: "AI & Workflow Automation",
    description: "Building autonomous reporting pipelines and LLM-assisted analytical agents.",
    skills: ["n8n", "Google Gemini API", "AI-powered Reporting", "Workflow Automation", "REST APIs", "AI Agent Workflows"],
  },
  {
    id: "tools",
    title: "Development Tools",
    description: "Version control, interactive notebooks, and modern AI-native engineering environments.",
    skills: ["Git", "GitHub", "Jupyter Notebook", "Google Antigravity"],
  },
];

export const PROJECTS = [
  {
    id: "ai-data-analyst-agent",
    title: "AI Data Analyst Agent",
    subtitle: "Automated Analytical Reporting & Insights Workflow",
    category: "AI & Automation",
    overview:
      "An AI-powered Data Analyst Agent built using n8n and Google Gemini to automate analytical reporting and generate actionable business insights.",
    businessProblem:
      "Traditional reporting involves repetitive manual data processing, KPI calculations and report preparation. This project demonstrates how AI and workflow automation can simplify analytical reporting.",
    solution:
      "Orchestrates an automated n8n workflow integrated with the Google Gemini API to ingest data, compute key performance indicators, generate natural-language executive summaries, render clean HTML reports with visualizations, and deliver automated email updates.",
    technologies: ["n8n", "Google Gemini API", "JavaScript", "HTML", "Data Analytics", "Workflow Automation"],
    features: [
      "Automated data analysis",
      "KPI generation",
      "AI-powered business insights",
      "Automated summaries",
      "HTML reports",
      "Data visualization",
      "Automated email reporting",
    ],
    githubUrl: "https://github.com/mdshadik1/AI-Data-Analyst-Agent",
    liveUrl: null,
    // Add real screenshot paths placed in src/assets/ or public/screenshots/ when available
    screenshots: [],
    badge: "n8n + Gemini API",
  },
  {
    id: "thresholdlab",
    title: "Experimentation Platform in a Box — ThresholdLab",
    subtitle: "A/B Testing & Unit Economics Decision Engine",
    category: "Statistical Experimentation",
    overview:
      "An A/B testing and experimentation platform designed to evaluate business decisions through statistical analysis.",
    businessScenario:
      "A food delivery company wants to evaluate whether reducing its free-delivery threshold from ₹199 to ₹149 improves conversion and profitability.",
    businessProblem:
      "An increase in conversion does not automatically mean an increase in profitability. The platform evaluates customer behavior and business economics to support evidence-based decisions.",
    solution:
      "Simulates control and treatment cohorts in Python, runs statistical significance tests with SciPy and Statsmodels, evaluates Orders per User, Average Order Value, and contribution margin, and presents interactive business recommendations in Streamlit.",
    technologies: ["Python", "Pandas", "NumPy", "SciPy", "Statsmodels", "Matplotlib", "Streamlit"],
    features: [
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
    githubUrl: "https://github.com/mdshadik1/thresholdproject",
    liveUrl: null,
    screenshots: [],
    badge: "A/B Testing + Margin Analysis",
  },
  {
    id: "india-commerce-intelligence",
    title: "India Commerce Intelligence",
    subtitle: "End-to-End E-Commerce Relational Analytics & BI",
    category: "Business Intelligence",
    overview:
      "An end-to-end Indian e-commerce business intelligence project using Python, MySQL and Tableau.",
    datasetNote:
      "Synthetic Dataset: Indian E-Commerce Orders and Returns 2024–2026 (~100,000 sampled item-level records; ~54,519 complete orders; original dataset ~165,157 item-level records; Jan 2024 – Sep 2026).",
    isSynthetic: true,
    businessProblem:
      "E-commerce businesses need to understand sales trends, customer behavior, product performance and returns to improve operations and business decisions.",
    solution:
      "Cleans and explores the synthetic dataset in Python, models it into seven normalized relational MySQL tables, executes analytical SQL business queries across sales, customers, products, returns, and regional operations, and prepares structured views for Tableau.",
    technologies: ["Python", "Pandas", "NumPy", "MySQL", "SQL", "Tableau", "Matplotlib", "Seaborn"],
    features: [
      "Data cleaning & Exploratory Data Analysis",
      "Seven normalized relational database tables",
      "SQL business queries",
      "Sales & customer analysis",
      "Product performance & returns intelligence",
      "Regional operations analysis",
      "Tableau dashboard preparation",
    ],
    githubUrl: "https://github.com/mdshadik1/India-Commerce-Intelligence",
    liveUrl: null,
    screenshots: [],
    badge: "Python + MySQL + Tableau",
  },
];

export const EXPERIENCE = [
  {
    id: "zidio-development-internship",
    organization: "Zidio Development",
    role: "Data Science Intern",
    period: "July 2025",
    projectTitle: "Stock Price Forecasting",
    highlights: [
      "Cleaned and processed historical stock market data using Python and Pandas.",
      "Implemented ARIMA, SARIMA, Prophet and LSTM models for time-series forecasting.",
      "Generated 30-day stock price forecasts.",
      "Prepared forecasting outputs for Tableau visualization.",
    ],
    tags: ["Python", "Pandas", "NumPy", "ARIMA", "SARIMA", "Prophet", "TensorFlow", "Keras", "Tableau"],
    githubUrl: "https://github.com/mdshadik1/zidio-internship",
  },
];

export const ACHIEVEMENTS = [
  {
    id: "aws-campus-leader",
    title: "AWS Student Brand / Campus Leader",
    metric: "300+",
    metricLabel: "Students Onboarded",
    description:
      "Successfully onboarded more than 300 students, helped build a 300+ student community, and contributed to student engagement and AWS awareness on campus.",
    highlights: [
      "Successfully onboarded more than 300 students",
      "Helped build a community of 300+ students",
      "Contributed to student engagement and AWS awareness",
    ],
  },
];

export const CERTIFICATIONS = [
  {
    id: "deloitte-data-analytics",
    title: "Deloitte Data Analytics",
    issuer: "Deloitte",
    // Fill in your exact completion date, credential URL, and certificate asset path when available
    completionDate: "",
    credentialUrl: "",
    certificateAsset: "",
    notes:
      "Completed Deloitte Data Analyst certificate/experience. Update completion date, exact credential title, and verification link in src/data/portfolio.js.",
  },
];

export const RESUME_CONFIG = {
  path: "/resume.pdf",
  filename: "Mohammad_Shadik_Resume.pdf",
};
