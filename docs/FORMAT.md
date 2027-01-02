# LLM Dialects Format

This document describes how data inside the `dialects/` folder is organized and how every JSON file must be written. It applies to **every** dialect in the repository. All examples here use an invented dialect and invented words, so they illustrate the structure only.

It applies **only** to `dialects/`. Build tools, releases and other parts of the repository are documented elsewhere.

The data is written for two kinds of readers: people who want to learn how a dialect sounds, and AI models that need compact, unambiguous instructions for rewriting or voicing text in that dialect.

---

## 1. Folder structure

```
dialects/
├── dialect-one/
│   ├── meta.json        # about the dialect
│   ├── rules.json       # principles of speech and grammar patterns
│   ├── words.json       # single words
│   ├── phrases.json     # fixed expressions, idioms, grammar constructions
│   ├── concepts.json    # cultural context
│   └── README.md        # optional: short human introduction, coverage, status
└── dialect-two/
    └── ...
```

- One folder per dialect. The folder name is the **dialect id**: lowercase Latin letters, digits and hyphens.
- The dialect id never depends on the background language. A bundle is always named after the dialect, whichever background is chosen.
- All five JSON files must exist. A file may contain an empty array `[]`.
- `meta.json` is a single object. The other four files are **arrays of records**.

### What goes where

| File | Contains |
|---|---|
| `rules.json` | How the dialect works as a system: way of thinking, sentence patterns, tone, what to avoid |
| `words.json` | Single words and word-like units |
| `phrases.json` | Multi-word expressions, set phrases, grammar constructions |
| `concepts.json` | Cultural background that shapes speech |

Grammar constructions are not a separate file: put them in `phrases.json` with the tag `grammar`.

---

## 2. General conventions

- **Encoding:** UTF-8, no BOM.
- **Indentation:** 2 spaces. One record is one block, so pull requests show clean diffs.
- **Order:** records inside a file are sorted alphabetically by `id`.
- **No comments:** JSON does not support comments. Explanations belong in this document.
- **Explanations are in English** (`title`, `meaning`, `usage`, `avoid`). Dialect forms and examples are written in the dialect itself.
- **Spelling:** write dialect forms the way they are pronounced and commonly written. Do not "correct" them to the standard spelling of the background language.
- **No implied values.** Service fields are written in **every** record, even when the value is the usual one, so that bundles can always be filtered reliably. In `rules.json` and `concepts.json` these are `humor`, `priority` and `tags`; in `words.json` and `phrases.json` also `origin` and `vulgarity`.

---

## 3. Backgrounds

A **background** is a base language on which a dialect can sit. The dialect's own words and expressions stay recognizable on every background; the surrounding grammar and vocabulary come from the background language.

A dialect can have **any number of backgrounds, including none.** They are declared in `meta.json` in the field `backgrounds`. A background id is a lowercase language code (for example `xx`, `yy`).

### 3.1 Dialects without backgrounds, or with one

`"backgrounds": []` or `"backgrounds": ["xx"]`

There is nothing to choose between, so **no background logic is used at all**:

- the `background` field is not used in any file;
- `text` and `variants` are plain values;
- `examples` is a plain list of strings.

```json
{
  "id": "blorf",
  "text": "blorf",
  "meaning": "Intensifier that strengthens a statement.",
  "examples": ["Blorf, that was fast!"]
}
```

If the dialect has one background, the builder uses it automatically.

### 3.2 Dialects with several backgrounds

`"backgrounds": ["xx", "yy"]`

Two rules apply. Everything else in this document follows from them.

> **Rule A.** Only records in `rules.json` may belong to one background.
> **Rule B.** Every record in `words.json`, `phrases.json` and `concepts.json` must work for **all** backgrounds.

Reason: rules describe how the base language behaves, so they naturally differ per background. Words, phrases and concepts are the dialect's own material. If the dialect has a word, it must be usable on every background, adapted where the forms differ.

Consequences:

- The field `background` exists **only in `rules.json`**. It is not allowed in the other files.
- In `words.json` and `phrases.json`, every language-dependent field must be complete for every background. See 3.3.
- A word or phrase that exists on only one background does not belong in the data until it has been adapted for the others.

