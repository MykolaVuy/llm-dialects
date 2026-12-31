# Bundles by link

GitHub Pages lets anyone get a bundle without installing Python. The page runs the build tool in the visitor's browser with [Pyodide](https://pyodide.org) and takes the options from the address. The site holds only the page, the code and the data: no bundle is stored on GitHub.

## Files

| File | Purpose |
|---|---|
| [`.github/workflows/pages.yml`](../.github/workflows/pages.yml) | Tests the tool, checks the data and publishes the site |
| [`site/index.html`](../site/index.html) | The page that builds a bundle in the browser |

These files are the live version: GitHub runs the workflow straight from the repository, so there is nothing to copy or synchronize. Every push to `main` publishes the site again. If the tests or the data check fail, the previous version of the site stays online.

## Turning it on

Once per repository, before the first push to `main`: **Settings → Pages → Build and deployment → Source → GitHub Actions**. The repository must be public, or on a plan that includes Pages for private repositories.

To publish again without a commit: **Actions → Bundle builder on GitHub Pages → Run workflow**.

## Links that build on the fly

```
https://mykolavuy.github.io/llm-dialects/?background=uk&max-vulgarity=0&max-tokens=3000
https://mykolavuy.github.io/llm-dialects/?background=ru&tags=trade+food+-insult&format=json
https://mykolavuy.github.io/llm-dialects/?background=uk&drop=examples
```

The options have the same names as in [`BUILD.md`](BUILD.md), without `--`: `dialect`, `background`, `format`, `kinds`, `tags`, `match`, `max-vulgarity`, `max-humor`, `min-priority`, `max-examples`, `drop`, `keep`, `max-entities`, `max-tokens`, `share`. In `tags`, `+` stands for a space. Other options are ignored. The page defaults to dialect `od-UA`, background `uk` and format `text`.

## Without a browser

A page needs a browser, so `curl` and programs cannot get a bundle from these links. They build it on their own computer with one command. It needs Python 3.8+ and downloads the current data from GitHub:

```bash
pipx run --spec git+https://github.com/MykolaVuy/llm-dialects llm-dialects --dialect od-UA --background uk --format text
```

With [uv](https://docs.astral.sh/uv/) the beginning is `uvx --from git+https://github.com/MykolaVuy/llm-dialects llm-dialects`. The options are described in [`BUILD.md`](BUILD.md).

## Changing it

- **A new dialect:** nothing to change, the page finds it by its id. If it has backgrounds other than `uk` and `ru`, add them to the list `background` in `site/index.html`.
- **A new option of the build tool:** add its name to `OPTIONS` and, if needed, a field to the form in `site/index.html`.
- **A new Pyodide version:** change the number in the import line of `site/index.html`.

## Trying the page locally

```bash
mkdir -p _site && cp site/index.html _site/
zip -qr _site/app.zip tools/src dialects -x '*__pycache__*'
python3 -m http.server 8000 -d _site
```

Then open <http://localhost:8000>.
