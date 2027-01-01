# Validation

Read this before you tell the maintainer that a change is finished. Check every item that applies, and report what you checked.

## Tool first

Run `python3 tools/build.py --check --dialect <dialect-id>` on every dialect you touched and fix everything it reports. If you changed the code, run `python3 -m unittest discover -s tools/tests -t tools` too. The tool does not judge content, so check the rest by hand using the lists below. For many records, write a small throwaway script (for example in Python) and do not commit it unless asked.

## Every file

- [ ] Valid JSON, UTF-8, 2-space indent, no comments, no trailing commas.
- [ ] `meta.json` is an object. The other four files are arrays. Empty arrays are fine.
- [ ] Every record has `id` and `meaning`, and `text` (words, phrases) or `title` (rules, concepts).
- [ ] Every `id` is lowercase Latin letters, digits and hyphens, and unique within its file.
- [ ] No existing `id` was renamed or removed unless the maintainer asked.
- [ ] Records are sorted alphabetically by `id`.
- [ ] `vulgarity` and `humor` are `0` or `1`, `priority` is `0`, `1` or `2`. `humor`, `priority` and `tags` are written in every record; words and phrases also have `origin`, `vulgarity` and `examples`.
- [ ] `tags` come from the allowed list. `origin` follows the labels listed in the dialect's README.
- [ ] No fields exist that are not in `FORMAT.md`.
- [ ] `usage` and `avoid` are English strings or lists of strings.

## Placement of fields

- [ ] `background` appears only in `rules.json`, and only in a dialect with several backgrounds.
- [ ] `variants`, `origin`, `vulgarity` appear only in words and phrases.
- [ ] `examples` do not appear in concepts.

## Backgrounds

For a dialect with several backgrounds:

- [ ] `meta.json` lists the backgrounds, and every `background` value in `rules.json` is one of them.
- [ ] Every object keyed by background in `text`, `variants` and `examples` has **exactly** the declared keys.
- [ ] Every background list in `examples` has at least one item.
- [ ] No word or phrase exists for one background only.
- [ ] In a rule with `background`, `examples` is a plain list.

For a dialect with no background or one background:

- [ ] `background` is not used anywhere.
- [ ] `text` and `variants` are plain values, and `examples` is a plain list.

## Content quality

- [ ] No duplicates: the same word or phrase does not appear twice, nor in both `words.json` and `phrases.json`.
- [ ] One meaning per record.
- [ ] `variants` are really interchangeable.
- [ ] Explanations are in your own words and examples are ordinary sentences, not quotations.
- [ ] Rude, ethnic, religious and death-related records have honest `vulgarity` and sensitive tags.
- [ ] Nothing was invented. Anything uncertain is listed for the maintainer instead of being added as fact.

## What to report

Finish every task with a short report: which files changed, how many records were added or changed, what you validated, and a separate list of items that **need the maintainer's verification**.