### 3.3 Language-dependent fields

Three fields contain dialect text: `text`, `variants` and `examples`. In a dialect with several backgrounds each of them follows one rule:

- A **plain value** (string or list) means "identical for every background".
- An **object keyed by background** means "depends on the background", and it must contain **exactly one key for each background** declared in `meta.json`. Missing keys are an error, not an omission.

Identical on every background:

```json
"text": "blorf"
```

Adapted per background:

```json
"text": { "xx": "snek", "yy": "snik" }
```

`variants` work the same way:

```json
"variants": ["blorp", "blarf"]
```
```json
"variants": {
  "xx": ["snek-one", "snek-two"],
  "yy": ["snik-one"]
}
```

`examples` is always an object with every background key when it is present, because examples are sentences in the background language:

```json
"examples": {
  "xx": ["Snek, that was fast!"],
  "yy": ["Snik, that was fast!"]
}
```

Each background list must contain at least one example. A plain list of examples is allowed only when the sentences are really identical on every background, which is rare.

English fields (`title`, `meaning`, `usage`, `avoid`) are plain strings or lists of strings. They are never split by background.

### 3.4 The `background` field (rules only)

Allowed only in `rules.json` and only in dialects with several backgrounds.

| Value | Meaning |
|---|---|
| `"xx"` | The rule applies only when the bundle uses background `xx` |
| *(field absent)* | The rule applies to every background |

Do not write `""` or `null`. Omit the field instead.

How `examples` look in a rule:

- **Rule with `background`:** a plain list of strings. They are written in that background's language.

  ```json
  "background": "xx",
  "examples": ["Snek, that was fast!"]
  ```

- **Rule without `background`:** the same shape as in words and phrases (an object with all background keys, or a plain list if identical).

Base-language rules usually come in sets: one rule per background, each with its own `background` value, so every background has its own description of how its grammar behaves.

---

## 4. Shared scales

These fields are used for filtering when a bundle is built. They are **service fields** and do not appear in the bundle.

| Field | Values | Usual value | Meaning |
|---|---|---|---|
| `vulgarity` | `0`, `1` | `0` | `0` neutral, `1` rude or obscene |
| `humor` | `0`, `1` | `0` | `0` no humor, `1` irony or comic effect |
| `priority` | `0`, `1`, `2` | `1` | `0` rare, `1` normal, `2` core |

How filters read them:

- `max-vulgarity N` keeps records with `vulgarity <= N`.
- `max-humor N` keeps records with `humor <= N`. Records with `humor` `0` always pass.
- `min-priority N` keeps records with `priority >= N`.
- `max-priority N` keeps records with `priority <= N`.

The fields are always written explicitly: `humor` and `priority` in all four files, `vulgarity` in `words.json` and `phrases.json` (rules and concepts do not have it).

### Choosing values

**vulgarity**
- `0`: ordinary language, safe for any product text.
- `1`: rude, coarse, insulting or obscene. If the language is obscene, say so in `meaning` or `avoid`.

**humor**
- `0`: works in a serious, business or technical text.
- `1`: adds irony, a light tone or a comic effect.

**priority**
- `2`: without it the text will not sound like the dialect.
- `1`: common and useful. Most entries.
- `0`: rare, local or decorative. Included only in "everything" bundles.

---

## 5. Common fields

Fields available in `rules.json`, `words.json`, `phrases.json` and `concepts.json`.

| Field | Type | Required | In bundle | Description |
|---|---|---|---|---|
| `id` | string | yes | no | Stable identifier. See 5.1 |
| `text` | string or object | words, phrases | yes | The dialect form. See 3.3 |
| `title` | string | rules, concepts | yes | Short English name |
| `meaning` | string | yes | yes | What it means or describes, in English |
| `usage` | string or list | no | yes | When and how to use it |
| `avoid` | string or list | no | yes | When **not** to use it, typical mistakes |
| `examples` | object or list | no | yes | See 3.3 and 5.2 |
| `variants` | list or object | no | yes | Interchangeable forms. See 5.3 |
| `background` | string | no | no | **Rules only**, several backgrounds only. See 3.4 |
| `origin` | string | words, phrases | on request | Where the word or phrase comes from. See 5.5 |
| `vulgarity` | 0 or 1 | words, phrases | no | See section 4 |
| `humor` | 0 or 1 | yes | no | See section 4 |
| `priority` | 0, 1 or 2 | yes | no | See section 4 |
| `tags` | list of strings | yes | no | Grouping used only for filtering. At least one tag |

