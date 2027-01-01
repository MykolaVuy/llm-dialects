// Python runs here, away from the page, so that the form never freezes.
import { loadPyodide } from "https://cdn.jsdelivr.net/pyodide/v314.0.8/full/pyodide.mjs";
import code from "./run.py?raw";

type Run = (options: string[]) => string;

const ready = (async () => {
    const [python, archive] = await Promise.all([
        loadPyodide(),
        fetch(self.name).then(response => {
            if (!response.ok) throw new Error("app.zip: HTTP " + response.status);
            return response.arrayBuffer();
        }),
    ]);
    python.unpackArchive(archive, "zip", { extractDir: "/bundle" });
    return python.runPython(code) as Run;
})();
ready.catch(() => {});                           // reported below, with the first request

self.onmessage = async ({ data }: MessageEvent<string[]>) => {
    try {
        self.postMessage(JSON.parse((await ready)(data)));
    } catch (e) {
        self.postMessage({ failure: e instanceof Error ? e.message : String(e) });
    }
};
