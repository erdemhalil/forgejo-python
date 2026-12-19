---
title: "Changelog"
description: "Release notes for pyfj."
---

# Changelog

## [Unreleased]

### Added

- Forgejo 17 API coverage (Spec bumped from 16.0.4 to 17.0.4, vendored from the v17.0.4 release). Six new operations: `client.repos.actions.runs.rerun(...)`, `client.repos.actions.jobs.get(...)`, `client.repos.actions.jobs.rerun(...)`, `client.repos.issues.lock.update(...)` / `client.repos.issues.lock.delete(...)`, and `client.user.actions.secrets.list(...)`; two new models, `ActionRunJobStep` (job steps on `ActionRunJob`) and `IssueLockOption`.

### Changed

- **Breaking:** creating an OAuth2 application (`POST /user/applications/oauth2`) no longer returns the created application per the Forgejo 17 Spec; the method now returns `None`. List applications with `client.user.applications.oauth2.list(...)` to find the new id.
- **Breaking:** `admin.users.tokens.create(...)` and `client.users.tokens.create(...)` now return `None` where the Spec previously documented an `AccessToken` body.
- `admin.users.create(...)` no longer requires `email` (optional in the Forgejo 17 Spec).
- Integration suite now targets the `forgejo:17` container image.
- Dev dependencies bumped to current versions (`pytest 9.2`, `pytest-asyncio 1.5`, `ruff 0.17`, `ty 1.5`). Ruff lint selection now uses `extend-select` (defaults plus the curated set); ty is strict by default (`all = "error"`) with the soundness rules it gained in 1.x active, `possibly-unresolved-reference` at warn, and `str | None` truthiness relaxed only in the codegen tooling and tests.
- **Breaking:** HTTP transport moved from `httpx` to `httpx2`. Requires `httpx2 2.0+`. Injected clients, raw `request(...)` responses, and `APIError.response` / `decode(...)` inputs are now `httpx2` types; rebuild injected `httpx.Client` / `AsyncClient` objects as `httpx2.Client` / `httpx2.AsyncClient` and update `except httpx.*` clauses. TLS verification now uses the OS trust store via `truststore` (`SSL_CERT_FILE`/`SSL_CERT_DIR` honored; `verify=` still explicit); network loggers are `httpx2` and `httpcore2.*`.
- Dev dependencies bumped to current versions (`pytest 9.2`, `pytest-asyncio 1.5`, `ruff 0.17`, `ty 1.5`). Ruff lint selection now uses `extend-select` (defaults plus the curated set); ty is strict by default (`all = "error"`) with the soundness rules it gained in 1.x active, `possibly-unresolved-reference` at warn, and `str | None` truthiness relaxed only in the codegen tooling and tests.

## [0.1.0] - 2026-09-14

Initial release. Requires Python 3.11+, pydantic 2.7+, and httpx 0.28.1+.

### Added

- Full Forgejo 16 API coverage from `spec/openapi.json` — one Actions operation is excluded because it needs the job token.
- Sync (`Forgejo`) and async (`AsyncForgejo`) clients over httpx with identical surfaces.
- Token, basic-auth, and one-time-password credentials, plus client-scoped impersonation (`client.sudo`, `client.sudo_as(...)`).
- Typed pydantic v2 models for every schema, re-exported from `pyfj` and `pyfj.models`.
- Resource namespaces, keyword-only arguments, lazy `Paginated[T]` lists, and typed exceptions.
- Multipart uploads, `str`/`bytes` responses, and the `client.request(...)` escape hatch.

[0.1.0]: https://github.com/erdemhalil/forgejo-python/releases/tag/v0.1.0