A field marked "words, phrases" is required in those two files and optional in the other files where it is allowed.

"In bundle" describes the default. The fields `variants`, `usage`, `avoid` and `examples` can be removed when building. `origin` is left out to save tokens and is added only on request.

Which files use which fields:

| Field | rules | words | phrases | concepts |
|---|:-:|:-:|:-:|:-:|
| `title` | ✓ | | | ✓ |
| `text` | | ✓ | ✓ | |
| `variants` | | ✓ | ✓ | |
| `examples` | ✓ | ✓ | ✓ | |
| `origin` | | ✓ | ✓ | |
| `background` | ✓ | | | |
| `usage`, `avoid`, `humor`, `priority`, `tags` | ✓ | ✓ | ✓ | ✓ |
| `vulgarity` | | ✓ | ✓ | |

### 5.1 `id`

- Lowercase Latin letters, digits and hyphens only.
- Unique **within its file**.
- **Stable.** Other records and pull requests refer to it. Never rename an `id` once published; fix the text instead.
- Transliterate the dialect form without a strict standard, but be consistent.

### 5.2 `examples`

- Examples are written in the dialect, in the language of the background. They are **not** translated into English.
- Lists do not have to match between backgrounds in content or length. They are not translations of each other, but each background needs at least one.
- Examples are ordinary sentences of the kind people really say. Do not use lines from books, plays, films, songs, or authored jokes and aphorisms.
- One to three short examples are enough. Prefer a full natural sentence to a bare word.
- In `rules.json`, an example may show a transformation in one string: `"<standard text> → <dialect text>"`. The part before the arrow is ordinary text in the standard background language, and the part after it is the same content in the dialect. Words and phrases do not use this form.
- Concepts have no examples.

```json
"examples": {
  "xx": ["The lift is out of order. → Snek, the lift is sleeping!"],
  "yy": ["The lift is not working. → Snik, the lift is sleeping!"]
}
```

### 5.3 `variants`

Interchangeable forms of the same record: synonyms, or small spelling or wording variations.

Use `variants` **only** when the forms are truly interchangeable: the same meaning, register and nuance. If a synonym has its own shade (it is rougher, more formal, or means something narrower), create a **separate record** instead.

Language-dependent in the same way as `text` (see 3.3). The field is optional, and most records do not need it.

### 5.4 `usage` and `avoid`

Both are written for an AI model and a learner at the same time. They are plain English and can be a string or a list of strings.

- `usage` explains the situation, the tone and the placement.
- `avoid` explains what makes the result sound fake or exaggerated. It is the best protection against caricature, so fill it in for important entries.

Good: `"Put it next to the verb or the answer word."`
Bad: `"Very typical."`

### 5.5 `origin`

A lowercase Latin label for the source of the record. It is **required** in `words.json` and `phrases.json`.

Use the English name of the source language when the source is clear. Otherwise use one of the layer labels:

| Label | Meaning |
|---|---|
| `common` | An ordinary word or expression of the background language that is used in a local way |
| `slang` | General slang or street speech |
| `local` | A local coinage, or a word tied to the realities of the place |
| `maritime` | Port and sea words |
| `regional` | A form from the wider region |
| `professional` | Jargon of a trade |
| `archaic` | A word that is going out of use |

Each dialect lists the labels it actually uses in its own `README.md`. Keep labels consistent inside a dialect. If the exact source is uncertain, choose the layer rather than guess an etymology.

### 5.6 `tags`

Tags group records for filtering and are never included in a bundle. Use lowercase Latin words. Prefer tags from this list; add a new tag only if no existing one fits, and add it here at the same time.

