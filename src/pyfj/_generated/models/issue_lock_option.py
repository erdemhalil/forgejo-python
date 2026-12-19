"""Generated from spec/openapi.json (IssueLockOption). Do not edit by hand."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict


class IssueLockOption(BaseModel):
    model_config = ConfigDict(extra="allow", populate_by_name=True)

    reason: str | None = None
