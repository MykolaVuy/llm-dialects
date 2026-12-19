# Workflow

Read this when you start a task. It describes how to work on the common kinds of requests and how to report back.

## General principles

- Read [`project-overview.md`](project-overview.md) and [`data-format.md`](data-format.md) before touching `dialects/`.
- Keep changes small and on one topic.
- Do not commit, push, open pull requests or change repository settings unless the maintainer asks you to.
- Do not touch files outside the task. Never edit `LICENSE-DATA` or `LICENSE-CODE`.
- Ask when something is unclear, especially about the dialect itself. Ask **one** focused question rather than many.

## Adding entries

1. Confirm which dialect and which file.
2. Read the dialect's `meta.json` to learn its backgrounds, and read a few neighbouring records to match their style.
3. Check for duplicates and related records.
4. Draft the records following [`writing-entries.md`](writing-entries.md). Respect [`sources-and-copyright.md`](sources-and-copyright.md) and [`sensitive-content.md`](sensitive-content.md).
5. Insert them in the correct sorted position.
6. Validate following [`validation.md`](validation.md).
7. Report back.

If the maintainer gives you a raw list of words, convert it into records. Fill in what you can know with confidence and ask about the rest.

## Fixing or improving an entry

- Change only what was asked.
- Never change an `id`. If an id is wrong, tell the maintainer and let them decide.
- If a fix affects other records (a duplicate, a related entry), mention it.

## Reviewing

When asked to review data, check against [`validation.md`](validation.md), then read for quality: unclear meaning, missing `avoid`, wrong scale values, missing sensitive tags, possible copied text, suspicious or invented-looking forms. Report problems as a list with record ids. Do not rewrite everything unless asked.

## Adding a new dialect

1. Make sure the maintainer approved it.
2. Ask which backgrounds the dialect has, if any.
3. Create `dialects/<dialect-id>/` with the five files and a short `README.md`.
4. Set `status` to `draft`.
5. Start small: a handful of rules and a few dozen words and phrases are enough.
6. Do not generate whole vocabularies from your own memory for a dialect you do not know well. Get the material from the maintainer.

## Changing the format

The format is defined in [`docs/FORMAT.md`](../../docs/FORMAT.md). Do not change it on your own initiative. If you think it needs a change, explain why, show the proposed change and wait for approval. When approved, update `FORMAT.md`, these rules, and the affected data in the same change.

## Commits and pull requests (only if asked)

- One topic per commit or pull request.
- Short, clear titles in the form `<file>: <what>`, for example `words: add 5 trade words` or `phrases: fix meaning of an entry`.
- In the description, name the dialect, summarize the change, say where the knowledge comes from, and list items that need verification.

## Reporting back

End each task with:

1. What you changed (files and number of records).
2. What you checked.
3. Items that need the maintainer's verification.
4. Questions you could not resolve.

Keep it short.
