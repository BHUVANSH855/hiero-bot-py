import pytest

from app.vcs import VCSClient
from app.vcs.github import GitHubClient
from app.vcs.registry import FORGES, build_vcs_client


def test_build_vcs_client_defaults_to_github(monkeypatch: pytest.MonkeyPatch) -> None:
    class FakeGitHubClient:
        pass

    monkeypatch.setitem(FORGES, "github", FakeGitHubClient)

    assert isinstance(build_vcs_client(), FakeGitHubClient)
    assert isinstance(build_vcs_client("GitHub"), FakeGitHubClient)


def test_build_vcs_client_rejects_unknown_forge() -> None:
    with pytest.raises(ValueError, match="Unknown VCS forge"):
        build_vcs_client("unknown")


def test_vcs_package_exports() -> None:
    assert FORGES["github"] is GitHubClient
    assert issubclass(GitHubClient, VCSClient)
