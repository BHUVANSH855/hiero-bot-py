"""Compatibility exports for the GitHub client."""

import asyncio
import time

from app.vcs.github.client import MAX_PAGES, GitHubClient, _normalize_private_key

__all__ = (
    "MAX_PAGES",
    "GitHubClient",
    "_normalize_private_key",
    "asyncio",
    "time",
)
