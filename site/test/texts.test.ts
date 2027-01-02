// Every language of a dialect must have the same texts, and a name for every tag in the data.
import assert from "node:assert/strict";
import { existsSync, readdirSync } from "node:fs";
import { test } from "node:test";
import { readDialects } from "../plugins/dialects.ts";
import type { Texts } from "../src/types.ts";

const keys = (value: unknown, path = ""): string[] => (value && typeof value === "object"
    ? Object.entries(value).flatMap(([key, inner]) => keys(inner, `${path}.${key}`)) : [path]);

for (const { id, tags, backgrounds } of readDialects()) {
    const folder = new URL(`../src/dialects/${id}/`, import.meta.url);
    const files = readdirSync(folder).filter(name => /^texts\.\w+\.ts$/.test(name));
    const languages = await Promise.all(files.map(async (name): Promise<Texts> => (await import(new URL(name, folder).href)).default));

    test(`texts of ${id}`, () => {
        assert.ok(languages.length);
        for (const [i, texts] of languages.entries()) {
            assert.deepEqual(keys(texts).sort(), keys(languages[0]).sort(), files[i]);
            assert.deepEqual(tags.filter(tag => !texts.tags[tag]), [], files[i]);
        }
    });

    const prompts = new URL("prompts.ts", folder);
    if (existsSync(prompts)) test(`prompts of ${id}`, async () => {
        const names = Object.keys((await import(prompts.href)).default);
        assert.deepEqual(names.sort(), backgrounds.length ? [...backgrounds].sort() : [""]);
    });
}
