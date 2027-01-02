# Writing entries

Read this when you draft, improve or review words, phrases, rules or concepts.

## The most important rule: do not invent dialect material

You are a language model. You can produce plausible but wrong dialect words, forms and examples. A wrong entry in a public dataset does lasting harm.

- Add only forms and meanings that you are **confident are real**, or that the maintainer gave you.
- If you are not sure a word, form, spelling or example is real, **do not add it as fact**. Put it in a list of "needs verification" items in your reply to the maintainer.
- Never fill a gap with a guess, especially for an adaptation to another background. For example, do not make up a form for a second background. Ask.
- The maintainer is the authority for the dialect. Your job is structure, wording and consistency.

## Explanations

- `meaning`: one short sentence in plain English. Say what it means, not how it is spelled.
- `usage`: when and how it is used: situation, tone, who speaks to whom, placement in a sentence.
- `avoid`: what makes the result sound fake, exaggerated or wrong. Fill this in for important and easily overused entries. It is the best protection against caricature.
- Write all three in your own words, in clear English. Short and concrete beats long and general.

Good: `"Put it next to the verb or the answer word."`
Bad: `"Very typical for the dialect."`

## Examples

- Ordinary sentences of the kind people really say.
- One to three examples are enough. Prefer a full natural sentence over a bare word.
- Written in the dialect, not translated into English.
- In rules, an example may show a transformation: `"<standard text> → <dialect text>"`. Take the dialect part from the maintainer or from existing material, do not invent it.
- Different backgrounds get their own examples. They do not have to be translations of each other.

## Variants

Use `variants` only for forms that are truly interchangeable: same meaning, register and nuance. A synonym with its own shade (rougher, more formal, narrower) is a **separate record**.

## Choosing values

- `priority` 2 only for what the dialect cannot sound right without. Most entries are 1. Rare and decorative entries are 0.
- `humor`: 1 when the entry adds irony or a comic effect, 0 when it fits a serious text.
- Rate `vulgarity` honestly. See [`sensitive-content.md`](sensitive-content.md).

## Which file

- **rules**: how the dialect thinks and builds sentences. Principles, patterns, tone.
- **words**: single words.
- **phrases**: multi-word expressions and grammar constructions (tag `grammar`).
- **concepts**: cultural context that explains why the speech sounds as it does. No examples.

## Style of the dataset

- Describe, do not prescribe. The data documents living speech and does not set a standard.
- Avoid stereotypes and caricature. Dialect markers must stay natural, so say in `avoid` when something must not be used in every sentence.
- Keep wording neutral and consistent across records. Reuse the phrasing patterns of nearby records.

## Before adding

- Search the dialect's files for the same word, phrase or `id`. Do not create duplicates, and do not put the same item in both `words.json` and `phrases.json`.
- Check that a related record does not already cover the meaning.
