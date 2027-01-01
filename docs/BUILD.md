# Building a bundle

`tools/build.py` turns the data of a dialect into a compact bundle for a prompt, as JSON or text. Bundles are not stored in the repository or in releases: everyone builds the one they need. To get a bundle by link, without Python, see [`PAGES.md`](PAGES.md). The tool needs Python 3.8+ and nothing else.

## Quick start

Run the commands from the root of the repository:

```bash
python3 tools/build.py --background uk -o od-UA.json
python3 tools/build.py --background uk --max-vulgarity 0 --max-tokens 3000 --format text
python3 tools/build.py --background ru --tags trade -insult
```

The bundle goes to standard output, or to a file with `-o`. A name without a folder, such as `-o od-UA.json`, is saved in `bundles/` in the current folder, which git ignores. To save elsewhere, give a path: `-o ./od-UA.json` or `-o some/folder/od-UA.json`. Missing folders are created. A short summary goes to standard error.

**Every option is optional, and an option that is not given restricts nothing.** There are two exceptions, where the tool refuses to guess:

- the dialect has several backgrounds: `--background` is required, because a bundle cannot hold two of them;
- there are several dialects: `--dialect` is required.

The field `origin` is left out by default: it costs tokens and says little about how to speak. Add it with `--keep origin`.

## Options

| Option | Meaning |
|---|---|
| `--dialect ID` | The dialect |
| `--background ID` | The background language |
| `--kinds rules,words` | Only these kinds of entries: `rules`, `concepts`, `phrases`, `words` |
| `--tags trade -insult` | Include and exclude tags, see below |
| `--match any\|all` | An entry needs any (default) or all of the included tags |
| `--max-vulgarity N`, `--max-humor N` | Keep entries up to this level, `0` or `1` |
| `--min-priority N` | Keeps entries with this priority and higher: `2` the core only, `1` the core and the normal entries, `0` everything |
| `--max-priority N` | Keeps entries with this priority and lower. Below `2` the core entries are left out, and with them the main rules |
| `--max-examples N` | At most N examples per entry |
| `--drop examples,avoid` | Remove fields: `variants`, `usage`, `avoid`, `examples` |
| `--keep origin` | Include `origin`, which is left out by default |
| `--max-entities N`, `--max-tokens N` | Size limits, see below |
| `--share rules=40,words=30` | How the limit is split between kinds |
| `--format json\|text` | Default: by the extension of `-o` (`.json`, `.txt`, `.md`), otherwise `json` |
| `--pretty`, `--no-header` | Indented JSON; text without the header |
| `-o FILE`, `--quiet` | Output file; no summary |
| `--data-dir DIR` | Read the dialects from this folder |
| `--ref TAG`, `--repo OWNER/NAME`, `--remote` | Download the data from GitHub |
| `--check`, `--strict` | Validate the data; with `--strict` warnings fail too |
| `--list-dialects` | List the dialects |

### Tags

A tag without a sign includes, a tag with `-` excludes. Quotes are optional.

- Included tags narrow only **words and phrases**. Rules and concepts stay, because without them a bundle does not describe how the dialect works. Remove them with `--kinds` if you need to.
- Excluded tags apply to **everything**, so `-ethnic` also removes concepts and rules on that topic.

### Size

Without a limit everything that passed the filters is included. With a limit, each kind first fills its own share (by default rules 45%, concepts 10%, phrases 20%, words 25%), entries with a higher `priority` first and, among equal ones, those with the tag `core`. Space that a kind did not use goes to the best remaining entries of the other kinds. The result is always the same for the same input.

`--max-tokens` works with an **estimate**, because every model counts tokens differently. Leave a margin if your limit is hard.

## Where the data comes from

1. `--data-dir`, if given.
2. GitHub, if `--ref`, `--repo` or `--remote` is given.
3. The `dialects/` folder of this repository, or of the current folder.
4. Otherwise GitHub, branch `main`.

Downloading works only while the repository is public.

## Checking the data

```bash
python3 tools/build.py --check
```

The rules come from [`FORMAT.md`](FORMAT.md). Errors make the data unusable, and a bundle is not built until they are fixed. Warnings, such as a wrong order of records, do not stop the build.

Exit codes: `0` success, `1` the check found problems, `2` a wrong option or unreadable data.

## Structure of the code

`tools/build.py` only starts the program. The code is in `tools/src/app`:

| Package | Responsibility |
|---|---|
| `domain` | Dialects, entries and the data contract (`schema.py` follows `FORMAT.md`) |
| `sources` | Reading from a folder or from GitHub |
| `validation` | One class per rule |
| `selection` | One class per filter |
| `resolution` | One background, no service fields |
| `budget` | Token estimate and size limits |
| `render` | JSON and text |
| `bundling` | The pipeline that connects the parts |
| `cli` | Arguments and commands |

To add a filter, a rule or a format, write a class and register it in `selection/factory.py`, `validation/rules/__init__.py` or `render/registry.py`.

Tests repeat this structure in `tools/tests/unit`:

```bash
python3 -m unittest discover -s tools/tests -t tools
```

In IntelliJ IDEA mark `tools/src` and `tools` as Sources Root.
