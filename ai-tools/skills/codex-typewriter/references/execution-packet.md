# Execution packets and remote worker operations

## Directory layout

Use a new per-wave directory outside the integration checkout. Example:

```text
execution-wave/
  base-revision
  worker-01/
    spec.md
    manifest.json
    expected/
    output/
    codex.log
    codex.exit
  worker-02/
    ...
  verification-report.json
```

The primary agent owns base-revision, spec.md, manifest.json, expected/, logs, exit markers and verification-report.json. Give the worker write access only to its isolated output/ workspace under the active sandbox policy. Never use the central checkout as that workspace. Keep expected/ and evidence outside the worker-writable root. If sandbox policy or preconfigured writable roots cannot provide the required isolation, stop; do not claim isolation that has not been established. Files outside the writable root may still be readable; do not treat workspace-write as a confidentiality boundary.

Prefer an initially empty output/ with final files at repository-relative paths. If a patch needs source files, provide the minimum pinned source snapshot in a separate isolated worker workspace and record its full baseline inventory; audit every change, not just files returned by the worker.

## Manifest example

The primary agent creates the manifest before launching the worker. Replace placeholders with actual values. Use normalized repository-relative POSIX paths, disallow absolute paths, traversal, duplicates and symlinks. Record exact full commit, optional authorized dirty-input hashes, baseline hashes for replacements/deletions, expected hashes of final files, and file mode where relevant. Use explicit deletion/rename operations, never infer deletions from missing output.

```json
{
  "task_id": "worker-01",
  "base_revision": "FULL_GIT_COMMIT",
  "files": [
    {
      "path": "src/example.ts",
      "operation": "replace",
      "baseline_sha256": "64_HEX_DIGITS",
      "expected_sha256": "64_HEX_DIGITS"
    }
  ],
  "deletions": []
}
```

A create operation must have no existing destination; a rename must explicitly identify old and new paths and baseline/expected hashes. The manifest is trusted only if authored and retained by the primary agent. Never derive expected hashes from executor output.

## Specification template

Each spec.md should state:

1. Worker role: mechanical executor only, no delegation.
2. Task ID, objective, pinned revision and exact input paths.
3. Research references and relevant existing examples (context, not a request for new research).
4. Authorized output paths and exact complete file contents or unambiguous patches.
5. Intended behavior, error handling and mechanical instructions.
6. Forbidden changes and operations, including builds, dependencies, tests, commits and publication.
7. Expected output inventory and precomputed hashes.
8. Acceptance criteria and stop-on-ambiguity rule.

The primary agent may reference a read-only expected artifact instead of embedding long source in the prompt if its path and bytes are unambiguous and accessible. The worker must not alter expected artifacts or verification evidence.

## Launch pattern

Inspect codex --version, codex exec --help, model metadata and effective permissions on the actual device. For the Remote Desktop Commander connector, discover the authorized device, run commands with the available shell/process tool, and retrieve process output until completion. Record the PID and worker path. Do not use a GUI terminal per worker when the process API suffices.

Example POSIX shell launcher, run by the primary agent with an absolute worker directory containing the prepared spec.md and a fresh output/ directory:

```sh
worker="/absolute/path/to/execution-wave/worker-01"
(
  cd "$worker/output" || exit 1
  codex exec \
    --skip-git-repo-check \
    -m gpt-6-luna \
    -c 'model_reasoning_effort="low"' \
    --sandbox workspace-write \
    - <"$worker/spec.md"
) >"$worker/codex.log" 2>&1
rc=$?
printf '%s\n' "$rc" >"$worker/codex.exit"
```

Run in a fresh packet directory; never reuse stale status files. If using a shell with errexit, capture failure using an if/else or temporarily handle it explicitly so the exit marker is always recorded when the process exits normally. If interrupted or a marker is absent, mark execution incomplete. A model/provider rejection, approval request, hook failure or sandbox denial is a blocker, not permission to change configuration. Do not ignore policy or bypass hook trust. Use skip-git-repo-check only for an intentional non-Git isolated workspace, not to skip repository revision checks by the primary agent.

Pass the spec through stdin to avoid shell argument limits and quoting problems. Do not pass credentials or tokens in prompts or logs. Confirm actual model and effort from trustworthy runtime evidence where available; do not assert unsupported configuration succeeded.

## Verification checklist

Before launch: record the base revision, expected final files and SHA-256 hashes, baseline and exclusive ownership. On macOS, use shasum -a 256 or Python hashlib; use cmp for independent byte comparison.

After launch: read the true exit marker, reject nonzero or missing status, and inspect logs for failure or model mismatch. Walk the actual output tree without following symlinks. Reject extra files (including hidden files), missing outputs, path escapes, nonregular files, unauthorized mode changes and unexpected deletions. Compare bytes against expected/ and hashes against manifest.json; verify all baseline changes if a source snapshot was used.

Write a primary-agent-owned verification-report.json containing task ID, base revision, exit status, model evidence, actual and expected inventory, hash/byte results, unauthorized changes, ownership conflicts, pass/fail and blockers. A passing packet is eligible for integration, not proof of functional acceptance.

Recheck integration destination and baseline; transfer only approved paths and explicit deletions. Review the final diff and run required centralized tests. Preserve unrelated work and keep publication separately authorized.
