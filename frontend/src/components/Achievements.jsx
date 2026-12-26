import { motion } from "framer-motion";
import { Award, CheckCircle2, Users } from "lucide-react";
import { ACHIEVEMENTS } from "../data/portfolio";

export default function Achievements() {
  return (
    <section
      id="achievements"
      className="relative overflow-hidden border-b border-purple-500/15 bg-gradient-to-b from-[#140C38] via-[#1B0E42] to-[#0E102C] py-20 sm:py-28"
    >
      <div
        aria-hidden="true"
        className="pointer-events-none absolute top-10 right-16 h-72 w-72 rounded-full bg-pink-500/20 blur-[120px]"
      />

      <div className="relative mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
        <div className="max-w-2xl">
          <div className="inline-flex items-center gap-2 rounded-full border border-pink-400/35 bg-pink-500/15 px-3.5 py-1 text-xs font-medium text-pink-200">
            <Award className="h-3.5 w-3.5" aria-hidden="true" />
            <span>Community &amp; Leadership</span>
          </div>
          <h2 className="mt-4 font-display text-3xl font-bold tracking-tight text-white sm:text-4xl">
            Verified{" "}
            <span className="bg-gradient-to-r from-pink-300 via-purple-300 to-cyan-300 bg-clip-text text-transparent">
              Achievements
            </span>
          </h2>
          <p className="mt-3 text-base text-[#E2D9F3]/80">
            Building student tech communities and driving cloud adoption on campus.
          </p>
        </div>

        <div className="mt-12 grid gap-6">
          {ACHIEVEMENTS.map((item) => (
            <motion.div
              key={item.id}
              initial={{ opacity: 0, y: 18 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true, amount: 0.2 }}
              transition={{ duration: 0.5 }}
              className="glass-card glass-card-hover grid gap-8 rounded-2xl p-6 sm:p-8 lg:grid-cols-12 lg:items-center"
            >
              <div className="flex flex-col items-start justify-center rounded-2xl border border-cyan-400/35 bg-gradient-to-br from-purple-600/30 via-blue-600/20 to-cyan-500/25 p-6 shadow-inner lg:col-span-4">
                <span className="inline-flex h-12 w-12 items-center justify-center rounded-xl accent-gradient-bg text-white shadow-lg shadow-cyan-500/30">
                  <Users className="h-6 w-6" aria-hidden="true" />
                </span>
                <p className="mt-5 font-display text-5xl font-bold tracking-tight text-white sm:text-6xl">
                  {item.metric}
                </p>
                <p className="mt-1 text-sm font-semibold text-cyan-200">
                  {item.metricLabel}
                </p>
              </div>

              <div className="lg:col-span-8">
                <h3 className="font-display text-2xl font-bold text-white">
                  {item.title}
                </h3>
                <p className="mt-3 text-base leading-relaxed text-[#E2D9F3]/85">
                  {item.description}
                </p>

                <ul className="mt-5 grid gap-3 sm:grid-cols-2">
                  {item.highlights.map((highlight, idx) => (
                    <li key={idx} className="flex items-start gap-2.5 text-sm text-[#E2D9F3]/90">
                      <CheckCircle2 className="mt-0.5 h-4 w-4 shrink-0 text-cyan-400" aria-hidden="true" />
                      <span>{highlight}</span>
                    </li>
                  ))}
                </ul>
              </div>
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  );
}
