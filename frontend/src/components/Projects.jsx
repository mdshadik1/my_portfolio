import { useEffect, useRef, useState } from "react";
import { motion } from "framer-motion";
import {
  AlertTriangle,
  ArrowUpRight,
  BarChart3,
  Bot,
  CheckCircle2,
  ExternalLink,
  FlaskConical,
  FolderGit2,
  Github,
  Layers,
  X,
} from "lucide-react";
import { PROJECTS } from "../data/portfolio";

const PROJECT_THEMES = {
  "ai-data-analyst-agent": {
    icon: Bot,
    gradient: "from-purple-500/25 via-indigo-500/15 to-cyan-500/20",
    badge: "border-purple-400/40 bg-purple-500/15 text-purple-200",
    border: "hover:border-purple-400/60",
  },
  thresholdlab: {
    icon: FlaskConical,
    gradient: "from-cyan-500/25 via-blue-500/15 to-purple-500/20",
    badge: "border-cyan-400/40 bg-cyan-500/15 text-cyan-200",
    border: "hover:border-cyan-400/60",
  },
  "india-commerce-intelligence": {
    icon: BarChart3,
    gradient: "from-pink-500/20 via-purple-500/15 to-blue-500/20",
    badge: "border-pink-400/40 bg-pink-500/15 text-pink-200",
    border: "hover:border-pink-400/60",
  },
};

