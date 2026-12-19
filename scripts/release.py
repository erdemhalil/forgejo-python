"""Cut a release: bump the version, release the changelog, regenerate the docs, commit, tag, and optionally push.

Run as ``uv run python scripts/release.py <version> [--push]``. The sequence:

1. Preflight: clean working tree, HEAD on ``main``, and the target version differs from the current one.
2. ``uv version <version>`` bumps pyproject.toml and updates uv.lock.
3. CHANGELOG.md: the released heading goes under a fresh ``## [Unreleased]``, and the link-reference block gains
   the Keep a Changelog compare links.
4. ``uv run python scripts/gen_docs.py`` regenerates the docs copy of the changelog.
5. Only the files that actually changed are staged and committed as ``Release <version>`` and tagged ``v<version>``.
6. With ``--push`` the commit and tag go to ``origin/main``; the Release workflow then builds, publishes to PyPI
   (irreversible), and creates the GitHub Release.

Every stage aborts loudly with a non-zero exit; stages that mutate the tree report what changed and how to revert.
"""

from __future__ import annotations

import argparse
import re
import shutil
import subprocess
import sys
import tomllib
from datetime import UTC, datetime
from pathlib import Path

REPO_ROOT = Path(__file__).resolve().parents[1]
PYPROJECT = REPO_ROOT / "pyproject.toml"
CHANGELOG = REPO_ROOT / "CHANGELOG.md"
RELEASE_FILES: tuple[str, ...] = ("pyproject.toml", "uv.lock", "CHANGELOG.md", "docs/changelog.md")

_VERSION_RE: re.Pattern[str] = re.compile(r"^\d+\.\d+\.\d+$")
# A Keep a Changelog link reference: ``[0.2.0]: https://github.com/.../compare/v0.1.0...v0.2.0``
_LINK_REF_RE: re.Pattern[str] = re.compile(r"^\[[^\]]+\]: \S+$")


def _say(message: str) -> None:
    """Write a line to stdout (``sys.stdout.write`` keeps the T20 flake8-print rule quiet)."""
    sys.stdout.write(f"{message}\n")


def _parse_args() -> argparse.Namespace:
    """Parse the CLI arguments; argparse exits with usage text on bad input."""
    parser = argparse.ArgumentParser(
        prog="release.py",
        description="Cut a release: bump the version, cut the changelog, regenerate the docs, commit, and tag.",
        epilog="Example: uv run python scripts/release.py 0.3.0",
    )
    parser.add_argument("version", metavar="<version>", help="the version to release (X.Y.Z), e.g. 0.3.0")
    parser.add_argument(
        "--push", action="store_true", help="push main and the tag; this publishes to PyPI irreversibly"
    )
    return parser.parse_args()


def _run(command: list[str], *, capture: bool = False, hint: str = "") -> str:
    """Run ``command`` from the repo root; with ``capture`` return stdout, else let the output pass through."""
    try:
        completed = subprocess.run(  # noqa: S603 - only invokes the git/uv executables resolved via shutil.which
            command,
            check=True,
            cwd=REPO_ROOT,
            capture_output=capture,
            encoding="utf-8",
        )
    except subprocess.CalledProcessError as error:
        detail = (error.stderr or error.stdout or "").strip()
        suffix = f": {detail}" if detail else ""
        note = f"\nhint: {hint}" if hint else ""
        sys.exit(f"`{' '.join(command)}` failed with exit code {error.returncode}{suffix}{note}")
    return completed.stdout or ""


def _project_version() -> str:
    """The current version from pyproject.toml, read with tomllib."""
    data = tomllib.loads(PYPROJECT.read_text(encoding="utf-8"))
    project = data.get("project")
    version = project.get("version") if isinstance(project, dict) else None
    if not isinstance(version, str):
        sys.exit("pyproject.toml: no [project] version found; aborting")
    return version


def _preflight(git: str, version: str) -> str:
    """Abort unless the tree is clean, HEAD is ``main``, and the version changes; return the previous version."""
    status = _run([git, "status", "--porcelain"], capture=True)
    if status:
        sys.exit("preflight: the working tree is not clean; commit or stash these changes first:\n" + status.rstrip())
    branch = _run([git, "rev-parse", "--abbrev-ref", "HEAD"], capture=True).strip()
    if branch != "main":
        sys.exit(f"preflight: releases are cut from main, but HEAD is on {branch!r}")
    previous = _project_version()
    if previous == version:
        sys.exit(f"preflight: pyproject.toml is already at {version}; pass the next version to release")
    return previous


def _today() -> str:
    """Today's ISO date (UTC) for the released changelog heading."""
    return datetime.now(tz=UTC).date().isoformat()


def _release_heading(lines: list[str], version: str, date: str) -> list[str]:
    """Replace only the ``## [Unreleased]`` heading line with a fresh Unreleased above the released heading."""
    indexes = [i for i, line in enumerate(lines) if line == "## [Unreleased]"]
    if len(indexes) != 1:
        sys.exit(f"CHANGELOG.md: expected exactly one '## [Unreleased]' heading, found {len(indexes)}; aborting")
    at = indexes[0]
    return [*lines[:at], "## [Unreleased]", "", f"## [{version}] - {date}", *lines[at + 1 :]]


