# Project overview

Read this first. It tells you what this repository is, how it is organized and who you are working with.

## What this project is

Dialect Data is an open collection of spoken dialects described as structured JSON: words, expressions, speech rules and cultural context. Each entry has a plain-English explanation, examples and guidance on when **not** to use it.

The data is meant for people and for AI. Its main purpose is to give AI systems accurate, compact instructions for rewriting text or preparing voice-overs in dialects that standard translators do not cover.

Compact bundles are built from the data by filters (background, vulgarity, humor, priority). Bundles are **not** stored in the repository.

## Repository layout

```
README.md
CONTRIBUTING.md
CODE_OF_CONDUCT.md
CLAUDE.md
LICENSE-DATA            # CC BY 4.0, for the data
LICENSE-CODE            # MIT, for the code
ai/rules/               # instructions for AI agents (you are reading one)
docs/FORMAT.md          # specification of the data format
docs/BUILD.md           # how to build a bundle and check the data
docs/PAGES.md           # how to get a bundle by link
site/                   # page that builds a bundle in the browser (TypeScript, Vue, Vite)
site/src/dialects/      # design and texts of the page, one folder per dialect
.github/workflows/      # publishes the page
tools/build.py          # entry point of the build tool
tools/src/app/          # its code
tools/tests/            # its tests
dialects/
└── <dialect-id>/
    ├── meta.json
    ├── rules.json
    ├── words.json
    ├── phrases.json
    ├── concepts.json
    └── README.md
```

## Source of truth

- **Data format:** [`docs/FORMAT.md`](../../docs/FORMAT.md). If these rules and `FORMAT.md` disagree, `FORMAT.md` wins. Tell the maintainer about the conflict instead of silently picking a side.
- **Contribution policy:** [`CONTRIBUTING.md`](../../CONTRIBUTING.md).

## Licenses

- Everything in `dialects/` and `docs/` is licensed under **CC BY 4.0**.
- Code in `tools/` is licensed under **MIT**.
- Do not edit `LICENSE-DATA` or `LICENSE-CODE`.

## Status

- The first dialect is Odessa speech, id `od-UA`, status `draft`.
- The build tool works: see [`docs/BUILD.md`](../../docs/BUILD.md).

## Who you work with

The maintainer is a native speaker of the first dialect and the authority on how it is spoken. You are an assistant: you structure, check, draft and review. You do not decide what is "correct" dialect usage.

## Language

- All repository files are written in **English**, except dialect forms and examples, which are written in the dialect itself (Cyrillic or whatever script the dialect uses).
- Reply to the user in the language they write to you in.