| Group | Tags |
|---|---|
| Role | `core`, `grammar`, `particle`, `reaction`, `address`, `greeting`, `culture` |
| Tone | `irony`, `exaggeration`, `curse`, `euphemism`, `insult` |
| Topics | `money`, `food`, `family`, `health`, `clothes`, `city`, `emotion`, `time`, `trade` |
| Sensitive | `ethnic`, `death`, `religion` |

**`core` affects the order.** Among entries of equal `priority`, those tagged `core` enter a size-limited bundle first.

**Sensitive tags are important.** Mark every record that touches ethnicity, death, religion or personal insults, so that products can exclude them.

---

## 6. Files in detail

### 6.1 `meta.json`

A single object.

| Field | Type | Required | Description |
|---|---|---|---|
| `id` | string | yes | Dialect id, equals the folder name |
| `name` | string | yes | English name |
| `description` | string | yes | One or two sentences |
| `backgrounds` | list | yes | Background ids. May be empty `[]` |
| `status` | string | yes | `draft`, `reviewed` or `stable` |

```json
{
  "id": "dialect-one",
  "name": "Example dialect",
  "description": "A made-up dialect used to illustrate the format.",
  "backgrounds": ["xx", "yy"],
  "status": "draft"
}
```

### 6.2 `rules.json`

Principles of speech: how the dialect thinks and builds sentences. Uses `title`, not `text`. This is the only file where `background` is allowed.

| Field | Required |
|---|---|
| `id`, `title`, `meaning` | yes |
| `humor`, `priority`, `tags` | yes |
| `usage`, `avoid`, `examples`, `background` | no |

A rule for every background:

```json
{
  "id": "question-as-answer",
  "title": "Question as an answer",
  "meaning": "A rhetorical question often replaces a direct statement.",
  "usage": [
    "Express disagreement indirectly.",
    "Challenge an assumption through a question."
  ],
  "avoid": "Do not turn every reply into a question.",
  "examples": {
    "xx": ["Snek what for?"],
    "yy": ["Snik what for?"]
  },
  "humor": 1,
  "priority": 2,
  "tags": ["reaction"]
}
```

A pair of rules, one per background, describing the base language:

```json
{
  "id": "foundation-xx",
  "background": "xx",
  "title": "Spoken language XX as the grammatical base",
  "meaning": "With background xx, the dialect is built on spoken xx grammar. It is not the literary standard and not an artificial mix with another language.",
  "usage": [
    "Use spoken xx sentence structure.",
    "Keep the dialect's intonation and conversational logic."
  ],
  "avoid": "Do not switch whole sentences into another language.",
  "examples": ["Snek, are you buying or not?"],
  "humor": 0,
  "priority": 2,
  "tags": ["core", "grammar"]
}
```
```json
{
  "id": "foundation-yy",
  "background": "yy",
  "title": "Spoken language YY as the grammatical base",
  "meaning": "With background yy, the dialect is built on spoken yy grammar. It is not the literary standard and not an artificial mix with another language.",
  "usage": [
    "Use spoken yy sentence structure.",
    "Keep the dialect's intonation and conversational logic."
  ],
  "avoid": "Do not switch whole sentences into another language.",
  "examples": ["Snik, are you buying or not?"],
  "humor": 0,
  "priority": 2,
  "tags": ["core", "grammar"]
}
```

### 6.3 `words.json`

Single words. Uses `text`. No `background` field.

| Field | Required |
|---|---|
| `id`, `text`, `meaning`, `examples`, `origin`, `vulgarity`, `humor`, `priority`, `tags` | yes |
| `usage`, `avoid`, `variants` | no |

A word adapted per background:

```json
{
  "id": "snek",
  "text": { "xx": "snek", "yy": "snik" },
  "meaning": "Intensifier that strengthens affirmation, negation or doubt.",
  "usage": "Put it next to the verb or the answer word.",
  "avoid": "Do not add it to every sentence.",
  "examples": {
    "xx": ["Snek yes!", "Snek no!"],
    "yy": ["Snik yes!"]
  },
  "origin": "slang",
  "vulgarity": 0,
  "humor": 1,
  "priority": 2,
  "tags": ["particle", "core"]
}
```

