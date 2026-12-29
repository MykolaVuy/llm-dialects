"""Decides which source to use."""
from pathlib import Path
from typing import Iterable, Optional

from ..config import DIALECTS_DIR
from ..errors import OptionError
from .base import DialectSource
from .github import GitHubSource
from .local import LocalSource

_REPOSITORY_ROOT = Path(__file__).resolve().parents[4]       # <root>/tools/src/app/sources/select.py


def choose_source(data_dir: Optional[str] = None, repo: Optional[str] = None, ref: Optional[str] = None,
                  remote: bool = False, search: Optional[Iterable[Path]] = None) -> DialectSource:
    """An explicit choice wins; then a local 'dialects' folder; then GitHub."""
    wants_github = bool(remote or repo or ref)
    if data_dir:
        if wants_github:
            raise OptionError("--data-dir cannot be combined with --remote, --repo or --ref")
        return LocalSource(data_dir)
    if not wants_github:
        for root in (_REPOSITORY_ROOT, Path.cwd()) if search is None else search:
            if (root / DIALECTS_DIR).is_dir():
                return LocalSource(root / DIALECTS_DIR)
    return GitHubSource(repo=repo, ref=ref)
