import { motion } from "framer-motion";
import { ArrowDownRight, Download, Github, Linkedin, Mail, Sparkles } from "lucide-react";
import { PERSONAL_INFO, SOCIAL_LINKS } from "../data/portfolio";
import profileImg from "../assets/profile.jpg";

const FLOATING_PARTICLES = [
  { top: "14%", left: "10%", size: 6, color: "bg-cyan-400", delay: 0 },
  { top: "24%", right: "14%", size: 8, color: "bg-purple-400", delay: 0.6 },
  { top: "68%", left: "18%", size: 5, color: "bg-pink-400", delay: 1.2 },
  { top: "74%", right: "10%", size: 7, color: "bg-blue-400", delay: 0.3 },
  { top: "42%", left: "48%", size: 4, color: "bg-cyan-300", delay: 1.5 },
  { top: "16%", right: "36%", size: 5, color: "bg-violet-400", delay: 0.9 },
];

export default function Hero({ onDownloadResume, onOpenShadikAI, onMissingLink }) {
  const handleLinkedIn = (e) => {
    if (!SOCIAL_LINKS.linkedin) {
      e.preventDefault();
      onMissingLink("LinkedIn profile URL is not configured yet. Add it in frontend/src/data/portfolio.js.");
    }
  };

  const handleEmail = (e) => {
    if (!SOCIAL_LINKS.email) {
      e.preventDefault();
      onMissingLink("Professional email is not configured yet. Add it in frontend/src/data/portfolio.js.");
    }
  };

  return (
    <section
      id="home"
      className="relative overflow-hidden border-b border-cyan-500/15 bg-gradient-to-br from-[#070B19] via-[#130C33] to-[#0A1838] pt-16 pb-24 sm:pt-24 sm:pb-32"
    >
      {/* Cyber Grid Overlay */}
      <div aria-hidden="true" className="cyber-grid pointer-events-none absolute inset-0 opacity-65" />

      {/* Vibrant Glowing Orbs */}
      <motion.div
        aria-hidden="true"
        animate={{ scale: [1, 1.12, 1], opacity: [0.32, 0.48, 0.32] }}
        transition={{ duration: 8, repeat: Infinity, ease: "easeInOut" }}
        className="pointer-events-none absolute -top-28 -left-20 h-[420px] w-[420px] rounded-full bg-purple-600/30 blur-[120px]"
      />
      <motion.div
        aria-hidden="true"
        animate={{ scale: [1.05, 0.95, 1.05], opacity: [0.25, 0.42, 0.25] }}
        transition={{ duration: 9, repeat: Infinity, ease: "easeInOut" }}
        className="pointer-events-none absolute top-1/4 -right-24 h-[380px] w-[420px] rounded-full bg-cyan-500/25 blur-[120px]"
      />
      <div
        aria-hidden="true"
        className="pointer-events-none absolute -bottom-24 left-1/3 h-[280px] w-[360px] rounded-full bg-pink-600/20 blur-[120px]"
      />

      {/* Animated Light Streaks */}
      <div aria-hidden="true" className="pointer-events-none absolute inset-0 overflow-hidden">
        <div className="light-streak absolute top-24 left-0 h-px w-64 bg-gradient-to-r from-transparent via-cyan-400/70 to-transparent" />
        <div
          className="light-streak absolute bottom-32 left-0 h-px w-72 bg-gradient-to-r from-transparent via-pink-400/60 to-transparent"
          style={{ animationDelay: "3.5s" }}
        />
      </div>

      {/* Floating Particles */}
      <div aria-hidden="true" className="pointer-events-none absolute inset-0">
        {FLOATING_PARTICLES.map((p, idx) => (
          <motion.span
            key={idx}
            style={{ top: p.top, left: p.left, right: p.right, width: p.size, height: p.size }}
            animate={{ y: [0, -14, 0], opacity: [0.35, 0.95, 0.35] }}
            transition={{ duration: 4 + (idx % 3), delay: p.delay, repeat: Infinity, ease: "easeInOut" }}
            className={`absolute rounded-full ${p.color} blur-[1px]`}
          />
        ))}
      </div>

      <div className="relative mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
        <div className="grid items-center gap-12 lg:grid-cols-12">
          {/* Left Column: Staggered Text Entrance */}
          <div className="lg:col-span-7">
            <motion.div
              initial={{ opacity: 0, y: 14 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.4 }}
              className="inline-flex items-center gap-2 rounded-full border border-cyan-400/35 bg-cyan-400/10 px-3.5 py-1.5 text-xs font-medium text-cyan-200 shadow-sm shadow-cyan-500/20"
            >
              <span className="relative flex h-2 w-2">
                <span className="absolute inline-flex h-full w-full animate-ping rounded-full bg-cyan-400 opacity-75" />
                <span className="relative inline-flex h-2 w-2 rounded-full bg-cyan-400" />
              </span>
              <span>{PERSONAL_INFO.availabilityLabel}</span>
            </motion.div>

            <motion.p
              initial={{ opacity: 0, y: 16 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.45, delay: 0.08 }}
              className="mt-6 font-display text-sm font-semibold tracking-[0.2em] text-purple-200 uppercase"
            >
              <span className="text-white">{PERSONAL_INFO.fullName}</span>
              <span className="mx-2 text-cyan-400">&bull;</span>
              <span className="text-cyan-300">{PERSONAL_INFO.title}</span>
            </motion.p>

            <motion.h1
              initial={{ opacity: 0, y: 18 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.5, delay: 0.16 }}
              className="mt-4 font-display text-4xl font-bold tracking-tight text-white sm:text-5xl lg:text-6xl lg:leading-[1.08]"
            >
              <span className="text-gradient">{PERSONAL_INFO.headline}</span>
            </motion.h1>

            <motion.p
              initial={{ opacity: 0, y: 18 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.5, delay: 0.24 }}
              className="mt-6 max-w-2xl text-base leading-relaxed text-[#E2D9F3]/85 sm:text-lg"
            >
              {PERSONAL_INFO.supportingText}
            </motion.p>

            {/* Primary CTAs */}
            <motion.div
              initial={{ opacity: 0, y: 18 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.5, delay: 0.32 }}
              className="mt-9 flex flex-wrap items-center gap-3.5"
            >
              <a
                href="#projects"
                className="glow-button inline-flex items-center gap-2 rounded-xl px-6 py-3.5 text-sm font-semibold text-white shadow-lg shadow-purple-600/30"
              >
                <span>Explore My Projects</span>
                <ArrowDownRight className="h-4 w-4" aria-hidden="true" />
              </a>

              <button
                type="button"
                onClick={onOpenShadikAI}
                className="inline-flex items-center gap-2 rounded-xl border border-cyan-400/50 bg-gradient-to-r from-cyan-500/15 to-purple-500/15 px-6 py-3.5 text-sm font-semibold text-cyan-100 shadow-lg shadow-cyan-500/15 transition-all hover:border-cyan-300 hover:bg-cyan-500/25 hover:shadow-cyan-500/30"
              >
                <Sparkles className="h-4 w-4 text-cyan-300" aria-hidden="true" />
                <span>Talk to Shadik AI</span>
              </button>

              <button
                type="button"
                onClick={onDownloadResume}
                className="inline-flex items-center gap-2 rounded-xl border border-white/15 bg-[#12172E]/90 px-5 py-3.5 text-sm font-semibold text-purple-100 transition-colors hover:border-purple-400/50 hover:text-white"
              >
                <Download className="h-4 w-4 text-purple-300" aria-hidden="true" />
                <span>Resume</span>
              </button>
            </motion.div>

            {/* Social Links */}
            <motion.div
              initial={{ opacity: 0, y: 14 }}
              animate={{ opacity: 1, y: 0 }}
              transition={{ duration: 0.45, delay: 0.4 }}
              className="mt-8 flex flex-wrap items-center gap-3"
            >
              <a
                href={SOCIAL_LINKS.github}
                target="_blank"
                rel="noopener noreferrer"
                aria-label="GitHub Profile"
                className="inline-flex items-center gap-2 rounded-lg border border-purple-400/25 bg-[#12172E]/80 px-3.5 py-2 text-xs font-medium text-purple-100 transition-all hover:border-cyan-400/60 hover:text-white hover:shadow-md hover:shadow-cyan-500/15"
              >
                <Github className="h-4 w-4 text-cyan-300" aria-hidden="true" />
                <span>GitHub</span>
              </a>

              <a
                href={SOCIAL_LINKS.linkedin || "#contact"}
                target={SOCIAL_LINKS.linkedin ? "_blank" : undefined}
                rel={SOCIAL_LINKS.linkedin ? "noopener noreferrer" : undefined}
                onClick={handleLinkedIn}
                aria-label="LinkedIn Profile"
                className="inline-flex items-center gap-2 rounded-lg border border-purple-400/25 bg-[#12172E]/80 px-3.5 py-2 text-xs font-medium text-purple-100 transition-all hover:border-cyan-400/60 hover:text-white hover:shadow-md hover:shadow-cyan-500/15"
              >
                <Linkedin className="h-4 w-4 text-blue-400" aria-hidden="true" />
                <span>LinkedIn</span>
              </a>

              <a
                href={SOCIAL_LINKS.email ? `mailto:${SOCIAL_LINKS.email}` : "#contact"}
                onClick={handleEmail}
                aria-label="Email Mohammad Shadik"
                className="inline-flex items-center gap-2 rounded-lg border border-purple-400/25 bg-[#12172E]/80 px-3.5 py-2 text-xs font-medium text-purple-100 transition-all hover:border-pink-400/60 hover:text-white hover:shadow-md hover:shadow-pink-500/15"
              >
                <Mail className="h-4 w-4 text-pink-400" aria-hidden="true" />
                <span>Email</span>
              </a>
            </motion.div>
          </div>

          {/* Right Column: Floating Dot-Matrix Portrait with Animated Neon Border */}
          <motion.div
            initial={{ opacity: 0, scale: 0.94 }}
            animate={{ opacity: 1, scale: 1 }}
            transition={{ duration: 0.65, delay: 0.15, ease: "easeOut" }}
            className="relative mx-auto w-full max-w-[290px] sm:max-w-[330px] lg:col-span-5 lg:max-w-[390px]"
          >
            {/* Soft Purple & Cyan Outer Glow */}
            <div
              aria-hidden="true"
              className="pointer-events-none absolute -inset-4 rounded-[2rem] bg-gradient-to-tr from-cyan-500/30 via-purple-600/30 to-pink-500/25 blur-2xl"
            />

            <motion.div
              animate={{ y: [0, -10, 0] }}
              transition={{ duration: 5.5, repeat: Infinity, ease: "easeInOut" }}
              className="neon-avatar-frame relative rounded-3xl p-[2.5px] shadow-2xl shadow-purple-600/30"
            >
              <div className="overflow-hidden rounded-[22px] bg-[#0B0E1D] p-1.5">
                <img
                  src={profileImg}
                  alt={`${PERSONAL_INFO.fullName} — dot-matrix portrait`}
                  className="aspect-square w-full rounded-2xl object-cover object-center"
                />
              </div>
            </motion.div>
          </motion.div>
        </div>
      </div>
    </section>
  );
}
