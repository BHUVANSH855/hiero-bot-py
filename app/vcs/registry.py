from __future__ import annotations

from app.vcs.base import VCSClient
from app.vcs.github import GitHubClient

FORGES: dict[str, type[VCSClient]] = {
    "github": GitHubClient,
}


def build_vcs_client(forge: str = "github") -> VCSClient:
    """Construct the VCS client for the selected forge."""
    forge = (forge or "github").lower()
    client_cls = FORGES.get(forge)
    if client_cls is None:
        raise ValueError(
            f"Unknown VCS forge {forge!r}. "
            f"Supported: {', '.join(sorted(FORGES))}."
        )
    return client_cls()