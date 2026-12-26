import { motion } from "framer-motion";
import { Briefcase, Calendar, Github, TrendingUp } from "lucide-react";
import { EXPERIENCE } from "../data/portfolio";

export default function Experience() {
  return (
    <section
      id="experience"
      className="relative overflow-hidden border-b border-cyan-500/15 bg-gradient-to-br from-[#070B19] via-[#0B1633] to-[#120D33] py-20 sm:py-28"
    >
      <div
        aria-hidden="true"
        className="pointer-events-none absolute top-16 left-10 h-64 w-64 rounded-full bg-cyan-500/15 blur-[110px]"
      />

      <div className="relative mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
        <div className="max-w-2xl">
          <div className="inline-flex items-center gap-2 rounded-full border border-cyan-400/35 bg-cyan-500/15 px-3.5 py-1 text-xs font-medium text-cyan-200">
            <Briefcase className="h-3.5 w-3.5" aria-hidden="true" />
            <span>Experience</span>
          </div>
          <h2 className="mt-4 font-display text-3xl font-bold tracking-tight text-white sm:text-4xl">
            Internship{" "}
            <span className="bg-gradient-to-r from-cyan-300 to-blue-400 bg-clip-text text-transparent">
              Timeline
            </span>
          </h2>
          <p className="mt-3 text-base text-[#E2D9F3]/80">
            Hands-on data science and time-series forecasting experience.
          </p>
        </div>

        {/* Modern Animated Vertical Timeline */}
        <div className="relative mt-12 pl-6 sm:pl-10">
          <motion.div
            aria-hidden="true"
            initial={{ scaleY: 0 }}
            whileInView={{ scaleY: 1 }}
            viewport={{ once: true, amount: 0.2 }}
            transition={{ duration: 0.7, ease: "easeOut" }}
            style={{ originY: 0 }}
            className="absolute top-2 bottom-2 left-2 w-0.5 bg-gradient-to-b from-cyan-400 via-purple-500 to-pink-500 sm:left-3.5"
          />

          <div className="space-y-8">
            {EXPERIENCE.map((item) => (
              <motion.div
                key={item.id}
                initial={{ opacity: 0, x: -16 }}
                whileInView={{ opacity: 1, x: 0 }}
                viewport={{ once: true, amount: 0.2 }}
                transition={{ duration: 0.5 }}
                className="relative"
              >
                {/* Glowing Timeline Node */}
                <span
                  aria-hidden="true"
                  className="absolute top-7 -left-[22px] flex h-4 w-4 items-center justify-center rounded-full bg-cyan-400 shadow-[0_0_16px_rgba(34,211,238,0.8)] sm:-left-[33px]"
                >
                  <span className="h-2 w-2 rounded-full bg-[#070B19]" />
                </span>

                <div className="glass-card glass-card-hover rounded-2xl p-6 sm:p-8">
                  <div className="flex flex-col justify-between gap-4 sm:flex-row sm:items-start">
                    <div className="flex items-start gap-4">
                      <span className="flex h-12 w-12 shrink-0 items-center justify-center rounded-xl border border-cyan-400/35 bg-gradient-to-br from-cyan-500/20 to-blue-500/20 text-cyan-300">
                        <TrendingUp className="h-6 w-6" aria-hidden="true" />
                      </span>
                      <div>
                        <h3 className="font-display text-xl font-bold text-white">
                          {item.role}
                        </h3>
                        <p className="mt-1 text-base font-medium text-purple-300">
                          {item.organization}
                        </p>
                        {item.period && (
                          <p className="mt-1.5 inline-flex items-center gap-1.5 text-xs font-medium text-cyan-300">
                            <Calendar className="h-3.5 w-3.5" aria-hidden="true" />
                            <span>{item.period}</span>
                          </p>
                        )}
                      </div>
                    </div>

                    {item.githubUrl && (
                      <a
                        href={item.githubUrl}
                        target="_blank"
                        rel="noopener noreferrer"
                        aria-label={`View ${item.projectTitle} repository on GitHub`}
                        className="inline-flex shrink-0 items-center gap-2 self-start rounded-xl border border-cyan-400/35 bg-[#090D20] px-4 py-2 text-xs font-semibold text-cyan-100 transition-colors hover:border-cyan-300 hover:text-white"
                      >
                        <Github className="h-4 w-4 text-cyan-300" aria-hidden="true" />
                        <span>View GitHub</span>
                      </a>
                    )}
                  </div>

                  <div className="mt-6 rounded-xl border border-white/10 bg-[#070B19]/75 p-4 sm:p-5">
                    <p className="text-xs font-semibold tracking-wider text-cyan-300 uppercase">
                      Project
                    </p>
                    <p className="mt-1 font-display text-base font-semibold text-white">
                      {item.projectTitle}
                    </p>

                    <ul className="mt-4 space-y-2.5 text-sm text-[#E2D9F3]/85">
                      {item.highlights.map((point, idx) => (
                        <li key={idx} className="flex items-start gap-2.5">
                          <span className="mt-2 h-1.5 w-1.5 shrink-0 rounded-full bg-gradient-to-r from-cyan-400 to-purple-400" />
                          <span>{point}</span>
                        </li>
                      ))}
                    </ul>
                  </div>

                  <div className="mt-5 flex flex-wrap gap-2">
                    {item.tags.map((tag) => (
                      <span
                        key={tag}
                        className="rounded-lg border border-purple-400/25 bg-[#090D20]/90 px-3 py-1 text-xs font-medium text-purple-100"
                      >
                        {tag}
                      </span>
                    ))}
                  </div>
                </div>
              </motion.div>
            ))}
          </div>
        </div>
      </div>
    </section>
  );
}
