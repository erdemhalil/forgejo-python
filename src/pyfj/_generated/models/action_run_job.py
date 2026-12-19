"""Generated from spec/openapi.json (ActionRunJob). Do not edit by hand."""

from __future__ import annotations

from pydantic import BaseModel, ConfigDict, Field

from pyfj._generated.models.action_run_job_step import ActionRunJobStep


class ActionRunJob(BaseModel):
    """ActionRunJob represents a job of a run"""

    model_config = ConfigDict(extra="allow", populate_by_name=True)

    attempt: int | None = Field(
        default=None, description="How many times the job has been attempted including the current attempt."
    )
    handle: str | None = Field(
        default=None, description="Opaque identifier that uniquely identifies a single attempt of a job."
    )
    html_url: str | None = Field(
        default=None, description="HTMLURL is the URL where a user can view the job using their browser."
    )
    id: int | None = Field(default=None, description="Identifier of this job.")
    name: str | None = Field(default=None, description="the action run job name")
    needs: list[str] | None = Field(default=None, description="the action run job needed ids")
    owner_id: int | None = Field(default=None, description="the owner id")
    repo_id: int | None = Field(default=None, description="the repository id")
    run_id: int | None = Field(default=None, description="Identifier of the workflow run this job belongs to.")
    runs_on: list[str] | None = Field(default=None, description="the action run job labels to run on")
    status: str | None = Field(default=None, description="the action run job status")
    steps: list[ActionRunJobStep] | None = Field(
        default=None,
        description=(
            'the steps that make up this workflow job\'s execution, including the "Set up job" entry (number=0) '
            'and "Complete job" tail. Only populated by endpoints that return a single job (e.g. GET '
            "/repos/{owner}/{repo}/actions/jobs/{job_id})."
        ),
    )
    task_id: int | None = Field(default=None, description="the action run job latest task id")