export default function Projects() {
  const [selectedProject, setSelectedProject] = useState(null);
  const dialogRef = useRef(null);

  useEffect(() => {
    const dialog = dialogRef.current;
    if (!dialog) return undefined;

    if (selectedProject && !dialog.open) {
      dialog.showModal();
    } else if (!selectedProject && dialog.open) {
      dialog.close();
    }

    if ("closedBy" in HTMLDialogElement.prototype) return undefined;

    const isOutside = (e) => {
      const r = dialog.getBoundingClientRect();
      return e.clientX < r.left || e.clientX > r.right || e.clientY < r.top || e.clientY > r.bottom;
    };

    let pressedOutside = false;
    const onPointerDown = (e) => {
      pressedOutside = isOutside(e);
    };
    const onPointerUp = (e) => {
      if (pressedOutside && isOutside(e)) {
        setSelectedProject(null);
      }
    };

    dialog.addEventListener("pointerdown", onPointerDown);
    dialog.addEventListener("pointerup", onPointerUp);
    return () => {
      dialog.removeEventListener("pointerdown", onPointerDown);
      dialog.removeEventListener("pointerup", onPointerUp);
    };
  }, [selectedProject]);

  return (
    <section
      id="projects"
      className="relative overflow-hidden border-b border-purple-500/15 bg-gradient-to-b from-[#130C33] via-[#0B122E] to-[#080C1F] py-20 sm:py-28"
    >
      <div
        aria-hidden="true"
        className="pointer-events-none absolute top-24 right-1/4 h-80 w-80 rounded-full bg-purple-600/20 blur-[130px]"
      />

      <div className="relative mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
        <div className="max-w-2xl">
          <div className="inline-flex items-center gap-2 rounded-full border border-purple-400/35 bg-purple-500/15 px-3.5 py-1 text-xs font-medium text-purple-200">
            <FolderGit2 className="h-3.5 w-3.5 text-cyan-300" aria-hidden="true" />
            <span>Featured Work</span>
          </div>
          <h2 className="mt-4 font-display text-3xl font-bold tracking-tight text-white sm:text-4xl">
            Featured{" "}
            <span className="bg-gradient-to-r from-purple-300 via-cyan-300 to-pink-300 bg-clip-text text-transparent">
              Analytics &amp; AI Projects
            </span>
          </h2>
          <p className="mt-3 text-base text-[#E2D9F3]/80">
            End-to-end projects spanning AI-powered reporting automation, statistical A/B experimentation, and relational business intelligence.
          </p>
        </div>

        <div className="mt-12 grid gap-8 lg:grid-cols-3">
          {PROJECTS.map((project, idx) => {
            const theme = PROJECT_THEMES[project.id] || PROJECT_THEMES["ai-data-analyst-agent"];
            const ProjectIcon = theme.icon;
            return (
              <motion.article
                key={project.id}
                initial={{ opacity: 0, y: 20 }}
                whileInView={{ opacity: 1, y: 0 }}
                whileHover={{ y: -6 }}
                viewport={{ once: true, amount: 0.15 }}
                transition={{ duration: 0.45, delay: idx * 0.07 }}
                className={`glass-card flex flex-col justify-between rounded-2xl p-6 transition-all duration-300 hover:shadow-2xl hover:shadow-purple-600/20 ${theme.border}`}
              >
                <div>
                  <div className="flex flex-wrap items-center justify-between gap-2">
                    <span className={`rounded-full border px-3 py-1 text-xs font-medium ${theme.badge}`}>
                      {project.category}
                    </span>
                    {project.isSynthetic && (
                      <span className="rounded-full border border-amber-400/40 bg-amber-500/15 px-2.5 py-0.5 text-[11px] font-medium text-amber-200">
                        Synthetic Dataset
                      </span>
                    )}
                  </div>

                  {project.screenshots?.length > 0 ? (
                    <div className="mt-5 overflow-hidden rounded-xl border border-white/15 bg-[#070B19]">
                      <img
                        src={project.screenshots[0].src}
                        alt={project.screenshots[0].alt || project.title}
                        loading="lazy"
                        className="h-44 w-full object-cover"
                      />
                    </div>
                  ) : (
                    <div
                      className={`mt-5 flex h-36 flex-col justify-between rounded-xl border border-white/15 bg-gradient-to-br ${theme.gradient} p-4`}
                    >
                      <div className="flex items-center justify-between text-xs">
                        <span className="inline-flex items-center gap-2 font-semibold text-white">
                          <ProjectIcon className="h-4 w-4 text-cyan-300" aria-hidden="true" />
                          {project.badge}
                        </span>
                        <Layers className="h-4 w-4 text-purple-200/70" aria-hidden="true" />
                      </div>
                      <p className="line-clamp-2 text-xs leading-relaxed text-[#E2D9F3]/85">
                        {project.subtitle}
                      </p>
                    </div>
                  )}

                  <h3 className="mt-5 font-display text-xl font-bold text-white">
                    {project.title}
                  </h3>

                  <p className="mt-2.5 text-sm leading-relaxed text-[#E2D9F3]/85">
                    {project.overview}
                  </p>

                  <div className="mt-4 rounded-xl border border-white/10 bg-[#070B19]/70 p-3.5">
                    <p className="text-[11px] font-semibold tracking-wider text-cyan-300 uppercase">
                      Business Problem
                    </p>
                    <p className="mt-1 line-clamp-3 text-xs leading-relaxed text-[#E2D9F3]/75">
                      {project.businessProblem}
                    </p>
                  </div>

                  <div className="mt-4 flex flex-wrap gap-1.5">
                    {project.technologies.slice(0, 5).map((tech) => (
                      <span
                        key={tech}
                        className="rounded-md border border-purple-400/20 bg-[#090D20]/90 px-2.5 py-1 text-[11px] font-medium text-purple-100"
                      >
                        {tech}
                      </span>
                    ))}
                    {project.technologies.length > 5 && (
                      <span className="rounded-md border border-purple-400/20 bg-[#090D20]/90 px-2.5 py-1 text-[11px] font-medium text-cyan-300">
                        +{project.technologies.length - 5}
                      </span>
                    )}
                  </div>
                </div>

                <div className="mt-6 flex items-center gap-3 border-t border-white/10 pt-5">
                  <button
                    type="button"
                    onClick={() => setSelectedProject(project)}
                    className="glow-button inline-flex flex-1 items-center justify-center gap-1.5 rounded-xl px-4 py-2.5 text-xs font-semibold text-white"
                  >
                    <span>View Details</span>
                    <ArrowUpRight className="h-3.5 w-3.5" aria-hidden="true" />
                  </button>

                  <a
                    href={project.githubUrl}
                    target="_blank"
                    rel="noopener noreferrer"
                    aria-label={`View ${project.title} on GitHub`}
                    className="inline-flex items-center gap-1.5 rounded-xl border border-purple-400/30 bg-[#090D20] px-3.5 py-2.5 text-xs font-semibold text-purple-100 transition-colors hover:border-cyan-400/60 hover:text-white"
                  >
                    <Github className="h-3.5 w-3.5 text-cyan-300" aria-hidden="true" />
                    <span>GitHub</span>
                  </a>
                </div>
              </motion.article>
            );
          })}
        </div>
      </div>

      {/* Native <dialog> Project Detail Modal */}
      <dialog
        ref={dialogRef}
        closedby="any"
        aria-labelledby="project-modal-title"
        onClose={() => setSelectedProject(null)}
        className="m-auto w-[calc(100%-2rem)] max-w-3xl rounded-2xl border border-cyan-400/30 bg-gradient-to-br from-[#0A0F24] via-[#120D32] to-[#0B1536] p-0 text-white shadow-2xl shadow-purple-900/40"
      >
        {selectedProject && (
          <div className="max-h-[85vh] overflow-y-auto p-6 sm:p-8">
            <div className="flex items-start justify-between gap-4 border-b border-white/10 pb-5">
              <div>
                <div className="flex flex-wrap items-center gap-2">
                  <span className="rounded-full border border-purple-400/40 bg-purple-500/15 px-3 py-1 text-xs font-medium text-purple-200">
                    {selectedProject.category}
                  </span>
                  {selectedProject.isSynthetic && (
                    <span className="inline-flex items-center gap-1 rounded-full border border-amber-400/40 bg-amber-500/15 px-2.5 py-1 text-xs font-medium text-amber-200">
                      <AlertTriangle className="h-3 w-3" aria-hidden="true" />
                      Synthetic Dataset
                    </span>
                  )}
                </div>
                <h1
                  id="project-modal-title"
                  className="mt-3 font-display text-2xl font-bold text-white sm:text-3xl"
                >
                  {selectedProject.title}
                </h1>
                <p className="mt-1 text-sm text-cyan-300">{selectedProject.subtitle}</p>
              </div>

              <button
                type="button"
                autoFocus
                onClick={() => setSelectedProject(null)}
                aria-label="Close project details"
                className="rounded-lg border border-white/15 bg-[#12172E] p-2 text-purple-200 transition-colors hover:border-cyan-400/50 hover:text-white"
              >
                <X className="h-5 w-5" aria-hidden="true" />
              </button>
            </div>

            <div className="mt-6 space-y-6">
              <div>
                <h2 className="text-xs font-semibold tracking-wider text-cyan-300 uppercase">
                  Overview
                </h2>
                <p className="mt-2 text-sm leading-relaxed text-[#E2D9F3]/90">
                  {selectedProject.overview}
                </p>
              </div>

              {selectedProject.businessScenario && (
                <div className="rounded-xl border border-cyan-400/25 bg-cyan-500/10 p-4">
                  <h2 className="text-xs font-semibold tracking-wider text-cyan-300 uppercase">
                    Business Scenario
                  </h2>
                  <p className="mt-1.5 text-sm leading-relaxed text-white/90">
                    {selectedProject.businessScenario}
                  </p>
                </div>
              )}

              {selectedProject.datasetNote && (
                <div className="rounded-xl border border-amber-400/25 bg-amber-500/10 p-4">
                  <h2 className="text-xs font-semibold tracking-wider text-amber-300 uppercase">
                    Dataset Details (Synthetic)
                  </h2>
                  <p className="mt-1.5 text-sm leading-relaxed text-white/90">
                    {selectedProject.datasetNote}
                  </p>
                </div>
              )}

              <div className="grid gap-4 sm:grid-cols-2">
                <div className="rounded-xl border border-white/10 bg-[#070B19]/75 p-4">
                  <h2 className="text-xs font-semibold tracking-wider text-pink-300 uppercase">
                    Business Problem
                  </h2>
                  <p className="mt-2 text-sm leading-relaxed text-[#E2D9F3]/85">
                    {selectedProject.businessProblem}
                  </p>
                </div>

                <div className="rounded-xl border border-white/10 bg-[#070B19]/75 p-4">
                  <h2 className="text-xs font-semibold tracking-wider text-purple-300 uppercase">
                    Solution Architecture
                  </h2>
                  <p className="mt-2 text-sm leading-relaxed text-[#E2D9F3]/85">
                    {selectedProject.solution}
                  </p>
                </div>
              </div>

              <div>
                <h2 className="text-xs font-semibold tracking-wider text-cyan-300 uppercase">
                  Key Features
                </h2>
                <ul className="mt-3 grid gap-2 sm:grid-cols-2">
                  {selectedProject.features.map((feature) => (
                    <li key={feature} className="flex items-start gap-2 text-sm text-[#E2D9F3]/90">
                      <CheckCircle2 className="mt-0.5 h-4 w-4 shrink-0 text-cyan-400" aria-hidden="true" />
                      <span>{feature}</span>
                    </li>
                  ))}
                </ul>
              </div>

              <div>
                <h2 className="text-xs font-semibold tracking-wider text-purple-300 uppercase">
                  Technologies Used
                </h2>
                <div className="mt-2.5 flex flex-wrap gap-2">
                  {selectedProject.technologies.map((tech) => (
                    <span
                      key={tech}
                      className="rounded-lg border border-purple-400/25 bg-[#12172E] px-3 py-1.5 text-xs font-medium text-purple-100"
                    >
                      {tech}
                    </span>
                  ))}
                </div>
              </div>

              {selectedProject.screenshots?.length > 0 && (
                <div>
                  <h2 className="text-xs font-semibold tracking-wider text-cyan-300 uppercase">
                    Project Screenshots
                  </h2>
                  <div className="mt-3 grid gap-3 sm:grid-cols-2">
                    {selectedProject.screenshots.map((shot, i) => (
                      <img
                        key={i}
                        src={shot.src}
                        alt={shot.alt || `${selectedProject.title} screenshot ${i + 1}`}
                        loading="lazy"
                        className="rounded-xl border border-white/15 object-cover"
                      />
                    ))}
                  </div>
                </div>
              )}

              <div className="flex flex-wrap items-center gap-3 border-t border-white/10 pt-5">
                <a
                  href={selectedProject.githubUrl}
                  target="_blank"
                  rel="noopener noreferrer"
                  className="glow-button inline-flex items-center gap-2 rounded-xl px-5 py-2.5 text-sm font-semibold text-white"
                >
                  <Github className="h-4 w-4" aria-hidden="true" />
                  <span>View Repository on GitHub</span>
                </a>

                {selectedProject.liveUrl && (
                  <a
                    href={selectedProject.liveUrl}
                    target="_blank"
                    rel="noopener noreferrer"
                    className="inline-flex items-center gap-2 rounded-xl border border-cyan-400/35 bg-[#12172E] px-5 py-2.5 text-sm font-semibold text-white hover:border-cyan-300"
                  >
                    <ExternalLink className="h-4 w-4" aria-hidden="true" />
                    <span>Live Demo</span>
                  </a>
                )}
              </div>
            </div>
          </div>
        )}
      </dialog>
    </section>
  );
}
