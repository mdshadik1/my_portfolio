import { useEffect } from "react";
import { AnimatePresence, motion } from "framer-motion";
import { AlertCircle, CheckCircle2, Info, X } from "lucide-react";

export default function Toast({ toast, onClose }) {
  useEffect(() => {
    if (!toast) return undefined;
    const timer = setTimeout(() => onClose(), 4800);
    return () => clearTimeout(timer);
  }, [toast, onClose]);

  const Icon =
    toast?.type === "success"
      ? CheckCircle2
      : toast?.type === "warning"
      ? AlertCircle
      : Info;

  const accentClass =
    toast?.type === "success"
      ? "border-emerald-500/40 text-emerald-300"
      : toast?.type === "warning"
      ? "border-amber-500/40 text-amber-300"
      : "border-purple-500/40 text-purple-300";

  return (
    <AnimatePresence>
      {toast && (
        <motion.div
          initial={{ opacity: 0, y: 18, scale: 0.96 }}
          animate={{ opacity: 1, y: 0, scale: 1 }}
          exit={{ opacity: 0, y: 14, scale: 0.96 }}
          transition={{ duration: 0.2 }}
          role="status"
          aria-live="polite"
          className={`fixed bottom-24 left-1/2 z-50 flex w-[calc(100%-2rem)] max-w-md -translate-x-1/2 items-start gap-3 rounded-xl border bg-[#10121A]/95 p-4 shadow-2xl backdrop-blur-xl sm:bottom-8 ${accentClass}`}
        >
          <Icon className="mt-0.5 h-5 w-5 shrink-0" aria-hidden="true" />
          <div className="flex-1 text-sm text-zinc-200">
            {toast.title && <p className="font-semibold text-white">{toast.title}</p>}
            <p className="mt-0.5 text-zinc-300">{toast.message}</p>
          </div>
          <button
            type="button"
            onClick={onClose}
            aria-label="Dismiss notification"
            className="rounded-lg p-1 text-zinc-400 transition-colors hover:bg-white/10 hover:text-white"
          >
            <X className="h-4 w-4" aria-hidden="true" />
          </button>
        </motion.div>
      )}
    </AnimatePresence>
  );
}