def _link_refs(lines: list[str], version: str, previous: str) -> list[str]:
    """Rewrite the trailing link-reference block per Keep a Changelog; abort on any structural surprise."""
    trailing_blanks = 0
    while trailing_blanks < len(lines) and lines[-1 - trailing_blanks] == "":
        trailing_blanks += 1
    end = len(lines) - trailing_blanks
    start = end
    while start > 0 and _LINK_REF_RE.match(lines[start - 1]):
        start -= 1
    block = lines[start:end]
    if not block:
        sys.exit("CHANGELOG.md: no link-reference block at the end of the file; aborting")
    at = [i for i, line in enumerate(block) if line.startswith("[Unreleased]: ")]
    if len(at) != 1:
        sys.exit(f"CHANGELOG.md: expected exactly one '[Unreleased]:' link reference, found {len(at)}; aborting")
    at = at[0]
    if any(line.startswith(f"[{version}]: ") for line in block):
        sys.exit(f"CHANGELOG.md: the link-reference block already has a link for {version}; aborting")
    # The old [Unreleased] link must be the compare link for the previous version; its base is reused below.
    url = block[at].removeprefix("[Unreleased]: ")
    if not url.endswith(f"/v{previous}...HEAD"):
        sys.exit(f"CHANGELOG.md: unexpected '[Unreleased]' link {url!r}; expected .../compare/v{previous}...HEAD")
    base = url.removesuffix(f"/v{previous}...HEAD")
    if not base.endswith("/compare"):
        sys.exit(f"CHANGELOG.md: unexpected '[Unreleased]' link {url!r}; expected a /compare/ link")
    unreleased = f"[Unreleased]: {base}/v{version}...HEAD"
    released = f"[{version}]: {base}/v{previous}...v{version}"
    # A previous-version line keeps whatever it has: a compare link if one exists, else its tag link.
    return [*lines[:start], *block[:at], unreleased, released, *block[at + 1 :], *lines[end:]]


def _changelog_release_text(version: str, previous: str, date: str) -> str:
    """Validate CHANGELOG.md and return the released text; nothing is written until validation passes."""
    text = CHANGELOG.read_text(encoding="utf-8")
    lines = text.splitlines()
    lines = _release_heading(lines, version, date)
    lines = _link_refs(lines, version, previous)
    return "\n".join(lines) + ("\n" if text.endswith("\n") else "")


def _verify(uv: str, version: str) -> None:
    """Confirm the bump and the changelog heading landed as intended."""
    current = _run([uv, "version", "--short"], capture=True).strip()
    if current != version:
        sys.exit(f"verification failed: uv version --short reports {current!r}, expected {version!r}")
    if f"## [{version}] - " not in CHANGELOG.read_text(encoding="utf-8"):
        sys.exit(f"verification failed: CHANGELOG.md has no '## [{version}] - ' heading")


def _commit_and_tag(git: str, version: str, *, push: bool, revert_hint: str) -> None:
    """Stage only the changed release files, commit them as ``Release <version>``, and tag ``v<version>``."""
    changed = [path for path in RELEASE_FILES if _run([git, "status", "--porcelain", "--", path], capture=True)]
    if not changed:
        sys.exit("nothing to commit: none of the expected release files changed")
    _run([git, "add", *changed], hint=revert_hint)
    _run([git, "commit", "-m", f"Release {version}"], hint=revert_hint)
    _run([git, "tag", f"v{version}"], hint=f"the release commit exists; tag manually with `git tag v{version}`")
    _say(f"committed {', '.join(changed)} and tagged v{version}")
    push_command = f"git push origin main v{version}"
    if push:
        push_hint = f"the commit and tag are local; run `{push_command}` when ready"
        _run([git, "push", "origin", "main", f"v{version}"], hint=push_hint)
        _say("pushed. The Release workflow will now build, publish to PyPI, and create the GitHub Release.")
        _say("Note: publishing to PyPI is irreversible.")
    else:
        _say(f"not pushed; run `{push_command}` when ready.")
        _say("Warning: pushing the tag publishes to PyPI irreversibly.")


def main() -> None:
    """Run the release sequence; abort loudly before any mutation on preflight or structure failure."""
    args = _parse_args()
    version = args.version
    if not _VERSION_RE.fullmatch(version):
        sys.exit(f"invalid version {version!r}: expected X.Y.Z (digits only), e.g. 0.3.0")
    git = shutil.which("git")
    if git is None:
        sys.exit("git not found on PATH")
    uv = shutil.which("uv")
    if uv is None:
        sys.exit("uv not found on PATH")

    previous = _preflight(git, version)
    changelog_text = _changelog_release_text(version, previous, _today())
    revert_hint = f"pyproject.toml, uv.lock, and CHANGELOG.md are already modified; revert with `uv version {previous}`"

    _run([uv, "version", version], hint=revert_hint)
    CHANGELOG.write_text(changelog_text, encoding="utf-8", newline="\n")
    _say(f"changelog: released [{version}] under a fresh [Unreleased]")
    _run([uv, "run", "python", "scripts/gen_docs.py"], hint=revert_hint)
    _verify(uv, version)
    _commit_and_tag(git, version, push=args.push, revert_hint=revert_hint)


if __name__ == "__main__":
    main()
