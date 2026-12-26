import { useState } from "react";
import { motion } from "framer-motion";
import { Check, Copy, Download, Github, Linkedin, Mail, Sparkles } from "lucide-react";
import { SOCIAL_LINKS } from "../data/portfolio";

export default function Contact({ onDownloadResume, onOpenShadikAI, onMissingLink, onCopySuccess }) {
  const [copied, setCopied] = useState(false);

  const handleCopyEmail = async () => {
    if (!SOCIAL_LINKS.email) {
      onMissingLink("Professional email is not configured yet. Add it in frontend/src/data/portfolio.js.");
      return;
    }
    try {
      await navigator.clipboard.writeText(SOCIAL_LINKS.email);
      setCopied(true);
      onCopySuccess(`Copied ${SOCIAL_LINKS.email} to clipboard.`);
      setTimeout(() => setCopied(false), 2000);
    } catch {
      onMissingLink("Unable to copy automatically. Please copy the email address manually.");
    }
  };

  const handleLinkedInClick = (e) => {
    if (!SOCIAL_LINKS.linkedin) {
      e.preventDefault();
      onMissingLink("LinkedIn profile URL is not configured yet. Add it in frontend/src/data/portfolio.js.");
    }
  };

  return (
    <section
      id="contact"
      className="relative overflow-hidden bg-gradient-to-br from-[#0B0F26] via-[#170C3B] to-[#0A183A] py-20 sm:py-28"
    >
      <div
        aria-hidden="true"
        className="pointer-events-none absolute -bottom-20 left-1/4 h-72 w-72 rounded-full bg-purple-600/25 blur-[130px]"
      />

      <div className="relative mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
        <motion.div
          initial={{ opacity: 0, y: 18 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, amount: 0.2 }}
          transition={{ duration: 0.5 }}
          className="glass-card relative overflow-hidden rounded-3xl border-cyan-400/25 bg-gradient-to-br from-[#141738]/90 via-[#1B1040]/85 to-[#0D1E42]/90 p-8 sm:p-12"
        >
          <div
            aria-hidden="true"
            className="pointer-events-none absolute -top-24 -right-24 h-72 w-72 rounded-full bg-cyan-500/25 blur-[100px]"
          />
          <div
            aria-hidden="true"
            className="pointer-events-none absolute -bottom-24 -left-24 h-64 w-64 rounded-full bg-pink-500/20 blur-[100px]"
          />

          <div className="relative grid gap-10 lg:grid-cols-12 lg:items-center">
            <div className="lg:col-span-7">
              <div className="inline-flex items-center gap-2 rounded-full border border-cyan-400/35 bg-cyan-500/15 px-3.5 py-1 text-xs font-medium text-cyan-200">
                <Mail className="h-3.5 w-3.5" aria-hidden="true" />
                <span>Get In Touch</span>
              </div>

              <h2 className="mt-4 font-display text-3xl font-bold tracking-tight text-white sm:text-4xl">
                Let&apos;s Build Something{" "}
                <span className="bg-gradient-to-r from-cyan-300 via-purple-300 to-pink-300 bg-clip-text text-transparent">
                  Meaningful Together.
                </span>
              </h2>

              <p className="mt-4 max-w-xl text-base leading-relaxed text-[#E2D9F3]/85">
                I&apos;m open to entry-level opportunities, internships, collaborations and interesting projects in Data Analytics, Data Engineering and AI Automation.
              </p>

              <div className="mt-8 flex flex-wrap items-center gap-3.5">
                <button
                  type="button"
                  onClick={onOpenShadikAI}
                  className="glow-button inline-flex items-center gap-2 rounded-xl px-6 py-3.5 text-sm font-semibold text-white shadow-lg shadow-purple-600/30"
                >
                  <Sparkles className="h-4 w-4" aria-hidden="true" />
                  <span>TALK TO SHADIK AI</span>
                </button>

                <button
                  type="button"
                  onClick={onDownloadResume}
                  className="inline-flex items-center gap-2 rounded-xl border border-purple-400/35 bg-[#090D20]/90 px-6 py-3.5 text-sm font-semibold text-white transition-colors hover:border-cyan-400/60"
                >
                  <Download className="h-4 w-4 text-cyan-300" aria-hidden="true" />
                  <span>Download Resume</span>
                </button>
              </div>
              <p className="mt-2.5 text-xs text-purple-200/70">
                Have questions about my work? Ask my AI assistant.
              </p>
            </div>

            <div className="space-y-3.5 lg:col-span-5">
              {/* Email Card with Copy Button */}
              <div className="flex items-center justify-between gap-3 rounded-2xl border border-purple-400/25 bg-[#080C1F]/85 p-4 transition-colors hover:border-pink-400/45">
                <div className="min-w-0">
                  <p className="text-xs font-medium text-pink-300">Email</p>
                  {SOCIAL_LINKS.email ? (
                    <a
                      href={`mailto:${SOCIAL_LINKS.email}`}
                      className="mt-0.5 block truncate text-sm font-semibold text-white hover:text-cyan-300"
                    >
                      {SOCIAL_LINKS.email}
                    </a>
                  ) : (
                    <p className="mt-0.5 text-sm text-zinc-400">
                      Configure in portfolio.js
                    </p>
                  )}
                </div>
                <button
                  type="button"
                  onClick={handleCopyEmail}
                  aria-label="Copy email address"
                  className="inline-flex shrink-0 items-center gap-1.5 rounded-lg border border-white/15 bg-[#12172E] px-3 py-2 text-xs font-medium text-purple-100 transition-colors hover:border-cyan-400/60 hover:text-white"
                >
                  {copied ? (
                    <>
                      <Check className="h-3.5 w-3.5 text-emerald-400" aria-hidden="true" />
                      <span>Copied</span>
                    </>
                  ) : (
                    <>
                      <Copy className="h-3.5 w-3.5" aria-hidden="true" />
                      <span>Copy</span>
                    </>
                  )}
                </button>
              </div>

              {/* GitHub */}
              <a
                href={SOCIAL_LINKS.github}
                target="_blank"
                rel="noopener noreferrer"
                className="flex items-center justify-between rounded-2xl border border-purple-400/25 bg-[#080C1F]/85 p-4 transition-colors hover:border-cyan-400/55"
              >
                <div className="flex items-center gap-3">
                  <span className="flex h-10 w-10 items-center justify-center rounded-xl border border-cyan-400/30 bg-[#12172E] text-cyan-300">
                    <Github className="h-5 w-5" aria-hidden="true" />
                  </span>
                  <div>
                    <p className="text-xs font-medium text-cyan-300">GitHub</p>
                    <p className="text-sm font-semibold text-white">github.com/mdshadik1</p>
                  </div>
                </div>
                <span className="text-xs text-cyan-300">Open ↗</span>
              </a>

              {/* LinkedIn */}
              <a
                href={SOCIAL_LINKS.linkedin || "#contact"}
                target={SOCIAL_LINKS.linkedin ? "_blank" : undefined}
                rel={SOCIAL_LINKS.linkedin ? "noopener noreferrer" : undefined}
                onClick={handleLinkedInClick}
                className="flex items-center justify-between rounded-2xl border border-purple-400/25 bg-[#080C1F]/85 p-4 transition-colors hover:border-blue-400/55"
              >
                <div className="flex items-center gap-3">
                  <span className="flex h-10 w-10 items-center justify-center rounded-xl border border-blue-400/30 bg-[#12172E] text-blue-400">
                    <Linkedin className="h-5 w-5" aria-hidden="true" />
                  </span>
                  <div>
                    <p className="text-xs font-medium text-blue-300">LinkedIn</p>
                    <p className="text-sm font-semibold text-white">
                      {SOCIAL_LINKS.linkedin ? "View LinkedIn Profile" : "Configure in portfolio.js"}
                    </p>
                  </div>
                </div>
                <span className="text-xs text-blue-300">
                  {SOCIAL_LINKS.linkedin ? "Open ↗" : "Setup"}
                </span>
              </a>
            </div>
          </div>
        </motion.div>
      </div>
    </section>
  );
}
