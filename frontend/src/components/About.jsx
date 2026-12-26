import { motion } from "framer-motion";
import { Compass, Github, GraduationCap, Linkedin, Mail, MapPin, User } from "lucide-react";
import { EDUCATION, PERSONAL_INFO, SOCIAL_LINKS } from "../data/portfolio";
import profileImg from "../assets/profile.jpg";

export default function About() {
  return (
    <section
      id="about"
      className="relative overflow-hidden border-b border-purple-500/15 bg-gradient-to-b from-[#0C122B] via-[#100D2E] to-[#0A1026] py-20 sm:py-28"
    >
      <div
        aria-hidden="true"
        className="pointer-events-none absolute top-12 right-0 h-72 w-72 rounded-full bg-cyan-500/15 blur-[110px]"
      />
      <div
        aria-hidden="true"
        className="pointer-events-none absolute bottom-0 left-0 h-72 w-72 rounded-full bg-purple-600/15 blur-[110px]"
      />

      <div className="relative mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
        <motion.div
          initial={{ opacity: 0, y: 18 }}
          whileInView={{ opacity: 1, y: 0 }}
          viewport={{ once: true, amount: 0.2 }}
          transition={{ duration: 0.5 }}
          className="grid gap-10 lg:grid-cols-12 lg:items-start"
        >
          {/* Left: Introduction */}
          <div className="lg:col-span-7">
            <div className="inline-flex items-center gap-2 rounded-full border border-purple-400/35 bg-purple-500/15 px-3.5 py-1 text-xs font-medium text-purple-200">
              <User className="h-3.5 w-3.5 text-cyan-300" aria-hidden="true" />
              <span>About Me</span>
            </div>

            <h2 className="mt-4 font-display text-3xl font-bold tracking-tight text-white sm:text-4xl">
              Analytical Thinking Meets{" "}
              <span className="bg-gradient-to-r from-cyan-300 via-purple-300 to-pink-300 bg-clip-text text-transparent">
                Intelligent Automation
              </span>
            </h2>

            <div className="mt-6 space-y-4 text-base leading-relaxed text-[#E2D9F3]/85">
              {PERSONAL_INFO.introduction.map((paragraph, idx) => (
                <p key={idx}>{paragraph}</p>
              ))}
            </div>

            {/* Career Interests */}
            <div className="mt-8">
              <p className="flex items-center gap-2 text-xs font-semibold tracking-wider text-cyan-300 uppercase">
                <Compass className="h-3.5 w-3.5" aria-hidden="true" />
                <span>Target Roles &amp; Career Interests</span>
              </p>
              <div className="mt-3 flex flex-wrap gap-2.5">
                {PERSONAL_INFO.careerInterests.map((interest) => (
                  <span
                    key={interest}
                    className="rounded-xl border border-cyan-400/30 bg-gradient-to-r from-purple-500/15 to-cyan-500/15 px-4 py-1.5 text-sm font-medium text-white shadow-sm shadow-purple-500/10"
                  >
                    {interest}
                  </span>
                ))}
              </div>
            </div>
          </div>

          {/* Right: Modern Glass Profile & Education Cards */}
          <div className="space-y-6 lg:col-span-5">
            <motion.div
              whileHover={{ y: -3 }}
              transition={{ duration: 0.25 }}
              className="glass-card glass-card-hover flex items-center gap-4 rounded-2xl border-cyan-400/25 p-4 sm:p-5"
            >
              <div className="neon-avatar-frame shrink-0 rounded-2xl p-[2px]">
                <img
                  src={profileImg}
                  alt={`${PERSONAL_INFO.fullName} profile`}
                  className="h-20 w-20 rounded-[14px] bg-[#0B0E1D] object-cover sm:h-24 sm:w-24"
                />
              </div>
              <div className="min-w-0">
                <h3 className="font-display text-lg font-bold text-white">
                  {PERSONAL_INFO.fullName}
                </h3>
                <p className="mt-0.5 text-xs font-medium text-cyan-300">
                  {PERSONAL_INFO.title}
                </p>
                <div className="mt-3 flex items-center gap-2">
                  <a
                    href={SOCIAL_LINKS.github}
                    target="_blank"
                    rel="noopener noreferrer"
                    aria-label="GitHub Profile"
                    className="rounded-lg border border-purple-400/25 bg-[#0A0F24] p-2 text-cyan-300 transition-colors hover:border-cyan-400 hover:text-white"
                  >
                    <Github className="h-4 w-4" aria-hidden="true" />
                  </a>
                  <a
                    href={SOCIAL_LINKS.linkedin}
                    target="_blank"
                    rel="noopener noreferrer"
                    aria-label="LinkedIn Profile"
                    className="rounded-lg border border-purple-400/25 bg-[#0A0F24] p-2 text-blue-400 transition-colors hover:border-blue-400 hover:text-white"
                  >
                    <Linkedin className="h-4 w-4" aria-hidden="true" />
                  </a>
                  <a
                    href={`mailto:${SOCIAL_LINKS.email}`}
                    aria-label="Email Mohammad Shadik"
                    className="rounded-lg border border-purple-400/25 bg-[#0A0F24] p-2 text-pink-400 transition-colors hover:border-pink-400 hover:text-white"
                  >
                    <Mail className="h-4 w-4" aria-hidden="true" />
                  </a>
                </div>
              </div>
            </motion.div>

            <div className="glass-card glass-card-hover rounded-2xl p-6 sm:p-8">
              <div className="flex items-center justify-between">
                <span className="inline-flex h-11 w-11 items-center justify-center rounded-xl accent-gradient-bg text-white shadow-lg shadow-cyan-500/25">
                  <GraduationCap className="h-5 w-5" aria-hidden="true" />
                </span>
                <span className="rounded-full border border-cyan-400/35 bg-cyan-500/15 px-3 py-1 text-xs font-medium text-cyan-200">
                  {EDUCATION.status}
                </span>
              </div>

              <p className="mt-6 text-xs font-semibold tracking-wider text-purple-300 uppercase">
                Education
              </p>
              <h3 className="mt-2 font-display text-xl font-bold text-white">
                {EDUCATION.degree}
              </h3>
              <p className="mt-2 text-base font-medium text-cyan-300">
                {EDUCATION.university}
              </p>

              <div className="mt-5 flex items-center gap-2 text-sm text-[#E2D9F3]/80">
                <MapPin className="h-4 w-4 text-pink-400" aria-hidden="true" />
                <span>{EDUCATION.location}</span>
              </div>

              <div className="mt-6 border-t border-white/10 pt-5 text-xs leading-relaxed text-[#E2D9F3]/70">
                Combining computational life-science foundations with hands-on SQL, Python, Business Intelligence, and AI-assisted workflow automation.
              </div>
            </div>
          </div>
        </motion.div>
      </div>
    </section>
  );
}
