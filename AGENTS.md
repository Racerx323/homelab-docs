# homelab-docs instructions

Use [development tooling](docs/development-tool-stack.md) for local index
maintenance. Run the browser-backed Mermaid validator and hooks containing
it outside the filesystem sandbox on the first attempt.

## Validation and scope

Use the [repository hooks](.pre-commit-config.yaml) and
[validation workflow](.github/workflows/validation.yml) for required checks.
Add focused checks for changed behavior, regressions and safety boundaries.
Cover relevant error paths. Report pre-existing failures separately and
keep unrelated fixes out of scope. Preserve supported compatibility unless
a change is approved. Update affected documentation.

Keep workflow permissions minimal and secrets outside tracked files.
Review dependency changes and workflow failures. Local validation grants
no deployment or external review authority.

## PR instructions

- **Title format**: [&lt;project_name&gt;] &lt;Title&gt;
- **Description**: Provide a clear and concise description of the changes made in the PR.
- **Related Issues**: Link any related issues or pull requests.
- **Checklist**:
  - [ ] Code is well-tested
  - [ ] Documentation has been updated
  - [ ] Changes have been reviewed by at least one other person


## CodeRabbit reviews

Obtain explicit authorization for the review scope before sending content
to CodeRabbit. Network permission alone does not authorize disclosure.
CodeRabbit requires external network access. Run all `coderabbit review` commands with network escalation (`sandbox_permissions: "require_escalated"`). Request the reusable approval prefix `["coderabbit", "review"]`.

Do not wait for a sandboxed review to time out. If it stalls while connecting, rerun it immediately with network escalation.

## vexp - Context-Aware AI Coding <!-- vexp v3.3.0 -->

### Context strategy: call run_pipeline ONCE at task start
If the task already names the files/symbols to touch, SKIP vexp. Otherwise one
`run_pipeline({ "task": "..." })` returns ranked pivot files with line ranges and
blast radius. Do NOT open files one by one to find your way around - every extra
tool call costs a turn. Call it again ONLY when the task moves to a new area.
`get_skeleton` for files to understand, not edit. `verify_done` before calling a
multi-file task complete, then RUN the tests it names.

### Query shape (do this)
Anchor the task on real identifiers (ClassName, functionName) or file paths:
`run_pipeline({ "task": "fix JWT expiry in AuthService.validateToken" })`

vexp runs entirely on this machine, index in `.vexp/`;
`run_pipeline` transmits nothing to any external service.
On `status: "degraded"` or 0 pivots the index is still building - use your own tools.
For literal string sweeps use your native search - do NOT route text sweeps through vexp.
Repo SOURCE only: logs, dist/, node_modules/ and files outside the repo are NOT indexed.
<!-- /vexp -->