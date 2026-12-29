"""Infrastructure settings: where the data lives. Nothing here depends on a particular dialect."""

REPO = "MykolaVuy/llm-dialects"
DEFAULT_REF = "main"

DIALECTS_DIR = "dialects"
META_DOCUMENT = "meta"

RAW_URL = "https://raw.githubusercontent.com/{repo}/{ref}/dialects/{dialect}/{name}.json"
LISTING_URL = "https://api.github.com/repos/{repo}/contents/dialects?ref={ref}"

HTTP_TIMEOUT_SECONDS = 20
HTTP_RETRIES = 3
