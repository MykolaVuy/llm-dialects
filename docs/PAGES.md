# Bundles by link

GitHub Pages lets anyone get a bundle without installing Python. The page runs the build tool in the visitor's browser with [Pyodide](https://pyodide.org) and takes the options from the address. The site holds only the page, the code and the data: no bundle is stored on GitHub.

## Files

| Path | Purpose |
|---|---|
| [`.github/workflows/pages.yml`](../.github/workflows/pages.yml) | Tests the tool, checks the data, builds and publishes the page |
| [`site/src/Builder.vue`](../site/src/Builder.vue) | The form and the result |
| [`site/src/options.ts`](../site/src/options.ts) | Reads the options from the address and writes them back |
| [`site/src/builder/`](../site/src/builder) | Runs the build tool in a background thread |
| [`site/src/dialects/`](../site/src/dialects) | One folder per dialect: languages of the page, texts, prompts, colours, picture, settings |

The page is made with TypeScript, Vue, Vite and [antdv-next](https://github.com/antdv-next/antdv-next).

Every push to `main` publishes the site again. If the tests or the data check fail, the previous version of the site stays online.

## Turning it on

Once per repository, before the first push to `main`: **Settings → Pages → Build and deployment → Source → GitHub Actions**. The repository must be public, or on a plan that includes Pages for private repositories.

To publish again without a commit: **Actions → Bundle builder on GitHub Pages → Run workflow**.

## Links that build on the fly

```
https://mykolavuy.github.io/llm-dialects/?background=uk&max-vulgarity=0&max-tokens=3000
https://mykolavuy.github.io/llm-dialects/?background=ru&tags=trade+food+-insult&format=json
https://mykolavuy.github.io/llm-dialects/?background=uk&drop=examples
```

The options have the same names as in [`BUILD.md`](BUILD.md), without `--`: `dialect`, `background`, `format`, `kinds`, `tags`, `match`, `max-vulgarity`, `max-humor`, `min-priority`, `max-priority`, `max-examples`, `drop`, `keep`, `max-entities`, `max-tokens`, `share`. In `tags`, `+` stands for a space. Two more belong to the page only: `ui` is its language, and `prompt=1` puts the prompt of the dialect around the bundle. Other options and bad values are ignored.

- **A link with options means exactly what it says:** an option that is not there restricts nothing. The format is `text` if it is not given.
- **A link without options** opens the dialect with its own defaults. For `od-UA` that is the core and the normal entries, `min-priority=1`.
- **The language of the page and the background are independent.** The language comes from `ui`, otherwise from the browser, and only suggests the first background.
- `max-entities` and `share` have no field in the form. The page shows them when they come with a link, and they can be removed there.

## Without a browser

A page needs a browser, so `curl` and programs cannot get a bundle from these links. They build it on their own computer with one command. It needs Python 3.8+ and downloads the current data from GitHub:

```bash
pipx run --spec git+https://github.com/MykolaVuy/llm-dialects llm-dialects --dialect od-UA --background uk --format text
```

With [uv](https://docs.astral.sh/uv/) the beginning is `uvx --from git+https://github.com/MykolaVuy/llm-dialects llm-dialects`. The options are described in [`BUILD.md`](BUILD.md).

## Working on the page

It needs Node.js 22.18 or newer and the command `zip`.

```bash
cd site
npm ci
npm run dev
```

`npm test` checks the options and the texts, `npm run check` checks the types, `npm run build` checks the types too and makes the site in `site/dist`. Both `dev` and `build` first pack the tool and the data into `site/public/app.zip`. After a change in `dialects/` or `tools/`, start `npm run dev` again.

## Changing it

- **A new dialect:** add a folder `site/src/dialects/<dialect-id>/` with an `index.ts` like the one of [`od-UA`](../site/src/dialects/od-UA/index.ts). Until it exists the dialect is not on the page, and the build says so. With two or more dialects the page starts with a choice.
- **Texts and settings** have types in [`site/src/types.ts`](../site/src/types.ts): a missing text stops the build.
- **Languages of the page:** each dialect has its own, in `languages`. With one language there is no switch, and with one background there is no choice of background. `npm test` checks that all languages of a dialect have the same texts and a name for every tag.
- **Prompts:** `prompts.ts` of a dialect holds one prompt per background: the part before the bundle and the part after it. A dialect without backgrounds uses the key `""`. Without `prompts` the form has no switch. The page adds the prompt itself, so it is not counted in the tokens, and JSON with a prompt is saved as `.txt`.
- **A new option of the build tool:** add it to `readOptions` and `writeOptions` in `site/src/options.ts`, and a field to `site/src/Builder.vue`.
- **A new Pyodide version:** change the number in `site/src/builder/worker.ts`.
