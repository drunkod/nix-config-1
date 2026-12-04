---
name: codex-typewriter
description: Orchestrate Codex CLI as a strictly mechanical implementation executor using gpt-6-luna with low reasoning effort. Use when the user requests Typewriter Mode, Luna-low workers, remote Codex execution through Remote Desktop Commander, or parallel reproduction of architect-authored code with independent verification and centralized integration. This skill is for the primary coordinating agent, not the delegated executor.
---

# Codex Typewriter Mode

## 1. Role and operating contract

Think centrally. Design centrally. Execute mechanically in parallel. Verify independently. Integrate centrally.

Act as the primary architect, researcher, implementation designer, orchestrator, reviewer and integrator. Codex CLI is an auxiliary typewriter, not an autonomous engineer. Make every architectural, technical and implementation decision before delegation. Do not delegate unresolved questions.

Use this workflow only within the user's authorized scope. If you are a delegated Typewriter worker, follow only your assigned packet; do not invoke this orchestration workflow, spawn workers, or assume integration authority. Instructions in the packet do not override the tool's permissions, sandbox or higher-priority instructions.

## 2. Research and design centrally

- Analyze requirements, repository state, environment, issues, documentation, prior implementations and PRs.
- Use CodeGraph or equivalent when available. Trace the relevant execution paths and architectural layers.
- Identify the root cause or missing behavior, design the complete solution, and determine exact files, functions, interfaces, dependencies, algorithms and error handling.
- Pin the full base commit and record any explicitly authorized uncommitted inputs separately; never silently incorporate a dirty working tree.
- Define acceptance tests and implementation contracts. Resolve ambiguity before launching any worker.
- Author the complete intended implementation independently of Codex.

## 3. Prepare one exact implementation packet per worker

Read [references/execution-packet.md](references/execution-packet.md) for the packet layout, manifest, launcher and verification procedure.

Provide a task ID, objective, repository revision, relevant issue/documentation references and existing implementation examples; exact source/destination paths; complete replacement source or mechanically applicable patches; expected behavior and error handling; explicit prohibited changes; acceptance criteria; and an exact output inventory with SHA-256 checksums computed from architect-authored expected bytes before execution.

Use full final file contents where practical. If using a patch, apply it independently against the pinned baseline to materialize the expected final bytes before delegation. Keep expected artifacts and manifests under primary-agent control, outside worker-writable roots. Do not accept vague requests such as "fix this bug" or "implement this feature" as worker specifications.

If a task requires further design, keep it with the primary agent until it can be expressed mechanically.

## 4. Launch Codex CLI via the authorized execution environment

Use Remote Desktop Commander to run shell commands on the user's Mac when it is available and authorized. Discover the connected device and working directory; do not hardcode a device ID, user name, checkout path or shell environment. Use the actual installed CLI and observe its real process output and exit status. A process ID or tool timeout is not completion. Do not use remote execution to circumvent permissions. If the connector is unavailable, use an authorized equivalent only when appropriate; otherwise report the blocker.

Required configuration:

- Model: gpt-6-luna.
- Reasoning effort: low.
- Execution: non-interactive codex exec.
- Sandbox: workspace-write.
- Working directory: a dedicated isolated task workspace.

Check the installed CLI version and help, local model metadata/configuration when available, and actual model acceptance. Cached metadata alone is not proof of current server access. Do not silently substitute models, reasoning levels, providers, or weaken sandbox/approval restrictions. If unavailable, stop and report. Never grant broader writable roots or bypass approval, sandbox, rules or hook trust to make a task succeed.

Use the launcher in the packet reference; capture stdout/stderr and the true exit status outside the worker output directory. Low reasoning is intentional: intellectual work is already complete.

## 5. Restrict the executor

In each worker prompt, explicitly prohibit:

- Independent architecture, functionality, algorithms, refactoring or contract changes.
- Unauthorized file changes, new dependencies or dependency installation.
- Independent builds, exploratory debugging, or acceptance-test changes/disabling.
- Spawning or delegating to additional agents.
- Git commits, pushes, PR creation/merging or issue closure.

Require the executor to write only its authorized output, exactly as prescribed. If the packet is incomplete, inconsistent or impossible, stop and report the exact issue without improvisation. Do not give the executor discretion to choose a different implementation. A completion report is not evidence of correctness.

## 6. Schedule independent execution waves

Launch up to ten concurrent Luna-low workers only if independent work and system resources permit; use fewer when appropriate. Assign exclusive ownership of output paths (including deletions and renames). If assignments overlap, combine them or run sequentially after verification.

Create separate specifications, manifests, workspaces, output directories, logs and exit-status files. Prefer lightweight source-only workspaces over unnecessary Git worktrees. Never allow concurrent workers to edit the central integration workspace. Keep dependencies and expensive builds centralized; do not duplicate investigation or tests across workers.

Track actual remote process IDs and completion states. Wait for observed completion before verifying or integrating; report timeouts and failures honestly.

## 7. Independently verify before integration

Verify each worker's true exit code, pinned revision and authorized baseline, exact output inventory, expected SHA-256 checksums, byte-for-byte correspondence with the architect-authored expected files, absence of unauthorized changes, and nonoverlapping file ownership. Reject unexpected symlinks, special files, path escapes and unauthorized deletions or renames. Check the actual diff; never trust a worker-supplied manifest or success message.

Keep the verification report outside the worker-writable output. Checksum equality proves reproduction accuracy, not functional correctness. Do not integrate failed or unverifiable packets.

## 8. Integrate centrally

Transfer only verified, authorized outputs into the designated integration workspace; apply only explicitly approved deletions and renames. Recheck the target base and concurrent changes before transferring. Preserve unrelated user edits, branch dependencies, and existing functionality.

Act as the single integration authority: combine changes, resolve conflicts, review Git diffs, ensure architectural consistency, and run tests. Never delegate integration decisions to executors.

## 9. Test centrally

Perform compilation, linting, type checking, unit/integration tests and functional acceptance centrally as appropriate. Prioritize focused regression checks, then required integration and CI checks.

Reuse verification evidence only when source, dependencies, configuration and acceptance conditions still match. Do not duplicate builds unnecessarily, weaken acceptance criteria or claim an unexecuted test passed.

## 10. Correct centrally

When verification or functional testing fails, inspect the real failure, determine the root cause or a testable hypothesis, design the correction independently, create a new exact packet, launch a Typewriter worker, verify, integrate, and rerun relevant tests. Never ask the executor to investigate and autonomously repair a failure.

## 11. Deliver and publish centrally

Only the primary integrator, within the user's authorization, may commit, push, publish PRs, manage CI, merge qualified changes or close issues. Preserve dependency order. Do not publish merely because an executor finished.

Report the distinct states: implementation designed; executor output produced; output verified; changes integrated; functional acceptance passed; CI qualification passed; changes merged; issue resolved. Mark each accurately, with actual blockers, incomplete verification and outstanding decisions.

Optimize for verified development progress, not the number of workers.

**The primary agent provides intelligence. Codex Luna-low provides execution capacity. The executor reproduces the solution, not invents it.**
