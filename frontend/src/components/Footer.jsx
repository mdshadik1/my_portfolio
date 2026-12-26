import { Github, Linkedin, Mail, Sparkles } from "lucide-react";
import { PERSONAL_INFO, SOCIAL_LINKS } from "../data/portfolio";

export default function Footer({ onOpenShadikAI }) {
  return (
    <>
      <footer className="border-t border-cyan-500/15 bg-[#060916] py-10">
        <div className="mx-auto flex max-w-7xl flex-col items-center justify-between gap-4 px-4 text-center sm:flex-row sm:px-6 sm:text-left lg:px-8">
          <div>
            <p className="text-sm text-[#E2D9F3]/85">
              &copy; {new Date().getFullYear()} {PERSONAL_INFO.fullName}. Built with React, Vite &amp; Tailwind CSS.
            </p>
            <p className="mt-1 text-xs text-purple-200/60">
              {PERSONAL_INFO.title} &bull; {PERSONAL_INFO.location}
            </p>
          </div>

          <div className="flex items-center gap-2.5">
            <a
              href={SOCIAL_LINKS.github}
              target="_blank"
              rel="noopener noreferrer"
              aria-label="GitHub Profile"
              className="rounded-lg border border-purple-400/25 bg-[#12172E] p-2 text-cyan-300 transition-colors hover:border-cyan-400 hover:text-white"
            >
              <Github className="h-4 w-4" aria-hidden="true" />
            </a>
            <a
              href={SOCIAL_LINKS.linkedin}
              target="_blank"
              rel="noopener noreferrer"
              aria-label="LinkedIn Profile"
              className="rounded-lg border border-purple-400/25 bg-[#12172E] p-2 text-blue-400 transition-colors hover:border-blue-400 hover:text-white"
            >
              <Linkedin className="h-4 w-4" aria-hidden="true" />
            </a>
            <a
              href={`mailto:${SOCIAL_LINKS.email}`}
              aria-label="Email Mohammad Shadik"
              className="rounded-lg border border-purple-400/25 bg-[#12172E] p-2 text-pink-400 transition-colors hover:border-pink-400 hover:text-white"
            >
              <Mail className="h-4 w-4" aria-hidden="true" />
            </a>
          </div>
        </div>
      </footer>

      {/* Floating Shadik AI Invitation */}
      <button
        type="button"
        onClick={onOpenShadikAI}
        aria-label="Talk to Shadik AI assistant"
        className="glow-button fixed right-5 bottom-5 z-30 inline-flex items-center gap-2 rounded-full px-4 py-3 text-xs font-semibold text-white shadow-xl shadow-cyan-500/30 focus:outline-none focus-visible:ring-2 focus-visible:ring-cyan-400 sm:right-6 sm:bottom-6"
      >
        <Sparkles className="h-4 w-4" aria-hidden="true" />
        <span>Ask Shadik AI</span>
      </button>
    </>
  );
}
