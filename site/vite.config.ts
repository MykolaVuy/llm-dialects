import vue from "@vitejs/plugin-vue";
import { defineConfig } from "vite";
import dialects from "./plugins/dialects.ts";

export default defineConfig({
    base: "./",                                  // the site lives in a subfolder of github.io
    plugins: [vue(), dialects()],
    worker: { format: "es" },
    build: { chunkSizeWarningLimit: 900 },
});
