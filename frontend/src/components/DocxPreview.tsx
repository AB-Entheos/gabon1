import { useEffect, useRef, useState } from "react";
import { renderAsync } from "docx-preview";
import { FileWarning, Loader2 } from "lucide-react";

/**
 * Renders a .docx attachment fully client-side (docx-preview). The file bytes
 * are fetched from the authenticated blob URL and never leave the browser —
 * no third-party service is involved.
 *
 * Legacy .doc (application/msword) is NOT supported by docx-preview; callers
 * should only route OOXML docx here.
 */
export default function DocxPreview({ url }: { url: string }) {
  const ref = useRef<HTMLDivElement>(null);
  const [state, setState] = useState<"loading" | "ok" | "error">("loading");

  useEffect(() => {
    let cancelled = false;
    (async () => {
      try {
        const res = await fetch(url);
        if (!res.ok) throw new Error(String(res.status));
        const buf = await res.arrayBuffer();
        if (cancelled || !ref.current) return;
        ref.current.innerHTML = "";
        await renderAsync(buf, ref.current, undefined, {
          inWrapper: true,
          ignoreLastRenderedPageBreak: true,
          useBase64URL: true,
          experimental: true,
        });
        if (!cancelled) setState("ok");
      } catch {
        if (!cancelled) setState("error");
      }
    })();
    return () => {
      cancelled = true;
    };
  }, [url]);

  return (
    <div className="w-full">
      <div className="max-h-[65vh] min-h-[300px] overflow-auto rounded-md border border-slate-200 bg-white p-4">
        {state === "loading" && (
          <div className="flex min-h-24 flex-col items-center justify-center gap-2 text-slate-500">
            <Loader2 size={32} className="animate-spin" />
            <p className="text-xs">Loading document preview…</p>
          </div>
        )}
        {state === "error" && (
          <div className="flex min-h-24 flex-col items-center justify-center gap-2 text-slate-500">
            <FileWarning size={32} />
            <p className="text-xs">Preview unavailable — use Download.</p>
          </div>
        )}
        <div ref={ref} style={{ display: state === "ok" ? "block" : "none" }} />
      </div>
      <p className="mt-2 text-center text-[11px] text-slate-400">
        Rendered locally in your browser — the document is not sent to any external service.
      </p>
    </div>
  );
}
