// The options of a bundle: reading them from the address and writing them back.
// Names and values in the address are the same as in tools/build.py, without "--".
// "ui" and "prompt" belong to the page: the build tool does not know them.
import type { Field, Format, Kind, Match, Options, PriorityRange, Prompt } from "./types.ts";

export const KINDS: Kind[] = ["rules", "concepts", "phrases", "words"];
export const FIELDS: Field[] = ["usage", "avoid", "examples", "variants"];
export const TOP_PRIORITY = 2;

const NOT_BUILD_OPTIONS = ["ui", "dialect", "prompt"];
type Value = string | null | undefined;
const words = (text: Value): string[] => (text || "").split(/[\s,]+/).filter(Boolean);
const oneOf = <T>(value: unknown, allowed: T[], fallback: T): T => (allowed.includes(value as T) ? value as T : fallback);
const positive = (text: Value, least = 1): number | null => (/^\d+$/.test(text || "") && Number(text) >= least ? Number(text) : null);
const scale = (text: Value, fallback: number): number => (/^[0-2]$/.test(text || "") ? Number(text) : fallback);

export interface Settings {
    backgrounds: string[];
    background: string | undefined;
    defaults: Partial<Options>;
}

/** Nothing is restricted, the same as the build tool without options. */
export function unrestricted(background: string | undefined): Options {
    return {
        background, format: "text", clean: false, serious: false, priority: [0, TOP_PRIORITY],
        include: [], exclude: [], match: "any", kinds: [...KINDS], drop: [], origin: false,
        maxExamples: null, maxTokens: null, maxEntities: null, share: "", prompt: false,
    };
}

/** An address without options gets the defaults of the dialect. An address with options means exactly what it says. */
export function readOptions(params: URLSearchParams, { backgrounds, background, defaults }: Settings): Options {
    const options = { ...unrestricted(background), prompt: params.get("prompt") === "1" };
    if (![...params.keys()].some(name => !NOT_BUILD_OPTIONS.includes(name))) return { ...options, ...structuredClone(defaults) };

    const tags = words(params.get("tags"));
    const exclude = [...new Set(tags.filter(tag => tag.startsWith("-")).map(tag => tag.slice(1)))].filter(Boolean);
    const kinds = KINDS.filter(kind => words(params.get("kinds")).includes(kind));
    const priority: PriorityRange = [scale(params.get("min-priority"), 0), scale(params.get("max-priority"), TOP_PRIORITY)];
    return {
        ...options,
        background: oneOf<string | undefined>(params.get("background"), backgrounds, background),
        format: oneOf<Format>(params.get("format"), ["text", "json"], "text"),
        clean: params.get("max-vulgarity") === "0",
        serious: params.get("max-humor") === "0",
        priority: priority.sort(),
        include: [...new Set(tags.filter(tag => !tag.startsWith("-") && !exclude.includes(tag)))],
        exclude,
        match: oneOf<Match>(params.get("match"), ["any", "all"], "any"),
        kinds: kinds.length ? kinds : options.kinds,
        drop: FIELDS.filter(field => words(params.get("drop")).includes(field)),
        origin: words(params.get("keep")).includes("origin"),
        maxExamples: positive(params.get("max-examples"), 0),
        maxTokens: positive(params.get("max-tokens")),
        maxEntities: positive(params.get("max-entities")),
        share: params.get("share") || "",
    };
}

/** The options of the build tool: only what restricts something, as [name, value] pairs. */
export function writeOptions(dialect: string, o: Options): [string, string][] {
    const all: [string, string | number | null | undefined][] = [
        ["dialect", dialect],
        ["background", o.background],
        ["format", o.format],
        ["max-vulgarity", o.clean ? 0 : null],
        ["max-humor", o.serious ? 0 : null],
        ["min-priority", o.priority[0] > 0 ? o.priority[0] : null],
        ["max-priority", o.priority[1] < TOP_PRIORITY ? o.priority[1] : null],
        ["tags", [...o.include, ...o.exclude.map(tag => "-" + tag)].join(" ")],
        ["match", o.match === "all" && o.include.length > 1 ? "all" : null],
        ["kinds", o.kinds.length && o.kinds.length < KINDS.length ? KINDS.filter(kind => o.kinds.includes(kind)).join(",") : null],
        ["drop", o.drop.join(",")],
        ["keep", o.origin ? "origin" : null],
        ["max-examples", o.drop.includes("examples") ? null : o.maxExamples],
        ["max-tokens", o.maxTokens],
        ["max-entities", o.maxEntities],
        ["share", o.share],
    ];
    return all.filter(([, value]) => value !== null && value !== undefined && value !== "").map(([name, value]) => [name, String(value)]);
}

/** The bundle with the prompt around it. The end is left open for the text of the user. */
export const withPrompt = (bundle: string, { before, after }: Prompt): string => `${before}\n\n${bundle.trim()}\n\n${after}\n`;

/** The language of the page: from the address, then from the browser, then the first one of the dialect. */
export function chooseLanguage(asked: string | null, browserLanguages: readonly string[], available: string[]): string {
    return [asked, ...browserLanguages.map(language => language.slice(0, 2).toLowerCase())]
        .find((language): language is string => language !== null && available.includes(language)) ?? available[0]!;
}
