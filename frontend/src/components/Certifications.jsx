import { motion } from "framer-motion";
import { BadgeCheck, Calendar, ExternalLink, FileText } from "lucide-react";
import { CERTIFICATIONS } from "../data/portfolio";

export default function Certifications() {
  return (
    <section
      id="certifications"
      className="relative overflow-hidden border-b border-cyan-500/15 bg-gradient-to-br from-[#09122B] via-[#0D1A3D] to-[#130D36] py-20 sm:py-28"
    >
      <div
        aria-hidden="true"
        className="pointer-events-none absolute bottom-0 left-1/3 h-64 w-64 rounded-full bg-teal-500/15 blur-[120px]"
      />

      <div className="relative mx-auto max-w-7xl px-4 sm:px-6 lg:px-8">
        <div className="max-w-2xl">
          <div className="inline-flex items-center gap-2 rounded-full border border-teal-400/35 bg-teal-500/15 px-3.5 py-1 text-xs font-medium text-teal-200">
            <BadgeCheck className="h-3.5 w-3.5" aria-hidden="true" />
            <span>Credentials</span>
          </div>
          <h2 className="mt-4 font-display text-3xl font-bold tracking-tight text-white sm:text-4xl">
            Certifications
          </h2>
          <p className="mt-3 text-base text-[#E2D9F3]/80">
            Verified industry certifications and practical job simulations.
          </p>
        </div>

        <div className="mt-12 grid gap-6 md:grid-cols-2 lg:grid-cols-3">
          {CERTIFICATIONS.map((cert, idx) => (
            <motion.div
              key={cert.id}
              initial={{ opacity: 0, y: 16 }}
              whileInView={{ opacity: 1, y: 0 }}
              viewport={{ once: true, amount: 0.2 }}
              transition={{ duration: 0.4, delay: idx * 0.05 }}
              className="glass-card glass-card-hover flex flex-col justify-between rounded-2xl border-teal-400/25 p-6"
            >
              <div>
                <div className="flex items-start justify-between gap-3">
                  <span className="flex h-11 w-11 items-center justify-center rounded-xl border border-teal-400/35 bg-gradient-to-br from-teal-500/20 to-cyan-500/20 text-teal-300">
                    <BadgeCheck className="h-5 w-5" aria-hidden="true" />
                  </span>
                  {cert.completionDate && (
                    <span className="inline-flex items-center gap-1.5 rounded-full border border-white/15 bg-[#090D20] px-3 py-1 text-xs text-purple-100">
                      <Calendar className="h-3 w-3 text-cyan-300" aria-hidden="true" />
                      {cert.completionDate}
                    </span>
                  )}
                </div>

                <h3 className="mt-5 font-display text-xl font-bold text-white">
                  {cert.title}
                </h3>
                <p className="mt-1 text-sm font-medium text-cyan-300">
                  Issued by {cert.issuer}
                </p>

                {cert.notes && (
                  <p className="mt-3 text-xs leading-relaxed text-[#E2D9F3]/75">
                    {cert.notes}
                  </p>
                )}
              </div>

              {(cert.credentialUrl || cert.certificateAsset) && (
                <div className="mt-6 flex flex-wrap gap-2.5 border-t border-white/10 pt-4">
                  {cert.credentialUrl && (
                    <a
                      href={cert.credentialUrl}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="inline-flex items-center gap-1.5 rounded-lg border border-cyan-400/30 bg-[#090D20] px-3 py-2 text-xs font-medium text-cyan-100 hover:border-cyan-300 hover:text-white"
                    >
                      <ExternalLink className="h-3.5 w-3.5" aria-hidden="true" />
                      <span>Verify Credential</span>
                    </a>
                  )}
                  {cert.certificateAsset && (
                    <a
                      href={cert.certificateAsset}
                      target="_blank"
                      rel="noopener noreferrer"
                      className="inline-flex items-center gap-1.5 rounded-lg border border-purple-400/30 bg-[#090D20] px-3 py-2 text-xs font-medium text-purple-100 hover:border-purple-300 hover:text-white"
                    >
                      <FileText className="h-3.5 w-3.5" aria-hidden="true" />
                      <span>View Certificate</span>
                    </a>
                  )}
                </div>
              )}
            </motion.div>
          ))}
        </div>
      </div>
    </section>
  );
}
