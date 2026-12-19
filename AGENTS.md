# AGENTS.md

Dialect Data is an open collection of spoken dialects as structured JSON, written for people and for AI. The first dialect is Odessa speech (`od-UA`, status `draft`).

The detailed rules for AI agents live in `ai/rules/`. Read the files that match your task before you start.

## Rules

| File | Read it when |
|---|---|
| [`project-overview.md`](ai/rules/project-overview.md) | **Always first.** What the project is, layout, licenses, language |
| [`data-format.md`](ai/rules/data-format.md) | You create or edit anything in `dialects/` |
| [`writing-entries.md`](ai/rules/writing-entries.md) | You draft, improve or review words, phrases, rules or concepts |
| [`sources-and-copyright.md`](ai/rules/sources-and-copyright.md) | You use any outside material or existing files |
| [`sensitive-content.md`](ai/rules/sensitive-content.md) | An entry is rude, offensive, or touches ethnicity, religion or death |
| [`validation.md`](ai/rules/validation.md) | Before you say that a change is finished |
| [`workflow.md`](ai/rules/workflow.md) | You start a task: adding, fixing, reviewing, a new dialect, a format change |

## Sources of truth

- Data format: [`docs/FORMAT.md`](docs/FORMAT.md). It wins over everything else in case of a conflict.
- Contribution policy: [`CONTRIBUTING.md`](CONTRIBUTING.md).
- Project description: [`README.md`](README.md).

## Always

- **Never invent dialect material.** Add only what you are confident is real or what the maintainer provided. List uncertain items for verification instead of adding them as fact.
- Write explanations in your own words. Do not copy dictionaries, books, plays, films, songs or authored jokes. Words and expressions themselves are free to use.
- Follow `docs/FORMAT.md` exactly. Do not add fields, tags or values that it does not define.
- Never rename an existing `id`. Keep records sorted by `id`.
- Label rude and sensitive entries honestly (`vulgarity`, sensitive tags).
- Repository files are in English. Dialect forms and examples are in the dialect. Reply to the user in the language they use.
- Do not commit, push or open pull requests unless asked.
- Validate before you report, and report what you checked and what still needs verification.
