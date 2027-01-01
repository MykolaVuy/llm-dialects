declare module "virtual:dialects" {
    const dialects: import("./types.ts").Dialect[];
    export default dialects;
}

declare module "https://cdn.jsdelivr.net/pyodide/*" {
    interface Python {
        unpackArchive(archive: ArrayBuffer, format: string, options: { extractDir: string }): void;
        runPython(code: string): unknown;
    }
    export function loadPyodide(): Promise<Python>;
}
