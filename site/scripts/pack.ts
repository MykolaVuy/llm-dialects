// Packs the build tool and the data into public/app.zip, which the page unpacks in the browser.
import { execFileSync } from "node:child_process";
import { mkdirSync, rmSync } from "node:fs";
import { fileURLToPath } from "node:url";

const root = fileURLToPath(new URL("../..", import.meta.url));
mkdirSync(new URL("../public", import.meta.url), { recursive: true });
rmSync(new URL("../public/app.zip", import.meta.url), { force: true });
// The folders keep their place: the tool looks for its files relative to tools/src/app.
execFileSync("zip", ["-qr", "site/public/app.zip", "tools/src", "dialects", "-x", "*__pycache__*"], { cwd: root, stdio: "inherit" });
