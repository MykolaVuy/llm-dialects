import assert from "node:assert/strict";
import { test } from "node:test";
import { chooseLanguage, readOptions, withPrompt, writeOptions, type Settings } from "../src/options.ts";
import type { Options } from "../src/types.ts";

const settings: Settings = { backgrounds: ["ru", "uk"], background: "uk", defaults: { priority: [2, 2] } };
const read = (address: string) => readOptions(new URLSearchParams(address), settings);
const write = (options: Options) => new URLSearchParams(writeOptions("od-UA", options)).toString();

test("an address without options gets the defaults of the dialect", () => {
    for (const address of ["", "ui=ru", "dialect=od-UA&ui=uk"]) assert.deepEqual(read(address).priority, [2, 2]);
    assert.equal(write(read("")), "dialect=od-UA&background=uk&format=text&min-priority=2");
});

test("an address with options means exactly what it says", () => {
    assert.deepEqual(read("background=ru").priority, [0, 2]);
    assert.equal(read("background=ru").background, "ru");
});

test("every option survives reading and writing", () => {
    const address = "dialect=od-UA&background=ru&format=json&max-vulgarity=0&max-humor=0&min-priority=1&max-priority=1"
        + "&tags=trade+food+-insult&match=all&kinds=rules%2Cwords&drop=avoid&keep=origin&max-examples=0&max-tokens=333"
        + "&max-entities=5&share=rules%3D40";
    assert.equal(write(read(address)), address);
});

test("bad values restrict nothing", () => {
    const address = "background=xx&format=xml&max-vulgarity=2&min-priority=9&kinds=x&drop=id&max-tokens=-1&max-entities=0&match=x";
    assert.equal(write(read(address)), "dialect=od-UA&background=uk&format=text");
    assert.deepEqual(read("min-priority=2&max-priority=1").priority, [1, 2]);
    assert.deepEqual(read("tags=food+-food").include, []);
});

test("the defaults are not changed through the form", () => {
    read("").priority[0] = 0;
    assert.deepEqual(settings.defaults.priority, [2, 2]);
});

test("a dialect without a choice of backgrounds", () => {
    const options = readOptions(new URLSearchParams("background=uk"), { backgrounds: [], background: undefined, defaults: {} });
    assert.equal(write(options), "dialect=od-UA&format=text");
});

test("the prompt belongs to the page, not to the build tool", () => {
    assert.equal(read("").prompt, false);
    assert.equal(read("background=ru&prompt=1").prompt, true);
    assert.deepEqual(read("prompt=1"), { ...read(""), prompt: true });
    assert.equal(write(read("prompt=1")), write(read("")));
    assert.equal(withPrompt("bundle\n", { before: "task", after: "Text:" }), "task\n\nbundle\n\nText:\n");
});

test("the language of the page", () => {
    assert.equal(chooseLanguage("ru", ["uk-UA"], ["uk", "ru"]), "ru");
    assert.equal(chooseLanguage(null, ["en-US", "ru-RU"], ["uk", "ru"]), "ru");
    assert.equal(chooseLanguage("xx", ["en-US"], ["uk", "ru"]), "uk");
});
