// Gives the page a short list of the dialects as "virtual:dialects": meta.json and the tags that are in use.
// The data itself stays in app.zip.
import { existsSync, readdirSync, readFileSync } from "node:fs";
import { join } from "node:path";
import { fileURLToPath } from "node:url";
import type { Plugin } from "vite";
import type { Dialect } from "../src/types.ts";

const DATA = fileURLToPath(new URL("../../dialects", import.meta.url));
const DESIGNS = fileURLToPath(new URL("../src/dialects", import.meta.url));
const ID = "virtual:dialects";

const read = <T>(id: string, file: string): T => JSON.parse(readFileSync(join(DATA, id, file), "utf8"));

export function readDialects(warn: (message: string) => void = console.warn): Dialect[] {
    return readdirSync(DATA).sort().filter(id => existsSync(join(DATA, id, "meta.json"))).filter(id => {
        const ready = existsSync(join(DESIGNS, id, "index.ts"));
        if (!ready) warn(`The dialect ${id} is not on the page: it has no folder site/src/dialects/${id}.`);
        return ready;
    }).map(id => {
        const entries = ["rules", "concepts", "phrases", "words"].flatMap(kind => read<{ tags: string[] }[]>(id, kind + ".json"));
        const tags = [...new Set(entries.flatMap(entry => entry.tags))].sort();
        return { ...read<Omit<Dialect, "tags">>(id, "meta.json"), tags };
    });
}

export default function dialects(): Plugin {
    return {
        name: "dialects",
        resolveId: id => (id === ID ? "\0" + ID : undefined),
        load(id) {
            if (id !== "\0" + ID) return;
            return "export default " + JSON.stringify(readDialects(message => this.warn(message)));
        },
    };
}
