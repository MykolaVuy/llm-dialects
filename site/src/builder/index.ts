import type { Answer } from "../types.ts";

// Talks to the worker. While one bundle is being built, only the latest next request is kept.
export function createBuilder(onResult: (answer: Answer) => void) {
    const archive = new URL("app.zip", document.baseURI).href;
    const worker = new Worker(new URL("./worker.ts", import.meta.url), { type: "module", name: archive });
    let busy = false;
    let next: string[] | null = null;

    function send(options: string[]) {
        busy = true;
        worker.postMessage(options);
    }
    worker.onmessage = ({ data }: MessageEvent<Answer>) => {
        busy = false;
        if (next) {
            const options = next;
            next = null;
            send(options);
        } else onResult(data);
    };
    worker.onerror = event => {
        busy = false;
        onResult({ failure: event.message || "the worker did not start" });
    };
    return {
        build(options: string[]) {
            if (busy) next = options;
            else send(options);
        },
        stop: () => worker.terminate(),
    };
}
