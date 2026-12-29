"""Downloads a URL. Kept apart from GitHubSource so that tests can replace the network."""
import time
import urllib.error
import urllib.request

from ..config import HTTP_RETRIES, HTTP_TIMEOUT_SECONDS
from ..errors import SourceError


class NotFound(SourceError):
    """The server answered 404."""


class HttpFetcher:
    def __init__(self, timeout: float = HTTP_TIMEOUT_SECONDS, retries: int = HTTP_RETRIES, sleep=time.sleep):
        self.timeout = timeout
        self.retries = retries
        self.sleep = sleep

    def fetch(self, url: str) -> bytes:
        """Temporary failures are retried; a definite answer such as 404 is not."""
        problem = None
        for attempt in range(self.retries):
            if attempt:
                self.sleep(2 ** (attempt - 1))
            try:
                request = urllib.request.Request(url, headers={"User-Agent": "dialect-bundle-builder"})
                with urllib.request.urlopen(request, timeout=self.timeout) as response:
                    return response.read()
            except urllib.error.HTTPError as e:
                if e.code == 404:
                    raise NotFound("not found: %s" % url)
                problem = "HTTP %d" % e.code
                if e.code < 500:
                    break
            except OSError as e:                     # URLError and timeouts included
                problem = str(getattr(e, "reason", e))
        raise SourceError("cannot download %s: %s" % (url, problem))
