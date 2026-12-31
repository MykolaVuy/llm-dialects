# LLM Dialects

**Open, structured descriptions of spoken dialects, written for people and for AI.**

Standard translators and language models handle standard languages well. Living dialects are a different story: regional speech, city slang and local ways of thinking are usually missing, flattened into the standard language, or turned into caricature.

**[Build a bundle in your browser](https://mykolavuy.github.io/llm-dialects/)**: choose the options, copy the result into a prompt. Nothing to install.

This project collects dialects as clean, documented JSON data: words, expressions, speech rules and cultural context, each with a plain-English explanation, examples and guidance on when **not** to use it. The data can be dropped into a prompt, so an AI can rewrite text or prepare a voice-over in a dialect that it would otherwise not know.

## Why this project exists

- **Dialects are living culture.** They deserve to be described carefully by the people who speak them, before they fade or get reduced to a few stereotypical words.
- **AI needs good instructions.** A model given a vague request ("make it sound like a local") produces a parody. A model given curated words, speech patterns, tone and explicit "avoid" notes produces something much closer to real speech.
- **Open and reusable.** Everything is openly licensed and machine-readable. Anyone can build on it: translation services, voice and dubbing tools, games, education, research.
- **Compact on purpose.** Dialect dictionaries are large, but a prompt is not. The data is structured so that only the needed subset (by background language, level of vulgarity, amount of humor, priority) can be assembled into a small bundle instead of sending everything to a model.

## What is inside

Each dialect lives in its own folder under `dialects/` and consists of five JSON files:

| File | Contents |
|---|---|
| `meta.json` | About the dialect: name, description, backgrounds, status |
| `rules.json` | Principles of speech: way of thinking, sentence patterns, tone, what to avoid |
| `words.json` | Single words, with meaning, usage and examples |
| `phrases.json` | Expressions, set phrases and grammar constructions |
| `concepts.json` | Cultural context that shapes how the dialect sounds |

The full specification is in [`docs/FORMAT.md`](docs/FORMAT.md).

## Dialects

| Dialect | Id | Status |
|---|---|---|
| Odessa speech (Odesa, Ukraine) | `od-UA` | draft |

The first dialect is **Odessa speech**, the urban dialect of Odesa. Its folder has its own README with a description of the dialect and notes on how it is documented: [`dialects/od-UA/`](dialects/od-UA/).

More dialects are welcome. See below.

## Status

The project is at an early stage:

- [x] Data format specification
- [ ] First dialect (Odessa): initial set of rules, words, phrases and concepts
- [x] Build tool that assembles a compact bundle by filters
- [x] [Bundle builder in the browser](https://mykolavuy.github.io/llm-dialects/)

## Building a bundle

Bundles are not stored anywhere: everyone builds the one they need. There are two ways.

**In the browser.** Open the [bundle builder](https://mykolavuy.github.io/llm-dialects/), choose the options, then copy the bundle or download the file.

More about the links is in [`docs/PAGES.md`](docs/PAGES.md).

**With Python.** Python 3.8+ is enough, there is nothing to install. Run the commands from the root of the repository:

```bash
python3 tools/build.py --background uk --max-vulgarity 0 -o od-UA.json
python3 tools/build.py --background ru --tags trade -insult --max-tokens 3000 --format text
```

All the options are described in [`docs/BUILD.md`](docs/BUILD.md).

## Contributing: join us

This project only works with real speakers and real knowledge. You are welcome to help, whether you are:

- **A native or heritage speaker** who can add words, expressions and natural examples, or fix something that sounds wrong.
- **A linguist or student of dialects** who can review entries, tags and explanations.
- **A developer** who can help with the build tool, validation and releases.
- **A speaker of another dialect** who wants to add a new dialect to the repository. The format is designed for that.
- **Anyone who spots a mistake**, an offensive entry or a missing piece of context.

How to start:

1. Read [`docs/FORMAT.md`](docs/FORMAT.md).
2. Read [`CONTRIBUTING.md`](CONTRIBUTING.md).
3. Open an issue to propose an entry or a dialect, or send a pull request.

A few ground rules that keep the data usable and safe:

- Words and expressions of a language are free to use. Write explanations **in your own words**, and do not copy dictionary definitions, or lines from books, plays, films, songs or authored jokes.
- Be honest about rude, ethnic, religious and sensitive material, and mark it with the right `vulgarity` level and tags.
- Describe how people actually speak. This is documentation of living speech, not a set of rules for how people must speak.

## Responsible use

The data is a stylization aid and a record of living speech. It is **not** a normative dictionary, and it must not be used to impersonate real people or to mock a community. Some entries are marked as sensitive so that products can exclude them.

If you are the author of material you believe was included without permission, or you find an entry that is harmful or inaccurate, please open an issue. Problematic entries will be reviewed and removed quickly.

## License

- **Data** (everything in `dialects/` and `docs/`): [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE-DATA). You may use, share and adapt the data for any purpose, including commercially, as long as you give appropriate credit.
- **Code** (the build tools): [MIT License](LICENSE-CODE).

### How to give credit

A short notice is enough, in a place that fits your product (documentation, an "about" page, credits, or the repository of your project):

```
Contains data from "LLM Dialects" (https://github.com/MykolaVuy/llm-dialects),
licensed under CC BY 4.0 (https://creativecommons.org/licenses/by/4.0/).
```

If you modified the data, please say so. When you only use the data inside a prompt, credit in your project's documentation is fine; the generated text itself does not need a notice.

### Contributions

By contributing to the data you agree that your contribution is released under CC BY 4.0. Please submit only material you have the right to license: words and expressions of the language are free to use, but do not copy text from other works.
