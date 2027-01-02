import type { ConfigProviderProps } from "antdv-next";
import type { Component } from "vue";

export type Kind = "rules" | "concepts" | "phrases" | "words";
export type Field = "usage" | "avoid" | "examples" | "variants";
export type Format = "text" | "json";
export type Match = "any" | "all";
/** The lowest and the highest priority, from 0 to 2. */
export type PriorityRange = [number, number];

/** What the page knows about a dialect from its data: meta.json and the tags that are in use. */
export interface Dialect {
    id: string;
    name: string;
    description: string;
    backgrounds: string[];
    status: string;
    tags: string[];
}

/** The state of the form. null means that there is no limit. */
export interface Options {
    background: string | undefined;
    format: Format;
    clean: boolean;
    serious: boolean;
    priority: PriorityRange;
    include: string[];
    exclude: string[];
    match: Match;
    kinds: Kind[];
    drop: Field[];
    origin: boolean;
    maxExamples: number | null;
    maxTokens: number | null;
    maxEntities: number | null;
    share: string;
    /** Put the prompt of the dialect around the bundle. The page does it, not the build tool. */
    prompt: boolean;
}

/** A task for an AI: what stands before the bundle and after it. The text of the user comes last. */
export interface Prompt {
    before: string;
    after: string;
}

/** What the builder answers: a bundle, an error in the options, or a failure to start. */
export interface Answer {
    text?: string;
    entries?: number;
    tokens?: number;
    error?: string;
    failure?: string;
}

/** All the words of the page in one language. */
export interface Texts {
    title: string;
    name: string;
    lead: string;
    language: string;
    otherDialect: string;
    background: string;
    backgroundHelp: string;
    format: string;
    formatNames: Record<Format, string>;
    priority: string;
    priorityNames: [string, string, string];
    priorityFrom: string;
    priorityTo: string;
    priorityHelp: string;
    tokens: string;
    noLimit: string;
    upTo: string;
    clean: string;
    serious: string;
    include: string;
    includeHelp: string;
    includeNothing: string;
    match: string;
    matchNames: Record<Match, string>;
    exclude: string;
    excludeNothing: string;
    kinds: string;
    kindNames: Record<Kind, string>;
    fields: string;
    fieldNames: Record<Field | "origin", string>;
    maxExamples: string;
    allExamples: string;
    fromLink: string;
    maxEntities: string;
    share: string;
    prompt: string;
    promptHelp: string;
    reset: string;
    result: string;
    entries: string;
    tokensShort: string;
    copy: string;
    copied: string;
    notCopied: string;
    download: string;
    loading: string;
    empty: string;
    notStarted: string;
    wrong: string;
    repository: string;
    about: string;
    tags: Record<string, string>;
}

/** Everything a folder in src/dialects gives to the page. */
export interface Design {
    /** The first language is used when the browser asks for something else. */
    languages: Record<string, { name: string; texts: Texts; locale: ConfigProviderProps["locale"] }>;
    /** The names of the backgrounds, in the order of the form. They are the same in every language of the page. */
    backgrounds: Record<string, string>;
    /** The prompts by background. Without a prompt for the chosen background the form has no switch for it. */
    prompts?: Record<string, Prompt>;
    /** What is chosen when the page is opened without options. The rest is not restricted. */
    defaults: Partial<Options>;
    limits: { tokens: { min: number; max: number; step: number } };
    picture: Component;
    theme: (dark: boolean) => NonNullable<ConfigProviderProps["theme"]>;
}
