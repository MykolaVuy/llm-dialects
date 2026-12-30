# Contributing

Thank you for helping to document living dialects. This project only works with real speakers and real knowledge, so every correction and every new entry matters.

Before you start, skim the [README](README.md), and keep [`docs/FORMAT.md`](docs/FORMAT.md) open while you write: it is the single source of truth for the data format.

## Ways to contribute

- **Add an entry**: a word, phrase, speech rule or cultural concept.
- **Fix a mistake**: a wrong meaning, a better example, a wrong `vulgarity` level, a missing tag.
- **Review**: check entries of a dialect that you speak.
- **Flag a problem**: an offensive, inaccurate or improperly copied entry.
- **Add a new dialect**: see [Adding a new dialect](#adding-a-new-dialect).
- **Improve the code**: build and validation tools live under `tools/` and use the MIT license.

Not sure where to start? Open an issue and describe what you would like to add.

## Sources and copyright

This is the part that keeps the data safe to reuse, so please read it.

**Words and expressions are free.** Language itself is not protected. You can add any word, phrase, toast or saying that is really used in the dialect, even if you found it in a public dictionary. Facts about it, such as what it means or where it comes from, are free too.

**Write the explanation yourself.**
- Put `meaning`, `usage` and `avoid` in your own words. Do not copy a dictionary's definition text.
- Do not reproduce the list and order of a single dictionary. Combine what you know from several sources and from living speech.

**Examples** should be ordinary sentences of the kind people really say. Do not use:
- lines from books, plays, films, TV, songs or poems;
- authored jokes, anecdotes and aphorisms.

If a source requires attribution or comes under a specific license, tell the maintainers **before** adding material from it. If you are unsure about anything, ask in an issue first.

## License of contributions

- Contributions to the **data** are released under [CC BY 4.0](LICENSE-DATA).
- Contributions to the **code** are released under the [MIT License](LICENSE-CODE).

By opening a pull request you confirm that you have the right to submit your contribution under these licenses.

Credit for the data goes to the project as a whole ("LLM Dialects and contributors"), as described in the README. Individual contributors are visible in the repository history.

## How to add an entry

1. Find the right file: `dialects/<dialect-id>/words.json`, `phrases.json`, `rules.json` or `concepts.json`.
2. Copy an example record from [`docs/FORMAT.md`](docs/FORMAT.md) and fill it in.
3. Give the record a stable `id` and keep the file sorted by `id`.
4. In a dialect with several backgrounds, adapt words and phrases for **every** background. Only rules may belong to a single background.
5. Set `humor`, `priority` and `tags` in every record, and also `origin` and `vulgarity` in words and phrases. Write them even at their usual values.
6. Explain `usage` and, wherever it helps, `avoid`: knowing **when not to use** an entry is as valuable as knowing when to use it.
7. Check your record against the checklist at the end of `FORMAT.md` and make sure the JSON is valid.

## Sensitive content

- Mark rude words with the right `vulgarity` level.
- Tag anything related to ethnicity, religion, death or personal insults with the sensitive tags, so products can exclude it.
- Explain in `usage` and `avoid` when a word is offensive and toward whom it must not be used.
- Do not add entries whose only purpose is to demean a group of people.

## Pull requests

- Keep one pull request to one topic: a group of related entries, or one fix.
- Use a short, clear title, for example `words: add 5 trade words` or `phrases: fix meaning of an entry`.
- In the description say which dialect you changed, what and why, and where your knowledge comes from ("native speaker", "speech in my neighbourhood", "checked against several dictionaries").
- Automatic validation will run on pull requests once the build tool exists. It must pass.
- A maintainer reviews the format, the wording, the values of the scales and the sensitive tags. Please be patient and ready to discuss.

## Adding a new dialect

1. **Open an issue first.** Say which dialect it is, where it is spoken, whether you are a speaker, and whether anyone else can help review.
2. Create `dialects/<dialect-id>/` with the five files described in [`docs/FORMAT.md`](docs/FORMAT.md). Decide which backgrounds the dialect has, if any, and declare them in `meta.json`.
3. Start small: a handful of rules and a few dozen words and phrases are enough for a first pull request.
4. A new dialect has the status `draft` until other speakers have reviewed it.

## Reporting a problem or asking for removal

If an entry is wrong, harmful or inappropriate, or if you believe material was included without permission, open an issue and say which entry it concerns. Such reports are reviewed quickly, and problematic entries are removed.

## Community

Dialects are a personal and sometimes sensitive subject, and speakers of the same dialect often disagree about the "right" form. We document living speech and do not enforce a standard, so when forms differ, prefer adding a note to `usage` over arguing about who is right. Please be respectful to everyone. See the [Code of Conduct](CODE_OF_CONDUCT.md).