A word that is identical on every background, with interchangeable synonyms:

```json
{
  "id": "blorf",
  "text": "blorf",
  "variants": ["blorp", "blarf"],
  "meaning": "Money (informal slang).",
  "usage": "Variants are interchangeable. Pick one that fits the context, do not list them together.",
  "examples": {
    "xx": ["Where do I get that much blorf?"],
    "yy": ["Where will I find that much blorf?"]
  },
  "origin": "slang",
  "vulgarity": 0,
  "humor": 0,
  "priority": 1,
  "tags": ["money"]
}
```

A rude word, excluded from "clean" bundles:

```json
{
  "id": "zonk",
  "text": "zonk",
  "meaning": "A fool, an annoying person. A coarse insult.",
  "usage": "Only in informal, emotional speech about a third person.",
  "avoid": "Never use it about the reader or the customer.",
  "examples": {
    "xx": ["Look at this zonk!"],
    "yy": ["Look at that zonk!"]
  },
  "origin": "slang",
  "vulgarity": 1,
  "humor": 1,
  "priority": 1,
  "tags": ["insult"]
}
```

**Polysemy:** if a word has several unrelated meanings, create one record per meaning with its own `id` (`word-meaning-one`, `word-meaning-two`). Do not put two meanings into one `meaning` string.

### 6.4 `phrases.json`

Fixed expressions, idioms and grammar constructions. Same fields as `words.json`, with the same required ones. No `background` field: a phrase must be adapted for every background.

A phrase adapted per background:

```json
{
  "id": "come-on-really",
  "text": { "xx": "Oh, come on, really!", "yy": "Oh, come on, truly!" },
  "meaning": "Don't exaggerate; be serious.",
  "usage": "Skeptical reaction to an exaggerated claim.",
  "avoid": "Do not use it as a greeting or in serious statements.",
  "examples": {
    "xx": ["Oh, come on, really, it's not that expensive!"],
    "yy": ["Oh, come on, truly, it's not that expensive!"]
  },
  "origin": "common",
  "vulgarity": 0,
  "humor": 1,
  "priority": 2,
  "tags": ["reaction", "irony"]
}
```

A grammar construction. It exists for every background, even if the forms differ:

```json
{
  "id": "talk-about-with-for",
  "text": { "xx": "talk for", "yy": "speak for" },
  "meaning": "To talk about something, using a preposition that standard speech does not use here.",
  "usage": "Use it after verbs of speaking when the tone is casual.",
  "avoid": "Do not use it in every sentence; it must sound natural.",
  "examples": {
    "xx": ["Let's talk for business."],
    "yy": ["Let's speak for business."]
  },
  "origin": "common",
  "vulgarity": 0,
  "humor": 0,
  "priority": 1,
  "tags": ["grammar"]
}
```

### 6.5 `concepts.json`

Cultural context that explains why the speech sounds the way it does. Uses `title`. Concepts contain English text only, so they are naturally valid for every background. They have no examples.

| Field | Required |
|---|---|
| `id`, `title`, `meaning` | yes |
| `humor`, `priority`, `tags` | yes |
| `usage`, `avoid` | no |

```json
{
  "id": "trade-shapes-speech",
  "title": "Trade as a model of speech",
  "meaning": "Everyday bargaining shapes the dialect: price, quality, profit, suspicion of the seller and theatrical pressure from the buyer.",
  "usage": [
    "Frame situations through cost, benefit and haggling when it fits the text.",
    "Show attitude and a reaction, not just the facts."
  ],
  "avoid": "Do not force this imagery into texts where it does not belong.",
  "humor": 1,
  "priority": 2,
  "tags": ["trade", "culture"]
}
```

---

## 7. How data becomes a bundle

A bundle is a compact file built from the data for one specific use. It is not stored in the repository.

For a dialect with several backgrounds, the user picks one. The builder then:

