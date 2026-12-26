import { motion } from "framer-motion";
import { BarChart3, Bot, Code2, Cpu, Database, Wrench } from "lucide-react";
import { SKILLS_CATEGORIES } from "../data/portfolio";

const CATEGORY_ICONS = {
  programming: Code2,
  database: Database,
  bi: BarChart3,
  ai: Bot,
  tools: Wrench,
};

const CATEGORY_ACCENTS = {
  programming: {
    border: "border-cyan-400/30 hover:border-cyan-300/70",
    iconBg: "from-cyan-500/25 to-blue-500/25 border-cyan-400/40 text-cyan-300",
    pillHover: "hover:border-cyan-400/60 hover:bg-cyan-500/15",
  },
  database: {
    border: "border-blue-400/30 hover:border-blue-300/70",
    iconBg: "from-blue-500/25 to-indigo-500/25 border-blue-400/40 text-blue-300",
    pillHover: "hover:border-blue-400/60 hover:bg-blue-500/15",
  },
  bi: {
    border: "border-purple-400/30 hover:border-purple-300/70",
    iconBg: "from-purple-500/25 to-violet-500/25 border-purple-400/40 text-purple-300",
    pillHover: "hover:border-purple-400/60 hover:bg-purple-500/15",
  },
  ai: {
    border: "border-pink-400/30 hover:border-pink-300/70",
    iconBg: "from-pink-500/25 to-purple-500/25 border-pink-400/40 text-pink-300",
    pillHover: "hover:border-pink-400/60 hover:bg-pink-500/15",
  },
  tools: {
    border: "border-teal-400/30 hover:border-teal-300/70",
    iconBg: "from-teal-500/25 to-cyan-500/25 border-teal-400/40 text-teal-300",
    pillHover: "hover:border-teal-400/60 hover:bg-teal-500/15",
  },
};

export default function Skills() {
  return (
    <section
      id="skills"
      className="relative overflow-hidden border-b border-cyan-500/15 bg-gradient-to-br from-[#070B19] via-[#0E1638] to-[#170C36] py-20 sm:py-28"
    >
      <div
        aria-hidden="true"
        className="pointer-events-none absolute -top-20 left-1/4 h-72 w-72 rounded-full bg-blue-600/20 blur-[120px]"
      />
      <div
        aria-hidden="true"
        className="pointer-events-none absolute right-10 bottom-10 h-64 w-64 rounded-full bg-pink-600/15 blur-[120px]"
      />

      <div className="relative mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
        <div className="max-w-2xl">
          <div className="inline-flex items-center gap-2 rounded-full border border-cyan-400/35 bg-cyan-500/15 px-3.5 py-1 text-xs font-medium text-cyan-200">
            <Cpu className="h-3.5 w-3.5" aria-hidden="true" />
            <span>Technical Stack</span>
          </div>
          <h2 className="mt-4 font-display text-3xl font-bold tracking-tight text-white sm:text-4xl">
            Skills &amp;{" "}
            <span className="bg-gradient-to-r from-cyan-300 to-purple-400 bg-clip-text text-transparent">
              Technologies
            </span>
          </h2>
          <p className="mt-3 text-base text-[#E2D9F3]/80">
            Tools and technologies I use across data analysis, relational modeling, business intelligence, and AI-powered workflow automation.
          </p>
        </div>

        <div className="mt-12 grid gap-6 md:grid-cols-2 lg:grid-cols-3">
          {SKILLS_CATEGORIES.map((category, index) => {
            const Icon = CATEGORY_ICONS[category.id] || Code2;
            const accent = CATEGORY_ACCENTS[category.id] || CATEGORY_ACCENTS.programming;
            return (
              <motion.div
                key={category.id}
                initial={{ opacity: 0, y: 18 }}
                whileInView={{ opacity: 1, y: 0 }}
                whileHover={{ y: -5 }}
                viewport={{ once: true, amount: 0.15 }}
                transition={{ duration: 0.4, delay: index * 0.05 }}
                className={`glass-card flex flex-col rounded-2xl p-6 transition-all duration-300 ${accent.border}`}
              >
                <div className="flex items-center gap-3">
                  <span
                    className={`flex h-11 w-11 items-center justify-center rounded-xl border bg-gradient-to-br ${accent.iconBg}`}
                  >
                    <Icon className="h-5 w-5" aria-hidden="true" />
                  </span>
                  <h3 className="font-display text-lg font-bold text-white">
                    {category.title}
                  </h3>
                </div>

                <p className="mt-3 text-sm leading-relaxed text-[#E2D9F3]/75">
                  {category.description}
                </p>

                <div className="mt-5 flex flex-wrap gap-2">
                  {category.skills.map((skill) => (
                    <motion.span
                      key={skill}
                      whileHover={{ scale: 1.05 }}
                      transition={{ type: "spring", stiffness: 400, damping: 20 }}
                      className={`cursor-default rounded-lg border border-white/15 bg-[#090D20]/85 px-3 py-1.5 text-xs font-medium text-purple-100 transition-colors ${accent.pillHover}`}
                    >
                      {skill}
                    </motion.span>
                  ))}
                </div>
              </motion.div>
            );
          })}
        </div>
      </div>
    </section>
  );
}
