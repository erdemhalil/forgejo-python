---
title: "Models"
description: "Every model, enum, and type alias generated from the Spec, alphabetically."
---

# Models

Every model, enum, and type alias generated from the Spec, alphabetically.

[A](#a) · [B](#b) · [C](#c) · [D](#d) · [E](#e) · [F](#f) · [G](#g) · [H](#h) · [I](#i) · [L](#l) · [M](#m) · [N](#n) · [O](#o) · [P](#p) · [Q](#q) · [R](#r) · [S](#s) · [T](#t) · [U](#u) · [V](#v) · [W](#w)

## A

- [`AccessToken`](access_token.md#pyfj._generated.models.access_token.AccessToken) — AccessToken represents an API access token.
- [`ActionArtifact`](action_artifact.md#pyfj._generated.models.action_artifact.ActionArtifact) — ActionArtifact represents an artifact of a workflow run
- [`ActionRun`](action_run.md#pyfj._generated.models.action_run.ActionRun) — ActionRun represents an action run
- [`ActionRunJob`](action_run_job.md#pyfj._generated.models.action_run_job.ActionRunJob) — ActionRunJob represents a job of a run
- [`ActionRunJobStep`](action_run_job_step.md#pyfj._generated.models.action_run_job_step.ActionRunJobStep) — ActionRunJobStep is a step in a workflow job's execution. The slice on ActionRunJob.Steps always includes
- [`ActionRunner`](action_runner.md#pyfj._generated.models.action_runner.ActionRunner) — ActionRunner represents a runner
- [`ActionRunnerStatus`](action_runner.md#pyfj._generated.models.action_runner.ActionRunnerStatus) — Status indicates whether this runner is offline, or active, for example.
- [`ActionTask`](action_task.md#pyfj._generated.models.action_task.ActionTask) — ActionTask represents a ActionTask
- [`ActionTaskResponse`](action_task_response.md#pyfj._generated.models.action_task_response.ActionTaskResponse) — ActionTaskResponse returns a ActionTask
- [`ActionVariable`](action_variable.md#pyfj._generated.models.action_variable.ActionVariable) — ActionVariable return value of the query API
- [`Activity`](activity.md#pyfj._generated.models.activity.Activity) — !!! abstract "Usage Documentation"
- [`ActivityOpType`](activity.md#pyfj._generated.models.activity.ActivityOpType) — the type of action
- [`ActivityPub`](activity_pub.md#pyfj._generated.models.activity_pub.ActivityPub) — ActivityPub type
- [`AddCollaboratorOption`](add_collaborator_option.md#pyfj._generated.models.add_collaborator_option.AddCollaboratorOption) — AddCollaboratorOption options when adding a user as a collaborator of a repository
- [`AddCollaboratorOptionPermission`](add_collaborator_option.md#pyfj._generated.models.add_collaborator_option.AddCollaboratorOptionPermission) — Enum where members are also (and must be) strings
- [`AddTimeOption`](add_time_option.md#pyfj._generated.models.add_time_option.AddTimeOption) — AddTimeOption options for adding time to an issue
- [`AnnotatedTag`](annotated_tag.md#pyfj._generated.models.annotated_tag.AnnotatedTag) — AnnotatedTag represents an annotated tag
- [`AnnotatedTagObject`](annotated_tag_object.md#pyfj._generated.models.annotated_tag_object.AnnotatedTagObject) — AnnotatedTagObject contains meta information of the tag object
- [`APIError`](api_error.md#pyfj._generated.models.api_error.APIError) — APIError is an api error with a message
- [`APIForbiddenError`](api_forbidden_error.md#pyfj._generated.models.api_forbidden_error.APIForbiddenError) — !!! abstract "Usage Documentation"
- [`APIInternalServerError`](api_internal_server_error.md#pyfj._generated.models.api_internal_server_error.APIInternalServerError) — !!! abstract "Usage Documentation"
- [`APIInvalidTopicsError`](api_invalid_topics_error.md#pyfj._generated.models.api_invalid_topics_error.APIInvalidTopicsError) — !!! abstract "Usage Documentation"
- [`APINotFound`](api_not_found.md#pyfj._generated.models.api_not_found.APINotFound) — !!! abstract "Usage Documentation"
- [`APIRepoArchivedError`](api_repo_archived_error.md#pyfj._generated.models.api_repo_archived_error.APIRepoArchivedError) — !!! abstract "Usage Documentation"
- [`APIUnauthorizedError`](api_unauthorized_error.md#pyfj._generated.models.api_unauthorized_error.APIUnauthorizedError) — !!! abstract "Usage Documentation"
- [`APIValidationError`](api_validation_error.md#pyfj._generated.models.api_validation_error.APIValidationError) — !!! abstract "Usage Documentation"
- [`APRemoteFollowOption`](ap_remote_follow_option.md#pyfj._generated.models.ap_remote_follow_option.APRemoteFollowOption) — !!! abstract "Usage Documentation"
- [`Attachment`](attachment.md#pyfj._generated.models.attachment.Attachment) — Attachment a generic attachment
- [`AttachmentType`](attachment.md#pyfj._generated.models.attachment.AttachmentType) — Enum where members are also (and must be) strings
## B

- [`BlockedUser`](blocked_user.md#pyfj._generated.models.blocked_user.BlockedUser) — BlockedUser represents a blocked user.
- [`Branch`](branch.md#pyfj._generated.models.branch.Branch) — Branch represents a repository branch
- [`BranchProtection`](branch_protection.md#pyfj._generated.models.branch_protection.BranchProtection) — BranchProtection represents a branch protection for a repository
## C

- [`ChangedFile`](changed_file.md#pyfj._generated.models.changed_file.ChangedFile) — ChangedFile store information about files affected by the pull request
- [`ChangeFileOperation`](change_file_operation.md#pyfj._generated.models.change_file_operation.ChangeFileOperation) — ChangeFileOperation for creating, updating or deleting a file
- [`ChangeFileOperationOperation`](change_file_operation.md#pyfj._generated.models.change_file_operation.ChangeFileOperationOperation) — indicates what to do with the file
- [`ChangeFilesOptions`](change_files_options.md#pyfj._generated.models.change_files_options.ChangeFilesOptions) — ChangeFilesOptions options for creating, updating or deleting multiple files Note: `author` and
- [`CombinedStatus`](combined_status.md#pyfj._generated.models.combined_status.CombinedStatus) — CombinedStatus holds the combined state of several statuses for a single commit
- [`Comment`](comment.md#pyfj._generated.models.comment.Comment) — Comment represents a comment on a commit or issue
- [`Commit`](commit.md#pyfj._generated.models.commit.Commit) — Commit contains information generated from a Git commit.
- [`CommitAffectedFiles`](commit_affected_files.md#pyfj._generated.models.commit_affected_files.CommitAffectedFiles) — CommitAffectedFiles store information about files affected by the commit
- [`CommitDateOptions`](commit_date_options.md#pyfj._generated.models.commit_date_options.CommitDateOptions) — CommitDateOptions store dates for GIT_AUTHOR_DATE and GIT_COMMITTER_DATE
- [`CommitMeta`](commit_meta.md#pyfj._generated.models.commit_meta.CommitMeta) — CommitMeta contains meta information of a commit in terms of API.
- [`CommitStats`](commit_stats.md#pyfj._generated.models.commit_stats.CommitStats) — CommitStats is statistics for a RepoCommit
- [`CommitStatus`](commit_status.md#pyfj._generated.models.commit_status.CommitStatus) — CommitStatus holds a single status of a single Commit
- [`CommitStatusState`](commit_status_state.md#pyfj._generated.models.commit_status_state.CommitStatusState) — Alias for `str`.
- [`CommitUser`](commit_user.md#pyfj._generated.models.commit_user.CommitUser) — CommitUser contains information of a user in the context of a commit.
- [`Compare`](compare.md#pyfj._generated.models.compare.Compare) — Compare represents a comparison between two commits.
- [`ContentsResponse`](contents_response.md#pyfj._generated.models.contents_response.ContentsResponse) — ContentsResponse contains information about a repo's entry's (dir, file, symlink, submodule) metadata and
- [`CreateAccessTokenOption`](create_access_token_option.md#pyfj._generated.models.create_access_token_option.CreateAccessTokenOption) — CreateAccessTokenOption options when create access token
- [`CreateBranchProtectionOption`](create_branch_protection_option.md#pyfj._generated.models.create_branch_protection_option.CreateBranchProtectionOption) — CreateBranchProtectionOption options for creating a branch protection
- [`CreateBranchRepoOption`](create_branch_repo_option.md#pyfj._generated.models.create_branch_repo_option.CreateBranchRepoOption) — CreateBranchRepoOption options when creating a branch in a repository
- [`CreateEmailOption`](create_email_option.md#pyfj._generated.models.create_email_option.CreateEmailOption) — CreateEmailOption options when creating email addresses
- [`CreateFileOptions`](create_file_options.md#pyfj._generated.models.create_file_options.CreateFileOptions) — CreateFileOptions options for creating files Note: `author` and `committer` are optional (if only one is
- [`CreateForkOption`](create_fork_option.md#pyfj._generated.models.create_fork_option.CreateForkOption) — CreateForkOption options for creating a fork
- [`CreateGPGKeyOption`](create_gpg_key_option.md#pyfj._generated.models.create_gpg_key_option.CreateGPGKeyOption) — CreateGPGKeyOption options create user GPG key
- [`CreateHookOption`](create_hook_option.md#pyfj._generated.models.create_hook_option.CreateHookOption) — CreateHookOption options when create a hook
- [`CreateHookOptionConfig`](create_hook_option_config.md#pyfj._generated.models.create_hook_option_config.CreateHookOptionConfig) — CreateHookOptionConfig has all config options in it required are "content_type" and "url" Required
- [`CreateHookOptionType`](create_hook_option.md#pyfj._generated.models.create_hook_option.CreateHookOptionType) — Enum where members are also (and must be) strings
- [`CreateIssueCommentOption`](create_issue_comment_option.md#pyfj._generated.models.create_issue_comment_option.CreateIssueCommentOption) — CreateIssueCommentOption options for creating a comment on an issue
- [`CreateIssueOption`](create_issue_option.md#pyfj._generated.models.create_issue_option.CreateIssueOption) — CreateIssueOption options to create one issue
- [`CreateKeyOption`](create_key_option.md#pyfj._generated.models.create_key_option.CreateKeyOption) — CreateKeyOption options when creating a key
- [`CreateLabelOption`](create_label_option.md#pyfj._generated.models.create_label_option.CreateLabelOption) — CreateLabelOption options for creating a label
- [`CreateMilestoneOption`](create_milestone_option.md#pyfj._generated.models.create_milestone_option.CreateMilestoneOption) — CreateMilestoneOption options for creating a milestone
- [`CreateMilestoneOptionState`](create_milestone_option.md#pyfj._generated.models.create_milestone_option.CreateMilestoneOptionState) — Enum where members are also (and must be) strings
- [`CreateOAuth2ApplicationOptions`](create_o_auth2_application_options.md#pyfj._generated.models.create_o_auth2_application_options.CreateOAuth2ApplicationOptions) — CreateOAuth2ApplicationOptions holds options to create an oauth2 application
- [`CreateOrgOption`](create_org_option.md#pyfj._generated.models.create_org_option.CreateOrgOption) — CreateOrgOption options for creating an organization
- [`CreateOrgOptionVisibility`](create_org_option.md#pyfj._generated.models.create_org_option.CreateOrgOptionVisibility) — possible values are `public` (default), `limited` or `private`
- [`CreateOrUpdateSecretOption`](create_or_update_secret_option.md#pyfj._generated.models.create_or_update_secret_option.CreateOrUpdateSecretOption) — CreateOrUpdateSecretOption defines the properties of the secret to create or update.
- [`CreatePullRequestOption`](create_pull_request_option.md#pyfj._generated.models.create_pull_request_option.CreatePullRequestOption) — CreatePullRequestOption options when creating a pull request
- [`CreatePullReviewComment`](create_pull_review_comment.md#pyfj._generated.models.create_pull_review_comment.CreatePullReviewComment) — CreatePullReviewComment represent a review comment for creation api
- [`CreatePullReviewCommentOptions`](create_pull_review_comment_options.md#pyfj._generated.models.create_pull_review_comment_options.CreatePullReviewCommentOptions) — CreatePullReviewComment represent a review comment for creation api
- [`CreatePullReviewOptions`](create_pull_review_options.md#pyfj._generated.models.create_pull_review_options.CreatePullReviewOptions) — CreatePullReviewOptions are options to create a pull review
- [`CreatePushMirrorOption`](create_push_mirror_option.md#pyfj._generated.models.create_push_mirror_option.CreatePushMirrorOption) — CreatePushMirrorOption represents need information to create a push mirror of a repository.
- [`CreateQuotaGroupOptions`](create_quota_group_options.md#pyfj._generated.models.create_quota_group_options.CreateQuotaGroupOptions) — CreateQutaGroupOptions represents the options for creating a quota group
- [`CreateQuotaRuleOptions`](create_quota_rule_options.md#pyfj._generated.models.create_quota_rule_options.CreateQuotaRuleOptions) — CreateQuotaRuleOptions represents the options for creating a quota rule
- [`CreateReleaseOption`](create_release_option.md#pyfj._generated.models.create_release_option.CreateReleaseOption) — CreateReleaseOption options when creating a release
- [`CreateRepoOption`](create_repo_option.md#pyfj._generated.models.create_repo_option.CreateRepoOption) — CreateRepoOption options when creating repository
- [`CreateRepoOptionObjectFormatName`](create_repo_option.md#pyfj._generated.models.create_repo_option.CreateRepoOptionObjectFormatName) — ObjectFormatName of the underlying git repository
- [`CreateRepoOptionTrustModel`](create_repo_option.md#pyfj._generated.models.create_repo_option.CreateRepoOptionTrustModel) — TrustModel of the repository
- [`CreateStatusOption`](create_status_option.md#pyfj._generated.models.create_status_option.CreateStatusOption) — CreateStatusOption holds the information needed to create a new CommitStatus for a Commit
- [`CreateTagOption`](create_tag_option.md#pyfj._generated.models.create_tag_option.CreateTagOption) — CreateTagOption options when creating a tag
- [`CreateTagProtectionOption`](create_tag_protection_option.md#pyfj._generated.models.create_tag_protection_option.CreateTagProtectionOption) — CreateTagProtectionOption options for creating a tag protection
- [`CreateTeamOption`](create_team_option.md#pyfj._generated.models.create_team_option.CreateTeamOption) — CreateTeamOption options for creating a team
- [`CreateTeamOptionPermission`](create_team_option.md#pyfj._generated.models.create_team_option.CreateTeamOptionPermission) — Enum where members are also (and must be) strings
- [`CreateUserOption`](create_user_option.md#pyfj._generated.models.create_user_option.CreateUserOption) — CreateUserOption create user options
- [`CreateVariableOption`](create_variable_option.md#pyfj._generated.models.create_variable_option.CreateVariableOption) — CreateVariableOption defines the properties of the variable to create.
- [`CreateWikiPageOptions`](create_wiki_page_options.md#pyfj._generated.models.create_wiki_page_options.CreateWikiPageOptions) — CreateWikiPageOptions form for creating wiki
- [`Cron`](cron.md#pyfj._generated.models.cron.Cron) — Cron represents a Cron task
## D

- [`DeleteEmailOption`](delete_email_option.md#pyfj._generated.models.delete_email_option.DeleteEmailOption) — DeleteEmailOption options when deleting email addresses
- [`DeleteFileOptions`](delete_file_options.md#pyfj._generated.models.delete_file_options.DeleteFileOptions) — DeleteFileOptions options for deleting files (used for other File structs below) Note: `author` and
- [`DeleteLabelsOption`](delete_labels_option.md#pyfj._generated.models.delete_labels_option.DeleteLabelsOption) — DeleteLabelOption options for deleting a label
- [`DeployKey`](deploy_key.md#pyfj._generated.models.deploy_key.DeployKey) — DeployKey a deploy key
- [`DismissPullReviewOptions`](dismiss_pull_review_options.md#pyfj._generated.models.dismiss_pull_review_options.DismissPullReviewOptions) — DismissPullReviewOptions are options to dismiss a pull review
- [`DispatchWorkflowOption`](dispatch_workflow_option.md#pyfj._generated.models.dispatch_workflow_option.DispatchWorkflowOption) — DispatchWorkflowOption options when dispatching a workflow
- [`DispatchWorkflowRun`](dispatch_workflow_run.md#pyfj._generated.models.dispatch_workflow_run.DispatchWorkflowRun) — DispatchWorkflowRun represents a workflow run
- [`Duration`](duration.md#pyfj._generated.models.duration.Duration) — Alias for `int`.
## E

- [`EditAttachmentOptions`](edit_attachment_options.md#pyfj._generated.models.edit_attachment_options.EditAttachmentOptions) — EditAttachmentOptions options for editing attachments
- [`EditBranchProtectionOption`](edit_branch_protection_option.md#pyfj._generated.models.edit_branch_protection_option.EditBranchProtectionOption) — EditBranchProtectionOption options for editing a branch protection
- [`EditDeadlineOption`](edit_deadline_option.md#pyfj._generated.models.edit_deadline_option.EditDeadlineOption) — EditDeadlineOption options for creating a deadline
- [`EditGitHookOption`](edit_git_hook_option.md#pyfj._generated.models.edit_git_hook_option.EditGitHookOption) — EditGitHookOption options when modifying one Git hook
- [`EditHookOption`](edit_hook_option.md#pyfj._generated.models.edit_hook_option.EditHookOption) — EditHookOption options when modify one hook
- [`EditIssueCommentOption`](edit_issue_comment_option.md#pyfj._generated.models.edit_issue_comment_option.EditIssueCommentOption) — EditIssueCommentOption options for editing a comment
- [`EditIssueOption`](edit_issue_option.md#pyfj._generated.models.edit_issue_option.EditIssueOption) — EditIssueOption options for editing an issue
- [`EditLabelOption`](edit_label_option.md#pyfj._generated.models.edit_label_option.EditLabelOption) — EditLabelOption options for editing a label
- [`EditMilestoneOption`](edit_milestone_option.md#pyfj._generated.models.edit_milestone_option.EditMilestoneOption) — EditMilestoneOption options for editing a milestone
- [`EditOrgOption`](edit_org_option.md#pyfj._generated.models.edit_org_option.EditOrgOption) — EditOrgOption options for editing an organization
- [`EditOrgOptionVisibility`](edit_org_option.md#pyfj._generated.models.edit_org_option.EditOrgOptionVisibility) — possible values are `public`, `limited` or `private`
- [`EditPullRequestOption`](edit_pull_request_option.md#pyfj._generated.models.edit_pull_request_option.EditPullRequestOption) — EditPullRequestOption options when modify pull request
- [`EditQuotaRuleOptions`](edit_quota_rule_options.md#pyfj._generated.models.edit_quota_rule_options.EditQuotaRuleOptions) — EditQuotaRuleOptions represents the options for editing a quota rule
- [`EditReactionOption`](edit_reaction_option.md#pyfj._generated.models.edit_reaction_option.EditReactionOption) — EditReactionOption contain the reaction type
- [`EditReleaseOption`](edit_release_option.md#pyfj._generated.models.edit_release_option.EditReleaseOption) — EditReleaseOption options when editing a release
- [`EditRepoOption`](edit_repo_option.md#pyfj._generated.models.edit_repo_option.EditRepoOption) — EditRepoOption options when editing a repository's properties
- [`EditTagProtectionOption`](edit_tag_protection_option.md#pyfj._generated.models.edit_tag_protection_option.EditTagProtectionOption) — EditTagProtectionOption options for editing a tag protection
- [`EditTeamOption`](edit_team_option.md#pyfj._generated.models.edit_team_option.EditTeamOption) — EditTeamOption options for editing a team
- [`EditTeamOptionPermission`](edit_team_option.md#pyfj._generated.models.edit_team_option.EditTeamOptionPermission) — Enum where members are also (and must be) strings
- [`EditUserOption`](edit_user_option.md#pyfj._generated.models.edit_user_option.EditUserOption) — EditUserOption edit user options
- [`Email`](email.md#pyfj._generated.models.email.Email) — Email an email address belonging to a user
- [`ExternalTracker`](external_tracker.md#pyfj._generated.models.external_tracker.ExternalTracker) — ExternalTracker represents settings for external tracker
- [`ExternalWiki`](external_wiki.md#pyfj._generated.models.external_wiki.ExternalWiki) — ExternalWiki represents setting for external wiki
## F

- [`FileCommitResponse`](file_commit_response.md#pyfj._generated.models.file_commit_response.FileCommitResponse) — FileCommitResponse contains information generated from a Git commit for a repo's file.
- [`FileDeleteResponse`](file_delete_response.md#pyfj._generated.models.file_delete_response.FileDeleteResponse) — FileDeleteResponse contains information about a repo's file that was deleted
- [`FileLinksResponse`](file_links_response.md#pyfj._generated.models.file_links_response.FileLinksResponse) — FileLinksResponse contains the links for a repo's file
- [`FileResponse`](file_response.md#pyfj._generated.models.file_response.FileResponse) — FileResponse contains information about a repo's file
- [`FilesResponse`](files_response.md#pyfj._generated.models.files_response.FilesResponse) — FilesResponse contains information about multiple files from a repo
- [`ForgeLike`](forge_like.md#pyfj._generated.models.forge_like.ForgeLike) — ForgeLike activity data type
- [`ForgeOutbox`](forge_outbox.md#pyfj._generated.models.forge_outbox.ForgeOutbox) — ActivityStream OrderedCollection of activities
## G

- [`GeneralAPISettings`](general_api_settings.md#pyfj._generated.models.general_api_settings.GeneralAPISettings) — GeneralAPISettings contains global api settings exposed by it
- [`GeneralAttachmentSettings`](general_attachment_settings.md#pyfj._generated.models.general_attachment_settings.GeneralAttachmentSettings) — GeneralAttachmentSettings contains global Attachment settings exposed by API
- [`GeneralRepoSettings`](general_repo_settings.md#pyfj._generated.models.general_repo_settings.GeneralRepoSettings) — GeneralRepoSettings contains global repository settings exposed by API
- [`GeneralUISettings`](general_ui_settings.md#pyfj._generated.models.general_ui_settings.GeneralUISettings) — GeneralUISettings contains global ui settings exposed by API
- [`GenerateRepoOption`](generate_repo_option.md#pyfj._generated.models.generate_repo_option.GenerateRepoOption) — GenerateRepoOption options when creating repository using a template
- [`GitBlob`](git_blob.md#pyfj._generated.models.git_blob.GitBlob) — GitBlob represents a git blob
- [`GitEntry`](git_entry.md#pyfj._generated.models.git_entry.GitEntry) — GitEntry represents a git tree
- [`GitHook`](git_hook.md#pyfj._generated.models.git_hook.GitHook) — GitHook represents a Git repository hook
- [`GitignoreTemplateInfo`](gitignore_template_info.md#pyfj._generated.models.gitignore_template_info.GitignoreTemplateInfo) — GitignoreTemplateInfo name and text of a gitignore template
- [`GitObject`](git_object.md#pyfj._generated.models.git_object.GitObject) — GitObject represents a Git object.
- [`GitTreeResponse`](git_tree_response.md#pyfj._generated.models.git_tree_response.GitTreeResponse) — GitTreeResponse returns a git tree
- [`GPGKey`](gpg_key.md#pyfj._generated.models.gpg_key.GPGKey) — GPGKey a user GPG key to sign commit and tag in repository
- [`GPGKeyEmail`](gpg_key_email.md#pyfj._generated.models.gpg_key_email.GPGKeyEmail) — GPGKeyEmail an email attached to a GPGKey
## H

- [`Hook`](hook.md#pyfj._generated.models.hook.Hook) — Hook a hook is a web hook when one repository changed
## I

- [`Identity`](identity.md#pyfj._generated.models.identity.Identity) — Identity for a person's identity like an author or committer
- [`InternalTracker`](internal_tracker.md#pyfj._generated.models.internal_tracker.InternalTracker) — InternalTracker represents settings for internal tracker
- [`Issue`](issue.md#pyfj._generated.models.issue.Issue) — Issue represents an issue in a repository
- [`IssueConfig`](issue_config.md#pyfj._generated.models.issue_config.IssueConfig) — !!! abstract "Usage Documentation"
- [`IssueConfigContactLink`](issue_config_contact_link.md#pyfj._generated.models.issue_config_contact_link.IssueConfigContactLink) — !!! abstract "Usage Documentation"
- [`IssueConfigValidation`](issue_config_validation.md#pyfj._generated.models.issue_config_validation.IssueConfigValidation) — !!! abstract "Usage Documentation"
- [`IssueDeadline`](issue_deadline.md#pyfj._generated.models.issue_deadline.IssueDeadline) — IssueDeadline represents an issue deadline
- [`IssueFormField`](issue_form_field.md#pyfj._generated.models.issue_form_field.IssueFormField) — IssueFormField represents a form field
- [`IssueFormFieldType`](issue_form_field_type.md#pyfj._generated.models.issue_form_field_type.IssueFormFieldType) — Alias for `str`.
- [`IssueFormFieldVisible`](issue_form_field_visible.md#pyfj._generated.models.issue_form_field_visible.IssueFormFieldVisible) — Alias for `str`.
- [`IssueLabelsOption`](issue_labels_option.md#pyfj._generated.models.issue_labels_option.IssueLabelsOption) — IssueLabelsOption a collection of labels
- [`IssueLockOption`](issue_lock_option.md#pyfj._generated.models.issue_lock_option.IssueLockOption) — !!! abstract "Usage Documentation"
- [`IssueMeta`](issue_meta.md#pyfj._generated.models.issue_meta.IssueMeta) — IssueMeta basic issue information
- [`IssueTemplate`](issue_template.md#pyfj._generated.models.issue_template.IssueTemplate) — IssueTemplate represents an issue template for a repository
- [`IssueTemplateLabels`](issue_template_labels.md#pyfj._generated.models.issue_template_labels.IssueTemplateLabels) — Type alias for `list[str]`.
## L

- [`Label`](label.md#pyfj._generated.models.label.Label) — Label a label to an issue or a pr
- [`LabelTemplate`](label_template.md#pyfj._generated.models.label_template.LabelTemplate) — LabelTemplate info of a Label template
- [`LicensesTemplateListEntry`](licenses_template_list_entry.md#pyfj._generated.models.licenses_template_list_entry.LicensesTemplateListEntry) — LicensesListEntry is used for the API
- [`LicenseTemplateInfo`](license_template_info.md#pyfj._generated.models.license_template_info.LicenseTemplateInfo) — LicensesInfo contains information about a License
- [`ListActionRunResponse`](list_action_run_response.md#pyfj._generated.models.list_action_run_response.ListActionRunResponse) — ListActionRunResponse return a list of ActionRun
## M

- [`MarkdownOption`](markdown_option.md#pyfj._generated.models.markdown_option.MarkdownOption) — MarkdownOption markdown options
- [`MarkupOption`](markup_option.md#pyfj._generated.models.markup_option.MarkupOption) — MarkupOption markup options
- [`MergePullRequestOption`](merge_pull_request_option.md#pyfj._generated.models.merge_pull_request_option.MergePullRequestOption) — MergePullRequestForm form for merging Pull Request
- [`MergePullRequestOptionDo`](merge_pull_request_option.md#pyfj._generated.models.merge_pull_request_option.MergePullRequestOptionDo) — Enum where members are also (and must be) strings
- [`MigrateRepoOptions`](migrate_repo_options.md#pyfj._generated.models.migrate_repo_options.MigrateRepoOptions) — MigrateRepoOptions options for migrating repository's this is used to interact with api v1
- [`MigrateRepoOptionsService`](migrate_repo_options.md#pyfj._generated.models.migrate_repo_options.MigrateRepoOptionsService) — Enum where members are also (and must be) strings
- [`Milestone`](milestone.md#pyfj._generated.models.milestone.Milestone) — Milestone milestone is a collection of issues on one repository
## N

- [`NewIssuePinsAllowed`](new_issue_pins_allowed.md#pyfj._generated.models.new_issue_pins_allowed.NewIssuePinsAllowed) — NewIssuePinsAllowed represents an API response that says if new Issue Pins are allowed
- [`NodeInfo`](node_info.md#pyfj._generated.models.node_info.NodeInfo) — NodeInfo contains standardized way of exposing metadata about a server running one of the distributed
- [`NodeInfoServices`](node_info_services.md#pyfj._generated.models.node_info_services.NodeInfoServices) — NodeInfoServices contains the third party sites this server can connect to via their application API
- [`NodeInfoSoftware`](node_info_software.md#pyfj._generated.models.node_info_software.NodeInfoSoftware) — NodeInfoSoftware contains Metadata about server software in use
- [`NodeInfoUsage`](node_info_usage.md#pyfj._generated.models.node_info_usage.NodeInfoUsage) — NodeInfoUsage contains usage statistics for this server
- [`NodeInfoUsageUsers`](node_info_usage_users.md#pyfj._generated.models.node_info_usage_users.NodeInfoUsageUsers) — NodeInfoUsageUsers contains statistics about the users of this server
- [`Note`](note.md#pyfj._generated.models.note.Note) — Note contains information related to a git note
- [`NoteOptions`](note_options.md#pyfj._generated.models.note_options.NoteOptions) — !!! abstract "Usage Documentation"
- [`NotificationCount`](notification_count.md#pyfj._generated.models.notification_count.NotificationCount) — NotificationCount number of unread notifications
- [`NotificationSubject`](notification_subject.md#pyfj._generated.models.notification_subject.NotificationSubject) — NotificationSubject contains the notification subject (Issue/Pull/Commit)
- [`NotificationThread`](notification_thread.md#pyfj._generated.models.notification_thread.NotificationThread) — NotificationThread expose Notification on API
- [`NotifySubjectType`](notify_subject_type.md#pyfj._generated.models.notify_subject_type.NotifySubjectType) — Alias for `str`.
## O

- [`OAuth2Application`](o_auth2_application.md#pyfj._generated.models.o_auth2_application.OAuth2Application) — OAuth2Application represents an OAuth2 application.
- [`Organization`](organization.md#pyfj._generated.models.organization.Organization) — Organization represents an organization
- [`OrganizationPermissions`](organization_permissions.md#pyfj._generated.models.organization_permissions.OrganizationPermissions) — OrganizationPermissions list different users permissions on an organization
## P

- [`Package`](package.md#pyfj._generated.models.package.Package) — Package represents a package
- [`PackageFile`](package_file.md#pyfj._generated.models.package_file.PackageFile) — PackageFile represents a package file
- [`PayloadCommit`](payload_commit.md#pyfj._generated.models.payload_commit.PayloadCommit) — PayloadCommit represents a commit
- [`PayloadCommitVerification`](payload_commit_verification.md#pyfj._generated.models.payload_commit_verification.PayloadCommitVerification) — PayloadCommitVerification represents the GPG verification of a commit
- [`PayloadUser`](payload_user.md#pyfj._generated.models.payload_user.PayloadUser) — PayloadUser represents the author or committer of a commit
- [`Permission`](permission.md#pyfj._generated.models.permission.Permission) — Permission represents a set of permissions
- [`PRBranchInfo`](pr_branch_info.md#pyfj._generated.models.pr_branch_info.PRBranchInfo) — PRBranchInfo information about a branch
- [`PublicKey`](public_key.md#pyfj._generated.models.public_key.PublicKey) — PublicKey publickey is a user key to push code to repository
- [`PullRequest`](pull_request.md#pyfj._generated.models.pull_request.PullRequest) — PullRequest represents a pull request
- [`PullRequestMeta`](pull_request_meta.md#pyfj._generated.models.pull_request_meta.PullRequestMeta) — PullRequestMeta PR info if an issue is a PR
- [`PullReview`](pull_review.md#pyfj._generated.models.pull_review.PullReview) — PullReview represents a pull request review
- [`PullReviewComment`](pull_review_comment.md#pyfj._generated.models.pull_review_comment.PullReviewComment) — PullReviewComment represents a comment on a pull request review
- [`PullReviewRequestOptions`](pull_review_request_options.md#pyfj._generated.models.pull_review_request_options.PullReviewRequestOptions) — PullReviewRequestOptions are options to add or remove pull review requests
- [`PushMirror`](push_mirror.md#pyfj._generated.models.push_mirror.PushMirror) — PushMirror represents information of a push mirror
## Q

- [`QuotaGroup`](quota_group.md#pyfj._generated.models.quota_group.QuotaGroup) — QuotaGroup represents a quota group
- [`QuotaGroupList`](quota_group_list.md#pyfj._generated.models.quota_group_list.QuotaGroupList) — Type alias for `list[pyfj._generated.models.quota_group.QuotaGroup]`.
- [`QuotaInfo`](quota_info.md#pyfj._generated.models.quota_info.QuotaInfo) — QuotaInfo represents information about a user's quota
- [`QuotaRuleInfo`](quota_rule_info.md#pyfj._generated.models.quota_rule_info.QuotaRuleInfo) — QuotaRuleInfo contains information about a quota rule
- [`QuotaUsed`](quota_used.md#pyfj._generated.models.quota_used.QuotaUsed) — QuotaUsed represents the quota usage of a user
- [`QuotaUsedArtifact`](quota_used_artifact.md#pyfj._generated.models.quota_used_artifact.QuotaUsedArtifact) — QuotaUsedArtifact represents an artifact counting towards a user's quota
- [`QuotaUsedArtifactList`](quota_used_artifact_list.md#pyfj._generated.models.quota_used_artifact_list.QuotaUsedArtifactList) — Type alias for `list[pyfj._generated.models.quota_used_artifact.QuotaUsedArtifact]`.
- [`QuotaUsedAttachment`](quota_used_attachment.md#pyfj._generated.models.quota_used_attachment.QuotaUsedAttachment) — QuotaUsedAttachment represents an attachment counting towards a user's quota
- [`QuotaUsedAttachmentContainedIn`](quota_used_attachment.md#pyfj._generated.models.quota_used_attachment.QuotaUsedAttachmentContainedIn) — Context for the attachment: URLs to the containing object
- [`QuotaUsedAttachmentList`](quota_used_attachment_list.md#pyfj._generated.models.quota_used_attachment_list.QuotaUsedAttachmentList) — Type alias for `list[pyfj._generated.models.quota_used_attachment.QuotaUsedAttachment]`.
- [`QuotaUsedPackage`](quota_used_package.md#pyfj._generated.models.quota_used_package.QuotaUsedPackage) — QuotaUsedPackage represents a package counting towards a user's quota
- [`QuotaUsedPackageList`](quota_used_package_list.md#pyfj._generated.models.quota_used_package_list.QuotaUsedPackageList) — Type alias for `list[pyfj._generated.models.quota_used_package.QuotaUsedPackage]`.
- [`QuotaUsedSize`](quota_used_size.md#pyfj._generated.models.quota_used_size.QuotaUsedSize) — QuotaUsedSize represents the size-based quota usage of a user
- [`QuotaUsedSizeAssets`](quota_used_size_assets.md#pyfj._generated.models.quota_used_size_assets.QuotaUsedSizeAssets) — QuotaUsedSizeAssets represents the size-based asset usage of a user
- [`QuotaUsedSizeAssetsAttachments`](quota_used_size_assets_attachments.md#pyfj._generated.models.quota_used_size_assets_attachments.QuotaUsedSizeAssetsAttachments) — QuotaUsedSizeAssetsAttachments represents the size-based attachment quota usage of a user
- [`QuotaUsedSizeAssetsPackages`](quota_used_size_assets_packages.md#pyfj._generated.models.quota_used_size_assets_packages.QuotaUsedSizeAssetsPackages) — QuotaUsedSizeAssetsPackages represents the size-based package quota usage of a user
- [`QuotaUsedSizeGit`](quota_used_size_git.md#pyfj._generated.models.quota_used_size_git.QuotaUsedSizeGit) — QuotaUsedSizeGit represents the size-based git (lfs) quota usage of a user
- [`QuotaUsedSizeRepos`](quota_used_size_repos.md#pyfj._generated.models.quota_used_size_repos.QuotaUsedSizeRepos) — QuotaUsedSizeRepos represents the size-based repository quota usage of a user
## R

- [`Reaction`](reaction.md#pyfj._generated.models.reaction.Reaction) — Reaction contain one reaction
- [`Reference`](reference.md#pyfj._generated.models.reference.Reference) — Reference represents a Git reference.
- [`RegisterRunnerOptions`](register_runner_options.md#pyfj._generated.models.register_runner_options.RegisterRunnerOptions) — RegisterRunnerOptions declares the accepted options for registering runners.
- [`RegisterRunnerResponse`](register_runner_response.md#pyfj._generated.models.register_runner_response.RegisterRunnerResponse) — RegisterRunnerResponse contains the details of the just registered runner.
- [`RegistrationToken`](registration_token.md#pyfj._generated.models.registration_token.RegistrationToken) — RegistrationToken is a string used to register a runner with a server
- [`Release`](release.md#pyfj._generated.models.release.Release) — Release represents a repository release
- [`RenameOrgOption`](rename_org_option.md#pyfj._generated.models.rename_org_option.RenameOrgOption) — RenameOrgOption options when renaming an organization
- [`RenameUserOption`](rename_user_option.md#pyfj._generated.models.rename_user_option.RenameUserOption) — RenameUserOption options when renaming a user
- [`ReplaceFlagsOption`](replace_flags_option.md#pyfj._generated.models.replace_flags_option.ReplaceFlagsOption) — ReplaceFlagsOption options when replacing the flags of a repository
- [`RepoCollaboratorPermission`](repo_collaborator_permission.md#pyfj._generated.models.repo_collaborator_permission.RepoCollaboratorPermission) — RepoCollaboratorPermission to get repository permission for a collaborator
- [`RepoCommit`](repo_commit.md#pyfj._generated.models.repo_commit.RepoCommit) — RepoCommit contains information of a commit in the context of a repository.
- [`Repository`](repository.md#pyfj._generated.models.repository.Repository) — Repository represents a repository
- [`RepositoryMeta`](repository_meta.md#pyfj._generated.models.repository_meta.RepositoryMeta) — RepositoryMeta basic repository information
- [`RepositoryObjectFormatName`](repository.md#pyfj._generated.models.repository.RepositoryObjectFormatName) — ObjectFormatName of the underlying git repository
- [`RepoTargetOption`](repo_target_option.md#pyfj._generated.models.repo_target_option.RepoTargetOption) — !!! abstract "Usage Documentation"
- [`RepoTopicOptions`](repo_topic_options.md#pyfj._generated.models.repo_topic_options.RepoTopicOptions) — RepoTopicOptions a collection of repo topic names
- [`RepoTransfer`](repo_transfer.md#pyfj._generated.models.repo_transfer.RepoTransfer) — RepoTransfer represents a pending repo transfer
- [`ReviewStateType`](review_state_type.md#pyfj._generated.models.review_state_type.ReviewStateType) — Alias for `str`.
## S

- [`SearchResults`](search_results.md#pyfj._generated.models.search_results.SearchResults) — SearchResults results of a successful search
- [`Secret`](secret.md#pyfj._generated.models.secret.Secret) — Secret represents a secret
- [`ServerVersion`](server_version.md#pyfj._generated.models.server_version.ServerVersion) — ServerVersion wraps the version of the server
- [`SetUserQuotaGroupsOptions`](set_user_quota_groups_options.md#pyfj._generated.models.set_user_quota_groups_options.SetUserQuotaGroupsOptions) — SetUserQuotaGroupsOptions represents the quota groups of a user
- [`StateType`](state_type.md#pyfj._generated.models.state_type.StateType) — Alias for `str`.
- [`StopWatch`](stop_watch.md#pyfj._generated.models.stop_watch.StopWatch) — StopWatch represent a running stopwatch
- [`SubmitPullReviewOptions`](submit_pull_review_options.md#pyfj._generated.models.submit_pull_review_options.SubmitPullReviewOptions) — SubmitPullReviewOptions are options to submit a pending pull review
- [`SyncForkInfo`](sync_fork_info.md#pyfj._generated.models.sync_fork_info.SyncForkInfo) — SyncForkInfo information about syncing a fork
## T

- [`Tag`](tag.md#pyfj._generated.models.tag.Tag) — Tag represents a repository tag
- [`TagArchiveDownloadCount`](tag_archive_download_count.md#pyfj._generated.models.tag_archive_download_count.TagArchiveDownloadCount) — TagArchiveDownloadCount counts how many times a archive was downloaded
- [`TagProtection`](tag_protection.md#pyfj._generated.models.tag_protection.TagProtection) — TagProtection represents a tag protection
- [`Team`](team.md#pyfj._generated.models.team.Team) — Team represents a team in an organization
- [`TeamPermission`](team.md#pyfj._generated.models.team.TeamPermission) — Enum where members are also (and must be) strings
- [`TeamSearchResults`](team_search_results.md#pyfj._generated.models.team_search_results.TeamSearchResults) — TeamSearchResults
- [`TimelineComment`](timeline_comment.md#pyfj._generated.models.timeline_comment.TimelineComment) — TimelineComment represents a timeline comment (comment of any type) on a commit or issue
- [`TimeStamp`](time_stamp.md#pyfj._generated.models.time_stamp.TimeStamp) — Alias for `int`.
- [`TopicName`](topic_name.md#pyfj._generated.models.topic_name.TopicName) — TopicName a list of repo topic names
- [`TopicResponse`](topic_response.md#pyfj._generated.models.topic_response.TopicResponse) — TopicResponse for returning topics
- [`TopicSearchResults`](topic_search_results.md#pyfj._generated.models.topic_search_results.TopicSearchResults) — TopicSearchResults
- [`TrackedTime`](tracked_time.md#pyfj._generated.models.tracked_time.TrackedTime) — TrackedTime worked time for an issue / pr
- [`TransferRepoOption`](transfer_repo_option.md#pyfj._generated.models.transfer_repo_option.TransferRepoOption) — TransferRepoOption options when transfer a repository's ownership
## U

- [`UpdateBranchRepoOption`](update_branch_repo_option.md#pyfj._generated.models.update_branch_repo_option.UpdateBranchRepoOption) — UpdateBranchRepoOption options when updating a branch in a repository
- [`UpdateFileOptions`](update_file_options.md#pyfj._generated.models.update_file_options.UpdateFileOptions) — UpdateFileOptions options for updating files Note: `author` and `committer` are optional (if only one is
- [`UpdateRepoAvatarOption`](update_repo_avatar_option.md#pyfj._generated.models.update_repo_avatar_option.UpdateRepoAvatarOption) — UpdateRepoAvatarUserOption options when updating the repo avatar
- [`UpdateUserAvatarOption`](update_user_avatar_option.md#pyfj._generated.models.update_user_avatar_option.UpdateUserAvatarOption) — UpdateUserAvatarUserOption options when updating the user avatar
- [`UpdateVariableOption`](update_variable_option.md#pyfj._generated.models.update_variable_option.UpdateVariableOption) — UpdateVariableOption defines the properties of the variable to update.
- [`User`](user.md#pyfj._generated.models.user.User) — User represents a user
- [`UserHeatmapData`](user_heatmap_data.md#pyfj._generated.models.user_heatmap_data.UserHeatmapData) — UserHeatmapData represents the data needed to create a heatmap
- [`UserSearchResults`](user_search_results.md#pyfj._generated.models.user_search_results.UserSearchResults) — UserSearchResults
- [`UserSettings`](user_settings.md#pyfj._generated.models.user_settings.UserSettings) — UserSettings represents user settings
- [`UserSettingsOptions`](user_settings_options.md#pyfj._generated.models.user_settings_options.UserSettingsOptions) — UserSettingsOptions represents options to change user settings
## V

- [`VerifyGPGKeyOption`](verify_gpg_key_option.md#pyfj._generated.models.verify_gpg_key_option.VerifyGPGKeyOption) — VerifyGPGKeyOption options verifies user GPG key
## W

- [`WatchInfo`](watch_info.md#pyfj._generated.models.watch_info.WatchInfo) — WatchInfo represents an API watch status of one repository
- [`WikiCommit`](wiki_commit.md#pyfj._generated.models.wiki_commit.WikiCommit) — WikiCommit page commit/revision
- [`WikiCommitList`](wiki_commit_list.md#pyfj._generated.models.wiki_commit_list.WikiCommitList) — WikiCommitList commit/revision list
- [`WikiPage`](wiki_page.md#pyfj._generated.models.wiki_page.WikiPage) — WikiPage a wiki page
- [`WikiPageMetaData`](wiki_page_meta_data.md#pyfj._generated.models.wiki_page_meta_data.WikiPageMetaData) — WikiPageMetaData wiki page meta information