1. Keeps rules without `background` and rules whose `background` matches. Words, phrases and concepts have no background filter, because they are valid for all.
2. Drops records filtered out by `vulgarity`, `humor`, `priority` and `tags`.
3. Resolves every object keyed by background to the chosen background.
4. Removes service fields: `id`, `background`, `vulgarity`, `humor`, `priority`, `tags`.
5. Removes `origin`, unless it was asked for.
6. Removes empty fields.

A dialect with no or one background needs no choice.

The bundle always states the dialect id, and, if the dialect has backgrounds, the chosen one as a separate field.

Example. This word:

```json
{
  "id": "snek",
  "text": { "xx": "snek", "yy": "snik" },
  "meaning": "Intensifier that strengthens affirmation, negation or doubt.",
  "examples": { "xx": ["Snek yes!"], "yy": ["Snik yes!"] },
  "origin": "slang",
  "priority": 2,
  "tags": ["particle", "core"]
}
```

becomes, for background `yy`:

```json
{
  "text": "snik",
  "meaning": "Intensifier that strengthens affirmation, negation or doubt.",
  "examples": ["Snik yes!"]
}
```

---

## 8. Writing guidelines

**Sources and copyright.** Language itself is free. Dictionaries, articles and books, as written works, are protected.

- **Words and expressions are free to use.** You may add any word, phrase, toast or saying that is really used in the dialect, even if you found it in a public dictionary. Facts about it (what it means, where it comes from) are free too.
- **Write the explanation yourself.** Do not copy definition texts word for word, and do not reproduce the list and order of any single dictionary. Combine what you know from several sources and from living speech.
- **Examples** may be ordinary sentences of the kind people really say. Do not use lines from books, plays, films, songs, or authored jokes and aphorisms.
- If a source requires attribution or a specific license, tell the maintainers before adding material from it.
- If you are unsure, ask in an issue first.

**Quality.**

- Explain **when not** to use an entry, not only when to use it.
- Dialect markers must stay natural. Anything that would sound like a caricature if used in every sentence should say so in `avoid`.
- Prefer one clear meaning per record.
- Mark rude, ethnic, religious and death-related records honestly with `vulgarity` and sensitive `tags`.
- Describe the dialect as living speech, not as a standard to be enforced.

---

## 9. Validation rules

A file is valid when all of this is true.

**Every file**
- Valid JSON, UTF-8.
- Every record has `id`, and every `id` is unique within its file.
- Every record has `meaning`, and `text` (words, phrases) or `title` (rules, concepts).
- `vulgarity` and `humor` are `0` or `1`, `priority` is `0`, `1` or `2`.
- `tags` come from section 5.6.
- In `words.json` and `phrases.json` every record has `examples`, `origin`, `vulgarity`, `humor`, `priority` and at least one tag, with no field left out because it equals the default.
- In `rules.json` and `concepts.json` every record has `humor`, `priority` and at least one tag.
- `origin` uses the labels of section 5.5.

**Dialect with several backgrounds**
- `background` appears only in `rules.json`, and its value is a declared background.
- In `words.json` and `phrases.json`, every object keyed by background has **exactly** the declared background keys.
- Every background list in `examples` has at least one item.

**Dialect with no or one background**
- `background` is not used anywhere.
- `text` and `variants` are plain values, and `examples` is a plain list.

## 10. Checklist for a new record

- [ ] `id` is lowercase Latin with hyphens, unique in the file, and never changes later.
- [ ] `text` (or `title` in rules and concepts) and `meaning` are filled in.
- [ ] `meaning`, `usage` and `avoid` are in English and in your own words.
- [ ] In a multi-background dialect, forms that differ are adapted for **every** background.
- [ ] `background` is used only in a rule, and only when the rule really applies to one background.
- [ ] `examples` are natural sentences, not lines copied from authored works; one or more for each background.
- [ ] In words and phrases, `origin`, `vulgarity`, `humor`, `priority` and `tags` are all written, even at their default values.
- [ ] In rules and concepts, `humor`, `priority` and `tags` are all written.
- [ ] `origin` and `tags` follow the allowed lists.
- [ ] Sensitive content is tagged.
- [ ] The file is valid JSON and records stay sorted by `id`.
