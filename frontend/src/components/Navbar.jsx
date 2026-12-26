import { useEffect, useRef, useState } from "react";
import { motion } from "framer-motion";
import { Download, Github, Linkedin, Menu, Sparkles, X } from "lucide-react";
import { PERSONAL_INFO, SOCIAL_LINKS } from "../data/portfolio";

const NAV_ITEMS = [
  { id: "home", label: "Home", href: "#home" },
  { id: "about", label: "About", href: "#about" },
  { id: "skills", label: "Skills", href: "#skills" },
  { id: "projects", label: "Projects", href: "#projects" },
  { id: "experience", label: "Experience", href: "#experience" },
  { id: "achievements", label: "Achievements", href: "#achievements" },
  { id: "certifications", label: "Certifications", href: "#certifications" },
  { id: "contact", label: "Contact", href: "#contact" },
];

export default function Navbar({ onDownloadResume, onOpenShadikAI, onMissingLink }) {
  const [scrolled, setScrolled] = useState(false);
  const [activeSection, setActiveSection] = useState("home");
  const [mobileOpen, setMobileOpen] = useState(false);
  const drawerRef = useRef(null);

  useEffect(() => {
    const onScroll = () => setScrolled(window.scrollY > 20);
    window.addEventListener("scroll", onScroll, { passive: true });
    return () => window.removeEventListener("scroll", onScroll);
  }, []);

  useEffect(() => {
    const sections = NAV_ITEMS.map((item) => document.getElementById(item.id)).filter(Boolean);
    if (!sections.length) return undefined;

    const observer = new IntersectionObserver(
      (entries) => {
        entries.forEach((entry) => {
          if (entry.isIntersecting) {
            setActiveSection(entry.target.id);
          }
        });
      },
      { rootMargin: "-35% 0px -55% 0px", threshold: 0.01 }
    );

    sections.forEach((sec) => observer.observe(sec));
    return () => observer.disconnect();
  }, []);

  useEffect(() => {
    const dialog = drawerRef.current;
    if (!dialog) return;
    if (mobileOpen && !dialog.open) {
      dialog.showModal();
    } else if (!mobileOpen && dialog.open) {
      dialog.close();
    }
  }, [mobileOpen]);

  const handleLinkedInClick = (e) => {
    if (!SOCIAL_LINKS.linkedin) {
      e.preventDefault();
      onMissingLink("LinkedIn profile URL is not configured yet. Add it in frontend/src/data/portfolio.js.");
    }
  };

  return (
    <>
      <header
        className={`sticky top-0 z-40 transition-all duration-300 ${
          scrolled
            ? "border-b border-cyan-400/20 bg-[#070B19]/85 backdrop-blur-xl shadow-lg shadow-purple-950/30"
            : "border-b border-white/5 bg-[#070B19]/60 backdrop-blur-md"
        }`}
      >
        <nav
          aria-label="Primary navigation"
          className="mx-auto flex max-w-7xl items-center justify-between px-4 py-3.5 sm:px-6 lg:px-8"
        >
          <a
            href="#home"
            className="group flex items-center gap-2.5 font-display text-lg font-bold tracking-tight text-white"
          >
            <span className="flex h-8 w-8 items-center justify-center rounded-lg accent-gradient-bg text-sm font-bold text-white shadow-md shadow-cyan-500/25 transition-transform group-hover:scale-105">
              MS
            </span>
            <span className="hidden bg-gradient-to-r from-white to-purple-200 bg-clip-text text-transparent sm:inline">
              {PERSONAL_INFO.fullName}
            </span>
            <span className="sm:hidden">{PERSONAL_INFO.shortName}</span>
          </a>

          <ul className="hidden items-center gap-1 lg:flex">
            {NAV_ITEMS.map((item) => {
              const isActive = activeSection === item.id;
              return (
                <li key={item.href} className="relative">
                  <a
                    href={item.href}
                    className={`relative z-10 block rounded-lg px-3 py-1.5 text-sm font-medium transition-colors ${
                      isActive ? "text-white" : "text-purple-200/70 hover:text-white"
                    }`}
                  >
                    {item.label}
                  </a>
                  {isActive && (
                    <motion.span
                      layoutId="activeNavPill"
                      transition={{ type: "spring", stiffness: 380, damping: 30 }}
                      className="absolute inset-0 rounded-lg border border-cyan-400/35 bg-gradient-to-r from-purple-500/20 to-cyan-500/20"
                    />
                  )}
                </li>
              );
            })}
          </ul>

          <div className="flex items-center gap-2">
            <a
              href={SOCIAL_LINKS.github}
              target="_blank"
              rel="noopener noreferrer"
              aria-label="GitHub Profile"
              className="hidden rounded-lg border border-purple-400/20 bg-[#12172E] p-2 text-purple-200 transition-colors hover:border-cyan-400/50 hover:text-white sm:inline-flex"
            >
              <Github className="h-4 w-4" aria-hidden="true" />
            </a>

            <a
              href={SOCIAL_LINKS.linkedin || "#contact"}
              target={SOCIAL_LINKS.linkedin ? "_blank" : undefined}
              rel={SOCIAL_LINKS.linkedin ? "noopener noreferrer" : undefined}
              onClick={handleLinkedInClick}
              aria-label="LinkedIn Profile"
              className="hidden rounded-lg border border-purple-400/20 bg-[#12172E] p-2 text-purple-200 transition-colors hover:border-cyan-400/50 hover:text-white sm:inline-flex"
            >
              <Linkedin className="h-4 w-4" aria-hidden="true" />
            </a>

            <button
              type="button"
              onClick={onOpenShadikAI}
              className="hidden items-center gap-1.5 rounded-lg border border-cyan-400/40 bg-cyan-500/10 px-3 py-2 text-xs font-semibold text-cyan-200 transition-all hover:bg-cyan-500/20 md:inline-flex"
            >
              <Sparkles className="h-3.5 w-3.5 text-cyan-300" aria-hidden="true" />
              <span>Shadik AI</span>
            </button>

            <button
              type="button"
              onClick={onDownloadResume}
              className="hidden items-center gap-1.5 rounded-lg glow-button px-3.5 py-2 text-xs font-semibold text-white shadow-md shadow-purple-500/25 sm:inline-flex"
            >
              <Download className="h-3.5 w-3.5" aria-hidden="true" />
              <span>Resume</span>
            </button>

            <button
              type="button"
              onClick={() => setMobileOpen(true)}
              aria-label="Open navigation menu"
              aria-expanded={mobileOpen}
              aria-controls="mobile-nav-drawer"
              className="inline-flex rounded-lg border border-purple-400/25 bg-[#12172E] p-2 text-purple-100 transition-colors hover:border-cyan-400/50 hover:text-white lg:hidden"
            >
              <Menu className="h-5 w-5" aria-hidden="true" />
            </button>
          </div>
        </nav>
      </header>

      <dialog
        ref={drawerRef}
        id="mobile-nav-drawer"
        aria-label="Mobile navigation"
        onClose={() => setMobileOpen(false)}
        onClick={(e) => {
          if (e.target === drawerRef.current) setMobileOpen(false);
        }}
        className="fixed inset-0 m-0 ml-auto h-full max-h-none w-80 max-w-[85vw] border-l border-purple-500/25 bg-gradient-to-b from-[#070B19] via-[#110B29] to-[#09132E] p-6 text-white shadow-2xl"
      >
        <div className="flex items-center justify-between border-b border-white/10 pb-4">
          <span className="font-display text-lg font-bold">{PERSONAL_INFO.fullName}</span>
          <button
            type="button"
            autoFocus
            onClick={() => setMobileOpen(false)}
            aria-label="Close navigation menu"
            className="rounded-lg p-2 text-purple-200 transition-colors hover:bg-white/10 hover:text-white"
          >
            <X className="h-5 w-5" aria-hidden="true" />
          </button>
        </div>

        <ul className="mt-6 flex flex-col gap-1.5">
          {NAV_ITEMS.map((item) => {
            const isActive = activeSection === item.id;
            return (
              <li key={item.href}>
                <a
                  href={item.href}
                  onClick={() => setMobileOpen(false)}
                  className={`block rounded-lg px-3.5 py-2.5 text-sm font-medium transition-colors ${
                    isActive
                      ? "border border-cyan-400/35 bg-gradient-to-r from-purple-500/20 to-cyan-500/20 text-white"
                      : "text-purple-200/80 hover:bg-white/5 hover:text-white"
                  }`}
                >
                  {item.label}
                </a>
              </li>
            );
          })}
        </ul>

        <div className="mt-8 flex flex-col gap-3 border-t border-white/10 pt-6">
          <button
            type="button"
            onClick={() => {
              setMobileOpen(false);
              onOpenShadikAI();
            }}
            className="flex w-full items-center justify-center gap-2 rounded-xl border border-cyan-400/40 bg-cyan-500/15 px-4 py-2.5 text-sm font-semibold text-cyan-200"
          >
            <Sparkles className="h-4 w-4 text-cyan-300" aria-hidden="true" />
            <span>Talk to Shadik AI</span>
          </button>

          <button
            type="button"
            onClick={() => {
              setMobileOpen(false);
              onDownloadResume();
            }}
            className="flex w-full items-center justify-center gap-2 rounded-xl glow-button px-4 py-2.5 text-sm font-semibold text-white"
          >
            <Download className="h-4 w-4" aria-hidden="true" />
            <span>Download Resume</span>
          </button>

          <div className="mt-2 flex items-center justify-center gap-3">
            <a
              href={SOCIAL_LINKS.github}
              target="_blank"
              rel="noopener noreferrer"
              aria-label="GitHub Profile"
              className="rounded-lg border border-white/15 bg-[#12172E] p-2.5 text-purple-200 hover:text-white"
            >
              <Github className="h-4 w-4" aria-hidden="true" />
            </a>
            <a
              href={SOCIAL_LINKS.linkedin || "#contact"}
              target={SOCIAL_LINKS.linkedin ? "_blank" : undefined}
              rel={SOCIAL_LINKS.linkedin ? "noopener noreferrer" : undefined}
              onClick={(e) => {
                handleLinkedInClick(e);
                setMobileOpen(false);
              }}
              aria-label="LinkedIn Profile"
              className="rounded-lg border border-white/15 bg-[#12172E] p-2.5 text-purple-200 hover:text-white"
            >
              <Linkedin className="h-4 w-4" aria-hidden="true" />
            </a>
          </div>
        </div>
      </dialog>
    </>
  );
}
