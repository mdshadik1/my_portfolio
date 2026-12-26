"""
Interactive futuristic HTML/CSS/JS portfolio renderer for Streamlit.
Provides mouse-following spotlight, particle canvas, magnetic buttons,
moving card glow, scroll-reveal animations, and responsive layout.
"""

from __future__ import annotations

import html
import json


def build_portfolio_html(portfolio_data: dict, profile_data_uri: str) -> str:
    """Return a self-contained HTML5/CSS3/JS portfolio document."""
    p = portfolio_data["personal"]
    links = portfolio_data["links"]
    skills = portfolio_data["skills"]
    projects = portfolio_data["projects"]
    intern = portfolio_data["internship"]
    ach = portfolio_data["achievements"][0]
    cert = portfolio_data["certifications"][0]

    esc = html.escape

    avatar_img = (
        f'<img src="{profile_data_uri}" alt="{esc(p["name"])}" />'
        if profile_data_uri
        else '<div class="avatar-fallback">MS</div>'
    )

    interests_html = "".join(
        f'<span class="chip chip-cyan">{esc(role)}</span>' for role in p["career_interests"]
    )

    skill_themes = [
        ("cyan", "#22D3EE"),
        ("blue", "#60A5FA"),
        ("purple", "#C084FC"),
        ("pink", "#F472B6"),
        ("teal", "#2DD4BF"),
    ]
    skills_cards_html = []
    for idx, (cat, items) in enumerate(skills.items()):
        theme_name, accent_hex = skill_themes[idx % len(skill_themes)]
        pills = "".join(f'<span class="skill-pill">{esc(item)}</span>' for item in items)
        skills_cards_html.append(
            f"""
            <article class="glow-card skill-card reveal" data-accent="{theme_name}" style="--card-accent:{accent_hex}; transition-delay:{idx * 70}ms;">
                <div class="skill-header">
                    <span class="skill-dot" style="background:{accent_hex}; box-shadow:0 0 14px {accent_hex};"></span>
                    <h3>{esc(cat)}</h3>
                </div>
                <div class="skill-pills">{pills}</div>
            </article>
            """
        )

    project_accents = ["#A855F7", "#22D3EE", "#EC4899"]
    projects_cards_html = []
    for idx, proj in enumerate(projects):
        accent = project_accents[idx % len(project_accents)]
        tech_pills = "".join(f'<span class="tech-badge">{esc(t)}</span>' for t in proj["technologies"])
        features_li = "".join(f"<li>{esc(f)}</li>" for f in proj["features"])
        synthetic_tag = (
            '<span class="synthetic-tag">Synthetic Dataset</span>'
            if "India Commerce" in proj["name"]
            else ""
        )
        projects_cards_html.append(
            f"""
            <article class="glow-card project-card reveal" style="--card-accent:{accent}; transition-delay:{idx * 90}ms;">
                <div class="project-top">
                    <span class="project-index">0{idx + 1}</span>
                    {synthetic_tag}
                </div>
                <h3>{esc(proj["name"])}</h3>
                <p class="project-problem"><strong>Problem:</strong> {esc(proj["problem"])}</p>
                <p class="project-solution"><strong>Solution:</strong> {esc(proj["how_it_works"])}</p>
                <div class="tech-row">{tech_pills}</div>
                <details class="project-details">
                    <summary>Key Features &amp; Business Value</summary>
                    <p class="business-val">{esc(proj["business_value"])}</p>
                    <ul>{features_li}</ul>
                </details>
                <div class="project-footer">
                    <a class="magnetic-btn btn-outline" href="{esc(proj["github"])}" target="_blank" rel="noopener noreferrer">
                        <span>View on GitHub</span>
                        <span aria-hidden="true">↗</span>
                    </a>
                </div>
            </article>
            """
        )

    intern_bullets = "".join(f"<li>{esc(h)}</li>" for h in intern["highlights"])
    intern_tags = "".join(f'<span class="tech-badge">{esc(t)}</span>' for t in intern["technologies"])
    ach_bullets = "".join(f"<li>{esc(h)}</li>" for h in ach["highlights"])

    # JSON-safe year
    year_js = json.dumps(2026)

    return f"""<!DOCTYPE html>
<html lang="en">
<head>
<meta charset="UTF-8" />
<meta name="viewport" content="width=device-width, initial-scale=1.0" />
<link rel="preconnect" href="https://fonts.googleapis.com" />
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin />
<link href="https://fonts.googleapis.com/css2?family=Inter:wght@400;500;600;700&family=Space+Grotesk:wght@600;700&display=swap" rel="stylesheet" />
<style>
  :root {{
    --bg-navy: #070B19;
    --bg-midnight: #110B29;
    --purple: #A855F7;
    --violet: #7C3AED;
    --blue: #3B82F6;
    --cyan: #22D3EE;
    --magenta: #EC4899;
    --text: #FFFFFF;
    --lavender: #E2D9F3;
  }}

  * {{
    box-sizing: border-box;
    margin: 0;
    padding: 0;
  }}

  html {{
    scroll-behavior: smooth;
    background: transparent;
    color: var(--text);
    font-family: 'Inter', -apple-system, BlinkMacSystemFont, sans-serif;
  }}

  body {{
    position: relative;
    overflow-x: hidden;
    background:
      radial-gradient(circle at 12% 8%, rgba(124, 58, 237, 0.24), transparent 34%),
      radial-gradient(circle at 86% 14%, rgba(34, 211, 238, 0.18), transparent 36%),
      radial-gradient(circle at 20% 55%, rgba(59, 130, 246, 0.14), transparent 40%),
      radial-gradient(circle at 82% 75%, rgba(236, 72, 153, 0.14), transparent 38%),
      linear-gradient(170deg, #070B19 0%, #110B29 45%, #091534 100%);
    color: var(--text);
    padding-bottom: 3.5rem;
  }}

  /* Mouse-Following Global Spotlight */
  #cursor-spotlight {{
    position: fixed;
    inset: 0;
    pointer-events: none;
    z-index: 1;
    background: radial-gradient(
      520px circle at var(--mx, 50%) var(--my, 20%),
      rgba(34, 211, 238, 0.11),
      rgba(168, 85, 247, 0.07) 35%,
      transparent 70%
    );
    transition: opacity 0.3s ease;
  }}

  /* Floating Glowing Orbs — static lightweight radial gradients (zero blur repaint cost) */
  .orb {{
    position: absolute;
    border-radius: 50%;
    pointer-events: none;
    z-index: 0;
  }}
  .orb-1 {{ width: 520px; height: 520px; top: -120px; left: -120px; background: radial-gradient(circle, rgba(168, 85, 247, 0.24) 0%, transparent 70%); }}
  .orb-2 {{ width: 480px; height: 480px; top: 140px; right: -120px; background: radial-gradient(circle, rgba(34, 211, 238, 0.18) 0%, transparent 70%); }}
  .orb-3 {{ width: 440px; height: 440px; bottom: 120px; left: 22%; background: radial-gradient(circle, rgba(236, 72, 153, 0.14) 0%, transparent 70%); }}

  /* Sticky Interactive Navbar */
  .navbar {{
    position: sticky;
    top: 0;
    z-index: 30;
    backdrop-filter: blur(18px);
    background: rgba(7, 11, 25, 0.72);
    border-bottom: 1px solid rgba(34, 211, 238, 0.18);
  }}
  .nav-inner {{
    max-width: 1180px;
    margin: 0 auto;
    padding: 0.9rem 1.5rem;
    display: flex;
    align-items: center;
    justify-content: space-between;
    gap: 1rem;
    flex-wrap: wrap;
  }}
  .brand {{
    display: flex;
    align-items: center;
    gap: 0.65rem;
    font-family: 'Space Grotesk', sans-serif;
    font-weight: 700;
    font-size: 1.05rem;
    color: #fff;
    text-decoration: none;
  }}
  .brand-badge {{
    width: 34px;
    height: 34px;
    border-radius: 10px;
    display: grid;
    place-items: center;
    font-size: 0.85rem;
    background: linear-gradient(135deg, var(--violet), var(--blue), var(--cyan));
    box-shadow: 0 0 18px rgba(34, 211, 238, 0.35);
  }}
  .nav-links {{
    display: flex;
    align-items: center;
    gap: 0.35rem;
    flex-wrap: wrap;
  }}
  .nav-links a {{
    color: rgba(226, 217, 243, 0.8);
    text-decoration: none;
    font-size: 0.84rem;
    font-weight: 500;
    padding: 0.42rem 0.75rem;
    border-radius: 8px;
    transition: color 0.2s, background 0.2s;
  }}
  .nav-links a:hover {{
    color: #fff;
    background: rgba(34, 211, 238, 0.14);
  }}

  .container {{
    position: relative;
    z-index: 2;
    max-width: 1180px;
    margin: 0 auto;
    padding: 0 1.5rem;
  }}

  /* Full-Screen Immersive Hero */
  .hero {{
    position: relative;
    min-height: 82vh;
    display: flex;
    align-items: center;
    padding: 3.5rem 0 4rem;
  }}
  #particle-canvas {{
    position: absolute;
    inset: 0;
    width: 100%;
    height: 100%;
    pointer-events: none;
    z-index: 0;
  }}
  .hero-grid {{
    position: relative;
    z-index: 2;
    display: grid;
    grid-template-columns: 1.35fr 0.95fr;
    gap: 3rem;
    align-items: center;
    width: 100%;
  }}
  .availability {{
    display: inline-flex;
    align-items: center;
    gap: 0.55rem;
    padding: 0.4rem 0.95rem;
    border-radius: 999px;
    font-size: 0.78rem;
    font-weight: 600;
    color: #A5F3FC;
    background: rgba(6, 182, 212, 0.12);
    border: 1px solid rgba(34, 211, 238, 0.4);
    box-shadow: 0 0 24px rgba(34, 211, 238, 0.18);
    margin-bottom: 1.35rem;
  }}
  .pulse-dot {{
    width: 8px;
    height: 8px;
    border-radius: 50%;
    background: #22D3EE;
    box-shadow: 0 0 10px #22D3EE;
    animation: pulseDot 1.8s infinite;
  }}
  @keyframes pulseDot {{
    0%, 100% {{ transform: scale(1); opacity: 1; }}
    50% {{ transform: scale(1.45); opacity: 0.55; }}
  }}

  .hero-kicker {{
    font-family: 'Space Grotesk', sans-serif;
    font-size: 0.92rem;
    font-weight: 700;
    letter-spacing: 0.18em;
    text-transform: uppercase;
    color: #C4B5FD;
    margin-bottom: 0.75rem;
  }}
  .hero-kicker span {{ color: var(--cyan); }}

  .hero-title {{
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(2.35rem, 4.8vw, 4rem);
    font-weight: 700;
    line-height: 1.06;
    letter-spacing: -0.02em;
    margin-bottom: 1.25rem;
    background: linear-gradient(135deg, #FFFFFF 0%, #E2D9F3 28%, #38BDF8 64%, #EC4899 100%);
    background-size: 200% auto;
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
    animation: shimmerText 7s ease infinite;
  }}
  @keyframes shimmerText {{
    0%, 100% {{ background-position: 0% 50%; }}
    50% {{ background-position: 100% 50%; }}
  }}

  .hero-desc {{
    font-size: 1.08rem;
    line-height: 1.7;
    color: rgba(226, 217, 243, 0.86);
    max-width: 610px;
    margin-bottom: 2rem;
  }}

  .btn-row {{
    display: flex;
    flex-wrap: wrap;
    gap: 0.85rem;
    align-items: center;
  }}

  /* Magnetic Gradient Buttons */
  .magnetic-btn {{
    display: inline-flex;
    align-items: center;
    gap: 0.5rem;
    padding: 0.82rem 1.45rem;
    border-radius: 14px;
    font-size: 0.9rem;
    font-weight: 600;
    text-decoration: none;
    color: #fff;
    cursor: pointer;
    transition: transform 0.2s cubic-bezier(0.22, 1, 0.36, 1), box-shadow 0.25s ease, border-color 0.25s ease;
    will-change: transform;
  }}
  .btn-primary {{
    background: linear-gradient(135deg, var(--violet), var(--blue), var(--cyan));
    background-size: 200% 200%;
    box-shadow: 0 10px 28px -8px rgba(56, 189, 248, 0.48);
  }}
  .btn-primary:hover {{
    background-position: 100% 50%;
    box-shadow: 0 14px 36px -6px rgba(34, 211, 238, 0.65), 0 0 22px rgba(168, 85, 247, 0.45);
  }}
  .btn-outline {{
    background: rgba(16, 20, 46, 0.82);
    border: 1px solid rgba(168, 85, 247, 0.42);
    color: #F3E8FF;
  }}
  .btn-outline:hover {{
    border-color: var(--cyan);
    box-shadow: 0 10px 26px -8px rgba(34, 211, 238, 0.35);
  }}

  .social-strip {{
    display: flex;
    flex-wrap: wrap;
    gap: 0.65rem;
    margin-top: 1.5rem;
  }}
  .social-pill {{
    display: inline-flex;
    align-items: center;
    gap: 0.45rem;
    padding: 0.48rem 0.9rem;
    border-radius: 10px;
    font-size: 0.82rem;
    font-weight: 500;
    text-decoration: none;
    color: var(--lavender);
    background: rgba(13, 18, 42, 0.82);
    border: 1px solid rgba(168, 85, 247, 0.28);
    transition: transform 0.2s, border-color 0.2s, color 0.2s;
  }}
  .social-pill:hover {{
    transform: translateY(-2px);
    border-color: var(--cyan);
    color: #fff;
  }}

  /* Animated Neon Portrait Frame */
  .avatar-wrap {{
    position: relative;
    max-width: 370px;
    margin: 0 auto;
    animation: floatAvatar 6s ease-in-out infinite;
  }}
  @keyframes floatAvatar {{
    0%, 100% {{ transform: translateY(0); }}
    50% {{ transform: translateY(-12px); }}
  }}
  .avatar-glow {{
    position: absolute;
    inset: -14px;
    border-radius: 32px;
    background: linear-gradient(135deg, rgba(34, 211, 238, 0.35), rgba(168, 85, 247, 0.35), rgba(236, 72, 153, 0.25));
    filter: blur(26px);
    z-index: 0;
  }}
  @property --angle {{
    syntax: "<angle>";
    inherits: false;
    initial-value: 0deg;
  }}
  @keyframes spinBorder {{
    to {{ --angle: 360deg; }}
  }}
  .avatar-frame {{
    position: relative;
    z-index: 1;
    padding: 3px;
    border-radius: 26px;
    background: conic-gradient(from var(--angle), #22D3EE, #3B82F6, #A855F7, #EC4899, #22D3EE);
    animation: spinBorder 6s linear infinite;
  }}
  .avatar-inner {{
    border-radius: 23px;
    overflow: hidden;
    background: #0B0E1D;
    padding: 5px;
  }}
  .avatar-inner img {{
    display: block;
    width: 100%;
    aspect-ratio: 1 / 1;
    object-fit: cover;
    border-radius: 19px;
  }}

  /* Sections */
  section {{
    padding: 4.5rem 0;
    border-top: 1px solid rgba(255, 255, 255, 0.06);
  }}
  .sec-tag {{
    display: inline-block;
    padding: 0.3rem 0.85rem;
    border-radius: 999px;
    font-size: 0.74rem;
    font-weight: 700;
    letter-spacing: 0.08em;
    text-transform: uppercase;
    color: #A5F3FC;
    background: rgba(6, 182, 212, 0.12);
    border: 1px solid rgba(34, 211, 238, 0.32);
    margin-bottom: 0.75rem;
  }}
  .sec-title {{
    font-family: 'Space Grotesk', sans-serif;
    font-size: clamp(1.75rem, 3vw, 2.45rem);
    font-weight: 700;
    margin-bottom: 0.75rem;
    background: linear-gradient(135deg, #FFFFFF 0%, #38BDF8 55%, #C084FC 100%);
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
  }}
  .sec-sub {{
    color: rgba(226, 217, 243, 0.78);
    max-width: 650px;
    line-height: 1.6;
    margin-bottom: 2.25rem;
  }}

  /* Interactive Moving-Glow Glass Cards (no per-card backdrop-filter for 60fps scroll) */
  .glow-card {{
    position: relative;
    overflow: hidden;
    background: linear-gradient(145deg, rgba(19, 24, 52, 0.92), rgba(14, 12, 38, 0.90));
    border: 1px solid rgba(168, 85, 247, 0.24);
    border-radius: 20px;
    padding: 1.65rem;
    box-shadow: 0 12px 30px -14px rgba(0, 0, 0, 0.6);
    transition: transform 0.25s cubic-bezier(0.22, 1, 0.36, 1), border-color 0.25s ease, box-shadow 0.25s ease;
  }}
  .glow-card::before {{
    content: "";
    position: absolute;
    inset: 0;
    pointer-events: none;
    opacity: 0;
    background: radial-gradient(
      340px circle at var(--cx, 50%) var(--cy, 50%),
      rgba(34, 211, 238, 0.18),
      rgba(168, 85, 247, 0.10) 45%,
      transparent 75%
    );
    transition: opacity 0.3s ease;
  }}
  .glow-card:hover::before {{
    opacity: 1;
  }}
  .glow-card:hover {{
    transform: translateY(-7px) scale(1.012);
    border-color: var(--card-accent, rgba(34, 211, 238, 0.65));
    box-shadow: 0 22px 48px -14px rgba(139, 92, 246, 0.35), 0 0 26px -6px rgba(34, 211, 238, 0.25);
  }}

  /* About & Education Grid */
  .about-grid {{
    display: grid;
    grid-template-columns: 1.35fr 0.95fr;
    gap: 1.75rem;
  }}
  .about-text {{
    color: rgba(226, 217, 243, 0.88);
    line-height: 1.72;
    margin-bottom: 1rem;
  }}
  .chip {{
    display: inline-block;
    padding: 0.38rem 0.85rem;
    margin: 0.25rem 0.35rem 0.25rem 0;
    border-radius: 10px;
    font-size: 0.84rem;
    font-weight: 600;
    background: rgba(34, 211, 238, 0.12);
    border: 1px solid rgba(34, 211, 238, 0.35);
    color: #E0F2FE;
  }}
  .edu-degree {{
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.3rem;
    font-weight: 700;
    margin: 0.5rem 0 0.35rem;
  }}
  .edu-uni {{ color: var(--cyan); font-weight: 600; margin-bottom: 0.4rem; }}
  .edu-year {{ color: var(--lavender); font-size: 0.9rem; margin-bottom: 0.8rem; }}

  /* Skills Grid */
  .skills-grid {{
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 1.25rem;
  }}
  .skill-header {{
    display: flex;
    align-items: center;
    gap: 0.65rem;
    margin-bottom: 1rem;
  }}
  .skill-dot {{
    width: 10px;
    height: 10px;
    border-radius: 50%;
    flex-shrink: 0;
  }}
  .skill-header h3 {{
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.05rem;
    font-weight: 700;
  }}
  .skill-pills {{
    display: flex;
    flex-wrap: wrap;
    gap: 0.45rem;
  }}
  .skill-pill {{
    padding: 0.34rem 0.72rem;
    border-radius: 8px;
    font-size: 0.8rem;
    font-weight: 500;
    background: rgba(8, 12, 30, 0.88);
    border: 1px solid rgba(255, 255, 255, 0.12);
    color: var(--lavender);
    transition: transform 0.2s, border-color 0.2s, color 0.2s;
  }}
  .skill-pill:hover {{
    transform: scale(1.06);
    border-color: var(--card-accent, var(--cyan));
    color: #fff;
  }}

  /* Projects Grid */
  .projects-grid {{
    display: grid;
    grid-template-columns: repeat(3, minmax(0, 1fr));
    gap: 1.35rem;
  }}
  .project-card {{
    display: flex;
    flex-direction: column;
  }}
  .project-top {{
    display: flex;
    justify-content: space-between;
    align-items: center;
    margin-bottom: 0.85rem;
  }}
  .project-index {{
    font-family: 'Space Grotesk', sans-serif;
    font-size: 0.82rem;
    font-weight: 700;
    color: var(--cyan);
    padding: 0.25rem 0.65rem;
    border-radius: 8px;
    background: rgba(34, 211, 238, 0.12);
    border: 1px solid rgba(34, 211, 238, 0.3);
  }}
  .synthetic-tag {{
    font-size: 0.72rem;
    font-weight: 600;
    color: #FCD34D;
    padding: 0.22rem 0.6rem;
    border-radius: 999px;
    background: rgba(245, 158, 11, 0.16);
    border: 1px solid rgba(245, 158, 11, 0.42);
  }}
  .project-card h3 {{
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.22rem;
    font-weight: 700;
    margin-bottom: 0.65rem;
  }}
  .project-problem, .project-solution {{
    font-size: 0.87rem;
    line-height: 1.58;
    color: rgba(226, 217, 243, 0.84);
    margin-bottom: 0.65rem;
  }}
  .tech-row {{
    display: flex;
    flex-wrap: wrap;
    gap: 0.38rem;
    margin: 0.5rem 0 0.85rem;
  }}
  .tech-badge {{
    padding: 0.25rem 0.58rem;
    border-radius: 7px;
    font-size: 0.74rem;
    font-weight: 500;
    background: rgba(8, 12, 30, 0.9);
    border: 1px solid rgba(168, 85, 247, 0.26);
    color: #E9D5FF;
  }}
  .project-details {{
    margin-bottom: 1rem;
    font-size: 0.83rem;
    color: var(--lavender);
  }}
  .project-details summary {{
    cursor: pointer;
    font-weight: 600;
    color: var(--cyan);
    margin-bottom: 0.45rem;
  }}
  .project-details ul {{
    padding-left: 1.1rem;
    margin-top: 0.4rem;
    line-height: 1.5;
  }}
  .project-footer {{
    margin-top: auto;
    padding-top: 0.6rem;
  }}
  .project-footer .magnetic-btn {{
    width: 100%;
    justify-content: center;
    padding: 0.68rem 1rem;
    font-size: 0.84rem;
  }}

  /* Experience Timeline + Achievements */
  .exp-ach-grid {{
    display: grid;
    grid-template-columns: 1.25fr 0.95fr;
    gap: 1.75rem;
  }}
  .timeline {{
    position: relative;
    padding-left: 2rem;
  }}
  .timeline::before {{
    content: "";
    position: absolute;
    left: 7px;
    top: 8px;
    bottom: 8px;
    width: 2px;
    background: linear-gradient(180deg, var(--cyan), var(--purple), var(--magenta));
  }}
  .timeline-node {{
    position: absolute;
    left: 0;
    top: 24px;
    width: 16px;
    height: 16px;
    border-radius: 50%;
    background: var(--cyan);
    box-shadow: 0 0 18px var(--cyan);
    border: 3px solid #070B19;
  }}
  .exp-top {{
    display: flex;
    justify-content: space-between;
    align-items: flex-start;
    gap: 0.75rem;
    flex-wrap: wrap;
    margin-bottom: 0.75rem;
  }}
  .exp-role {{
    font-family: 'Space Grotesk', sans-serif;
    font-size: 1.25rem;
    font-weight: 700;
  }}
  .exp-org {{ color: #C084FC; font-weight: 600; margin-top: 0.15rem; }}
  .exp-list {{
    padding-left: 1.15rem;
    color: rgba(226, 217, 243, 0.88);
    font-size: 0.9rem;
    line-height: 1.62;
    margin: 0.65rem 0 0.9rem;
  }}
  .metric-big {{
    font-family: 'Space Grotesk', sans-serif;
    font-size: 2.8rem;
    font-weight: 700;
    line-height: 1;
    background: linear-gradient(135deg, var(--cyan), #C084FC, var(--magenta));
    -webkit-background-clip: text;
    background-clip: text;
    color: transparent;
    margin-bottom: 0.45rem;
  }}

  /* Contact Banner */
  .contact-box {{
    text-align: center;
    padding: 2.6rem 2rem;
    border-radius: 26px;
    background: linear-gradient(135deg, rgba(24, 20, 62, 0.88), rgba(14, 28, 68, 0.88));
    border: 1px solid rgba(34, 211, 238, 0.35);
    box-shadow: 0 24px 60px -20px rgba(139, 92, 246, 0.42);
  }}
  .contact-box .btn-row {{
    justify-content: center;
    margin-top: 1.5rem;
  }}

  /* Scroll Reveal */
  .reveal {{
    opacity: 0;
    transform: translateY(26px);
    transition: opacity 0.65s cubic-bezier(0.22, 1, 0.36, 1), transform 0.65s cubic-bezier(0.22, 1, 0.36, 1);
  }}
  .reveal.is-visible {{
    opacity: 1;
    transform: translateY(0);
  }}

  /* Responsive */
  @media (max-width: 980px) {{
    .hero-grid, .about-grid, .exp-ach-grid {{ grid-template-columns: 1fr; }}
    .skills-grid, .projects-grid {{ grid-template-columns: repeat(2, minmax(0, 1fr)); }}
    .hero {{ min-height: auto; padding: 2.25rem 0 2.75rem; }}
    .avatar-wrap {{ max-width: 260px; }}
  }}
  @media (max-width: 640px) {{
    .skills-grid, .projects-grid {{ grid-template-columns: 1fr; }}
    .nav-links {{ display: none; }}
    section {{ padding: 3rem 0; }}
  }}

  @media (prefers-reduced-motion: reduce) {{
    .orb, .avatar-wrap, .avatar-frame, .hero-title, .pulse-dot {{ animation: none !important; }}
    .reveal {{ opacity: 1; transform: none; transition: none; }}
  }}
</style>
</head>
<body>
  <div id="cursor-spotlight"></div>
  <div class="orb orb-1"></div>
  <div class="orb orb-2"></div>
  <div class="orb orb-3"></div>

  <header class="navbar">
    <div class="nav-inner">
      <a class="brand" href="#top">
        <span class="brand-badge">MS</span>
        <span>{esc(p["name"])}</span>
      </a>
      <nav class="nav-links" aria-label="Portfolio sections">
        <a href="#about">About</a>
        <a href="#skills">Skills</a>
        <a href="#projects">Projects</a>
        <a href="#experience">Experience</a>
        <a href="#contact">Contact</a>
      </nav>
    </div>
  </header>

  <main class="container" id="top">
    <!-- HERO -->
    <section class="hero" style="border-top:none;">
      <canvas id="particle-canvas"></canvas>
      <div class="hero-grid">
        <div>
          <div class="availability">
            <span class="pulse-dot"></span>
            <span>Open to Internship &amp; Entry-Level Opportunities</span>
          </div>
          <div class="hero-kicker">{esc(p["name"])} <span>&bull;</span> {esc(p["title"])}</div>
          <h1 class="hero-title">Transforming Data Into Decisions. Building Intelligent Solutions.</h1>
          <p class="hero-desc">
            I turn complex data into meaningful business insights and build intelligent automation solutions
            that make decision-making smarter and faster.
          </p>
          <div class="btn-row">
            <a class="magnetic-btn btn-primary" href="#projects">
              <span>Explore My Projects</span>
              <span aria-hidden="true">↘</span>
            </a>
            <a class="magnetic-btn btn-outline" href="#contact">
              <span>Connect With Me</span>
            </a>
          </div>
          <div class="social-strip">
            <a class="social-pill" href="{esc(links["github"])}" target="_blank" rel="noopener noreferrer">GitHub ↗</a>
            <a class="social-pill" href="{esc(links["linkedin"])}" target="_blank" rel="noopener noreferrer">LinkedIn ↗</a>
            <a class="social-pill" href="mailto:{esc(links["email"])}">{esc(links["email"])} ✉</a>
          </div>
        </div>

        <div class="avatar-wrap">
          <div class="avatar-glow"></div>
          <div class="avatar-frame">
            <div class="avatar-inner">
              {avatar_img}
            </div>
          </div>
        </div>
      </div>
    </section>

    <!-- ABOUT & EDUCATION -->
    <section id="about">
      <div class="reveal">
        <span class="sec-tag">About &amp; Education</span>
        <h2 class="sec-title">Analytical Thinking Meets Intelligent Automation</h2>
      </div>
      <div class="about-grid">
        <div class="glow-card reveal" style="--card-accent:#22D3EE;">
          <p class="about-text">{esc(p["introduction"])}</p>
          <p class="about-text">
            My goal is to combine analytical thinking, technology and automation to solve real-world business problems.
          </p>
          <div style="font-size:0.75rem; font-weight:700; text-transform:uppercase; letter-spacing:0.08em; color:#22D3EE; margin:1rem 0 0.4rem;">
            Career Interests
          </div>
          <div>{interests_html}</div>
        </div>

        <div class="glow-card reveal" style="--card-accent:#A855F7; transition-delay:90ms;">
          <span class="sec-tag" style="margin-bottom:0.65rem;">Education</span>
          <h3 class="edu-degree">{esc(p["education"])}</h3>
          <p class="edu-uni">{esc(p["university"])}</p>
          <p class="edu-year">Expected Graduation: <strong>{esc(p["graduation_year"])}</strong></p>
          <p style="font-size:0.86rem; line-height:1.6; color:rgba(226,217,243,0.75);">
            Combining computational life-science foundations with hands-on SQL, Python, Business Intelligence, and AI-assisted workflow automation.
          </p>
        </div>
      </div>
    </section>

    <!-- SKILLS -->
    <section id="skills">
      <div class="reveal">
        <span class="sec-tag">Technical Stack</span>
        <h2 class="sec-title">Skills &amp; Technologies</h2>
        <p class="sec-sub">Tools and technologies I use across data analysis, relational modeling, business intelligence, and AI-powered workflow automation.</p>
      </div>
      <div class="skills-grid">
        {"".join(skills_cards_html)}
      </div>
    </section>

    <!-- PROJECTS -->
    <section id="projects">
      <div class="reveal">
        <span class="sec-tag">Featured Work</span>
        <h2 class="sec-title">Featured Analytics &amp; AI Projects</h2>
        <p class="sec-sub">End-to-end projects spanning AI-powered reporting automation, statistical A/B experimentation, and relational business intelligence.</p>
      </div>
      <div class="projects-grid">
        {"".join(projects_cards_html)}
      </div>
    </section>

    <!-- EXPERIENCE & ACHIEVEMENTS -->
    <section id="experience">
      <div class="exp-ach-grid">
        <div>
          <div class="reveal">
            <span class="sec-tag">Experience</span>
            <h2 class="sec-title">Internship Timeline</h2>
          </div>
          <div class="timeline">
            <div class="timeline-node"></div>
            <div class="glow-card reveal" style="--card-accent:#22D3EE;">
              <div class="exp-top">
                <div>
                  <h3 class="exp-role">{esc(intern["role"])}</h3>
                  <p class="exp-org">{esc(intern["organization"])}</p>
                </div>
                <span class="chip">{esc(intern["period"])}</span>
              </div>
              <p style="color:#38BDF8; font-weight:600; font-size:0.94rem;">Project: {esc(intern["project"])}</p>
              <ul class="exp-list">{intern_bullets}</ul>
              <div class="tech-row">{intern_tags}</div>
              <a class="magnetic-btn btn-outline" style="padding:0.58rem 1rem; font-size:0.82rem;" href="{esc(intern["github"])}" target="_blank" rel="noopener noreferrer">
                <span>View GitHub</span><span aria-hidden="true">↗</span>
              </a>
            </div>
          </div>
        </div>

        <div style="display:flex; flex-direction:column; gap:1.25rem;">
          <div class="reveal">
            <span class="sec-tag">Achievements &amp; Credentials</span>
            <h2 class="sec-title">Leadership &amp; Certifications</h2>
          </div>
          <div class="glow-card reveal" style="--card-accent:#EC4899;">
            <div class="metric-big">300+</div>
            <h3 style="font-family:'Space Grotesk',sans-serif; font-size:1.15rem; margin-bottom:0.55rem;">{esc(ach["title"])}</h3>
            <ul class="exp-list" style="margin:0;">{ach_bullets}</ul>
          </div>
          <div class="glow-card reveal" style="--card-accent:#2DD4BF; transition-delay:90ms;">
            <span class="sec-tag" style="margin-bottom:0.5rem;">Certification</span>
            <h3 style="font-family:'Space Grotesk',sans-serif; font-size:1.15rem;">{esc(cert["title"])}</h3>
            <p style="color:var(--cyan); font-size:0.9rem; margin-top:0.25rem;">Issued by {esc(cert["issuer"])}</p>
          </div>
        </div>
      </div>
    </section>

    <!-- CONTACT -->
    <section id="contact">
      <div class="contact-box reveal">
        <span class="sec-tag">Get In Touch</span>
        <h2 class="sec-title" style="margin-top:0.35rem;">Let's Build Something Meaningful Together.</h2>
        <p style="color:rgba(226,217,243,0.86); max-width:620px; margin:0.65rem auto 0; line-height:1.65;">
          I'm open to entry-level opportunities, internships, collaborations and interesting projects
          in Data Analytics, Data Engineering and AI Automation.
        </p>
        <div class="btn-row">
          <a class="magnetic-btn btn-primary" href="mailto:{esc(links["email"])}">
            <span>Email: {esc(links["email"])}</span>
          </a>
          <a class="magnetic-btn btn-outline" href="{esc(links["github"])}" target="_blank" rel="noopener noreferrer">
            <span>GitHub ↗</span>
          </a>
          <a class="magnetic-btn btn-outline" href="{esc(links["linkedin"])}" target="_blank" rel="noopener noreferrer">
            <span>LinkedIn ↗</span>
          </a>
        </div>
        <p style="margin-top:1.75rem; font-size:0.78rem; color:rgba(226,217,243,0.55);">
          &copy; <span id="yr"></span> {esc(p["name"])} &bull; Scroll up to switch to <strong>Shadik AI Assistant</strong>
        </p>
      </div>
    </section>
  </main>

  <script>
    document.getElementById('yr').textContent = {year_js};

    // 1. Mouse-Following Spotlight (rAF-throttled)
    let rafSpotlight = 0;
    let lastX = 0, lastY = 0;
    document.addEventListener('pointermove', (e) => {{
      lastX = e.clientX;
      lastY = e.clientY;
      if (!rafSpotlight) {{
        rafSpotlight = requestAnimationFrame(() => {{
          document.documentElement.style.setProperty('--mx', lastX + 'px');
          document.documentElement.style.setProperty('--my', lastY + 'px');
          rafSpotlight = 0;
        }});
      }}
    }}, {{ passive: true }});

    // 2. Moving Glow Inside Project / Skill / Glass Cards
    document.querySelectorAll('.glow-card').forEach((card) => {{
      card.addEventListener('pointermove', (e) => {{
        const rect = card.getBoundingClientRect();
        card.style.setProperty('--cx', (e.clientX - rect.left) + 'px');
        card.style.setProperty('--cy', (e.clientY - rect.top) + 'px');
      }}, {{ passive: true }});
    }});

    // 3. Magnetic Hover Effect on Buttons
    document.querySelectorAll('.magnetic-btn').forEach((btn) => {{
      btn.addEventListener('pointermove', (e) => {{
        const r = btn.getBoundingClientRect();
        const dx = (e.clientX - (r.left + r.width / 2)) * 0.14;
        const dy = (e.clientY - (r.top + r.height / 2)) * 0.14;
        btn.style.transform = `translate3d(${{dx}}px, ${{dy}}px, 0)`;
      }});
      btn.addEventListener('pointerleave', () => {{
        btn.style.transform = 'translate3d(0, 0, 0)';
      }});
    }});

    // 4. Scroll-Reveal Animations via IntersectionObserver
    const observer = new IntersectionObserver((entries) => {{
      entries.forEach((entry) => {{
        if (entry.isIntersecting) {{
          entry.target.classList.add('is-visible');
          observer.unobserve(entry.target);
        }}
      }});
    }}, {{ threshold: 0.08 }});
    document.querySelectorAll('.reveal').forEach((el) => observer.observe(el));

    // 5. Lightweight Particle Network Canvas (pauses when Hero is off-screen)
    const canvas = document.getElementById('particle-canvas');
    if (canvas && !window.matchMedia('(prefers-reduced-motion: reduce)').matches) {{
      const ctx = canvas.getContext('2d');
      let w = 0, h = 0, active = true, rafId = 0;
      const maxDistSq = 125 * 125;
      const pts = Array.from({{ length: 22 }}, () => ({{
        x: Math.random(),
        y: Math.random(),
        vx: (Math.random() - 0.5) * 0.00045,
        vy: (Math.random() - 0.5) * 0.00045,
        r: Math.random() * 1.6 + 0.8,
        c: Math.random() > 0.5 ? '#22D3EE' : '#A855F7',
      }}));
      const resize = () => {{
        w = canvas.width = canvas.offsetWidth;
        h = canvas.height = canvas.offsetHeight;
      }};
      resize();
      window.addEventListener('resize', resize, {{ passive: true }});
      const draw = () => {{
        if (!active) return;
        ctx.clearRect(0, 0, w, h);
        for (let i = 0; i < pts.length; i++) {{
          const p = pts[i];
          p.x = (p.x + p.vx + 1) % 1;
          p.y = (p.y + p.vy + 1) % 1;
          const px = p.x * w, py = p.y * h;
          ctx.beginPath();
          ctx.arc(px, py, p.r, 0, Math.PI * 2);
          ctx.fillStyle = p.c;
          ctx.globalAlpha = 0.65;
          ctx.fill();
          for (let j = i + 1; j < pts.length; j++) {{
            const q = pts[j];
            const dx = px - q.x * w, dy = py - q.y * h;
            const distSq = dx * dx + dy * dy;
            if (distSq < maxDistSq) {{
              ctx.beginPath();
              ctx.moveTo(px, py);
              ctx.lineTo(q.x * w, q.y * h);
              ctx.strokeStyle = 'rgba(139, 92, 246, 0.22)';
              ctx.globalAlpha = 1 - distSq / maxDistSq;
              ctx.lineWidth = 0.8;
              ctx.stroke();
            }}
          }}
        }}
        rafId = requestAnimationFrame(draw);
      }};
      new IntersectionObserver((entries) => {{
        const vis = entries[0].isIntersecting;
        if (vis && !active) {{
          active = true;
          rafId = requestAnimationFrame(draw);
        }} else if (!vis) {{
          active = false;
          cancelAnimationFrame(rafId);
        }}
      }}).observe(canvas);
      rafId = requestAnimationFrame(draw);
    }}

    // 6. Debounced Streamlit iframe height sync
    let heightTimer = 0;
    const syncHeight = () => {{
      clearTimeout(heightTimer);
      heightTimer = setTimeout(() => {{
        try {{
          if (window.frameElement) {{
            window.frameElement.style.height = document.documentElement.scrollHeight + 'px';
          }}
        }} catch (e) {{}}
      }}, 80);
    }};
    window.addEventListener('load', syncHeight);
    window.addEventListener('resize', syncHeight, {{ passive: true }});
    syncHeight();
  </script>
</body>
</html>
"""
