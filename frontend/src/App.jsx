import { useCallback, useEffect, useState } from "react";
import { AnimatePresence, motion } from "framer-motion";
import Navbar from "./components/Navbar";
import Hero from "./components/Hero";
import About from "./components/About";
import Skills from "./components/Skills";
import Projects from "./components/Projects";
import Experience from "./components/Experience";
import Achievements from "./components/Achievements";
import Certifications from "./components/Certifications";
import Contact from "./components/Contact";
import Footer from "./components/Footer";
import Toast from "./components/Toast";
import { RESUME_CONFIG } from "./data/portfolio";

export default function App() {
  const [toast, setToast] = useState(null);
  const [isLoading, setIsLoading] = useState(true);
  const [cursorPos, setCursorPos] = useState({ x: -500, y: -500 });

  useEffect(() => {
    const timer = setTimeout(() => setIsLoading(false), 650);
    return () => clearTimeout(timer);
  }, []);

  useEffect(() => {
    const media = window.matchMedia("(pointer: fine)");
    if (!media.matches) return undefined;
    const onMove = (e) => setCursorPos({ x: e.clientX, y: e.clientY });
    window.addEventListener("pointermove", onMove, { passive: true });
    return () => window.removeEventListener("pointermove", onMove);
  }, []);

  const showToast = useCallback((type, title, message) => {
    setToast({ type, title, message });
  }, []);

  const handleDownloadResume = useCallback(async () => {
    try {
      const response = await fetch(RESUME_CONFIG.path, { method: "HEAD" });
      const contentType = response.headers.get("content-type") || "";
      if (!response.ok || contentType.includes("text/html")) {
        showToast(
          "warning",
          "Resume PDF Not Added Yet",
          "Place your resume file at frontend/public/resume.pdf to enable downloads."
        );
        return;
      }
      const link = document.createElement("a");
      link.href = RESUME_CONFIG.path;
      link.download = RESUME_CONFIG.filename;
      document.body.appendChild(link);
      link.click();
      link.remove();
    } catch {
      showToast(
        "warning",
        "Resume PDF Not Available",
        "Place your resume file at frontend/public/resume.pdf to enable downloads."
      );
    }
  }, [showToast]);

  const handleOpenShadikAI = useCallback(() => {
    const aiUrl = import.meta.env.VITE_SHADIK_AI_URL?.trim();
    if (!aiUrl) {
      showToast(
        "info",
        "Shadik AI URL Not Configured",
        "Deploy ai-assistant/ on Streamlit Community Cloud and set VITE_SHADIK_AI_URL in frontend/.env to connect."
      );
      return;
    }
    window.open(aiUrl, "_blank", "noopener,noreferrer");
  }, [showToast]);

  const handleMissingLink = useCallback(
    (message) => {
      showToast("info", "Configuration Needed", message);
    },
    [showToast]
  );

  const handleCopySuccess = useCallback(
    (message) => {
      showToast("success", "Copied", message);
    },
    [showToast]
  );

  return (
    <div className="relative min-h-screen bg-[#070B19] text-white">
      {/* Subtle Cursor-Responsive Ambient Spotlight (Desktop) */}
      <div
        aria-hidden="true"
        className="pointer-events-none fixed inset-0 z-30 hidden transition-opacity duration-300 lg:block"
        style={{
          background: `radial-gradient(520px circle at ${cursorPos.x}px ${cursorPos.y}px, rgba(56, 189, 248, 0.08), rgba(168, 85, 247, 0.05) 35%, transparent 70%)`,
        }}
      />

      {/* Futuristic Initial Loading Curtain */}
      <AnimatePresence>
        {isLoading && (
          <motion.div
            initial={{ opacity: 1 }}
            exit={{ opacity: 0, transition: { duration: 0.4, ease: "easeOut" } }}
            className="fixed inset-0 z-50 flex flex-col items-center justify-center bg-gradient-to-br from-[#070B19] via-[#110B29] to-[#09132E]"
          >
            <motion.div
              initial={{ scale: 0.85, opacity: 0 }}
              animate={{ scale: 1, opacity: 1 }}
              transition={{ duration: 0.3 }}
              className="flex h-16 w-16 items-center justify-center rounded-2xl accent-gradient-bg font-display text-2xl font-bold text-white shadow-2xl shadow-cyan-500/30"
            >
              MS
            </motion.div>
            <div className="mt-5 h-1 w-40 overflow-hidden rounded-full bg-white/10">
              <motion.div
                initial={{ x: "-100%" }}
                animate={{ x: "0%" }}
                transition={{ duration: 0.55, ease: "easeInOut" }}
                className="h-full w-full bg-gradient-to-r from-cyan-400 via-purple-500 to-pink-500"
              />
            </div>
            <p className="mt-3 font-display text-xs tracking-[0.25em] text-purple-200/80 uppercase">
              Initializing Portfolio
            </p>
          </motion.div>
        )}
      </AnimatePresence>

      <Navbar
        onDownloadResume={handleDownloadResume}
        onOpenShadikAI={handleOpenShadikAI}
        onMissingLink={handleMissingLink}
      />

      <main>
        <Hero
          onDownloadResume={handleDownloadResume}
          onOpenShadikAI={handleOpenShadikAI}
          onMissingLink={handleMissingLink}
        />
        <About />
        <Skills />
        <Projects />
        <Experience />
        <Achievements />
        <Certifications />
        <Contact
          onDownloadResume={handleDownloadResume}
          onOpenShadikAI={handleOpenShadikAI}
          onMissingLink={handleMissingLink}
          onCopySuccess={handleCopySuccess}
        />
      </main>

      <Footer onOpenShadikAI={handleOpenShadikAI} />
      <Toast toast={toast} onClose={() => setToast(null)} />
    </div>
  );
}
