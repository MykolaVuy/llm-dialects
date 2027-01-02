# Data format rules

Read this before you create or edit anything in `dialects/`. It is a condensed checklist of [`docs/FORMAT.md`](../../docs/FORMAT.md). Open `FORMAT.md` for full details and examples, and treat it as the source of truth.

## Hard rules

1. Every dialect folder has exactly these files: `meta.json`, `rules.json`, `words.json`, `phrases.json`, `concepts.json`. `meta.json` is an object, the others are arrays of records.
2. **Do not invent** new fields, tags, `origin` values or scale values. If you believe one is needed, propose it to the maintainer and update `FORMAT.md` in the same change, but only with their approval.
3. JSON style: UTF-8, 2-space indent, no comments, no trailing commas.
4. Records in each file are sorted alphabetically by `id`.
5. Write service fields explicitly in every record, even at their usual value: `humor`, `priority` and `tags` everywhere, plus `origin` and `vulgarity` in words and phrases.

## Records

| Field | Notes |
|---|---|
| `id` | Lowercase Latin letters, digits, hyphens. Unique within the file. **Never rename an existing id.** |
| `text` | Words and phrases: the dialect form |
| `title` | Rules and concepts: short English name |
| `meaning` | Required, English, one meaning per record |
| `usage`, `avoid` | Optional, English, string or list of strings |
| `examples` | Required in words and phrases, optional in rules. Dialect text only, never translated into English. In rules, an example may also be a pair in one string: `"<standard text> → <dialect text>"`. Not used in concepts |
| `variants` | Optional. Only for truly interchangeable forms |
| `origin` | Required, words and phrases only |
| `vulgarity` | Required, words and phrases only |
| `humor`, `priority`, `tags` | Required in every file, at least one tag |
| `background` | Rules only, see below |

Always required: `id`, `meaning`, and `text` (words, phrases) or `title` (rules, concepts), plus the service fields above.

Polysemy: one record per meaning, each with its own `id`. Never put two meanings in one `meaning`.

## Scales

| Field | Values | Usual value |
|---|---|---|
| `vulgarity` | 0 neutral, 1 rude or obscene | 0 |
| `humor` | 0 none, 1 irony or comic effect | 0 |
| `priority` | 0 rare, 1 normal, 2 core | 1 |

## Backgrounds

A background is a base language on which a dialect sits. Backgrounds are declared in `meta.json` under `backgrounds` and may be an empty list, one value, or several.

**No background or one background:** do not use `background` anywhere. `text` and `variants` are plain values. `examples` is a plain list of strings.

**Several backgrounds:**

- Only records in `rules.json` may have a `background` field. Absent means the rule applies to every background.
- Words, phrases and concepts must work for **all** backgrounds. Never add a word or phrase that exists for one background only. Adapt it for the others first, or do not add it.
- A language-dependent field is either a plain value (identical everywhere) or an object keyed by background. An object must contain **exactly** the declared backgrounds, no more, no fewer.
- `examples` in words and phrases is an object with every background key, and each list has at least one item.
- In a rule that has `background`, `examples` is a plain list of strings.

## Service fields

`id`, `background`, `vulgarity`, `humor`, `priority` and `tags` are used for filtering and never appear in a bundle. Do not rely on them to carry information a model needs. Put such information in `meaning`, `usage` or `avoid`.

## Allowed tags

- Role: `core`, `grammar`, `particle`, `reaction`, `address`, `greeting`, `culture`
- Tone: `irony`, `exaggeration`, `curse`, `euphemism`, `insult`
- Topics: `money`, `food`, `family`, `health`, `clothes`, `city`, `emotion`, `time`, `trade`
- Sensitive: `ethnic`, `death`, `religion`

The authoritative list is section 5.6 of `FORMAT.md`.
