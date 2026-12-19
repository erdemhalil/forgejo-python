"""Generated from spec/openapi.json (ActionRunJobStep). Do not edit by hand."""

from __future__ import annotations

from datetime import datetime

from pydantic import BaseModel, ConfigDict, Field


class ActionRunJobStep(BaseModel):
    """ActionRunJobStep is a step in a workflow job's execution. The slice on ActionRunJob.Steps always includes
    a "Set up job" entry at number=0 and a "Complete job" entry as the last element; the entries in between
    are the workflow's real steps in declaration order. The Number field is the value accepted by the job-logs
    endpoint's `?step=` filter.
    """

    model_config = ConfigDict(extra="allow", populate_by_name=True)

    name: str | None = Field(
        default=None,
        description=(
            'step name (workflow YAML `name:` for real steps; "Set up job" and "Complete job" for the head and '
            "tail respectively)"
        ),
    )
    number: int | None = Field(
        default=None,
        description=(
            'position in the job\'s step list. 0 is the "Set up job" entry; the last index is the "Complete job" '
            "entry; real steps are numbered 1..N in declaration order."
        ),
    )
    started: datetime | None = Field(default=None, description="when the step started")
    status: str | None = Field(
        default=None, description="step status (success, failure, running, waiting, skipped, cancelled, ...)"
    )
    stopped: datetime | None = Field(default=None, description="when the step stopped")
