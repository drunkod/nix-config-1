# Repository research and deliverables

## Optional Git workflow

Create a fork or local clone only when requested. On the MacBook, identify the GitHub account and check the source and any existing fork:

```bash
repo='OWNER/REPO'
login=$(gh api user --jq .login)
name=${repo##*/}
gh repo view "$repo" --json nameWithOwner,defaultBranchRef,url,visibility
gh repo view "$login/$name" --json nameWithOwner,isFork,parent,url
```

Confirm the account and parent. Distinguish a missing fork from a network or permission error. If authorized and absent, use `gh repo fork "$repo" --clone=false`; wait for GitHub to confirm the fork. Do not overwrite an unrelated repository with the same name. The equivalent UI is GitHub repository → Fork → choose owner/name → Create fork, after checking available WebMCP tools.

Clone into the requested free path; reuse an existing matching checkout instead of overwriting it. For a fork, set `origin` to the fork and `upstream` to the original (add upstream only if absent). For a clone-only request, clone the source directly.

```bash
# Example for a requested fork and clone; set target to the agreed path first.
git clone "https://github.com/$login/$name.git" "$target"
git -C "$target" remote add upstream "https://github.com/$repo.git"
git -C "$target" remote -v
git -C "$target" status --short --branch
git -C "$target" rev-parse HEAD
```

Leave existing changes untouched. Record both the local Git SHA and the wiki's indexed commit. Do not assume they match. Do not publish source reports or transcripts without authorization.

## Research directory

Use the agreed project folder, for example `PROJECT/docs/research/deepwiki/OWNER/REPO/`, or the standalone directory specified in SKILL.md. Create only artifacts relevant to the request:

```text
<research-directory>/
  README.md                          # objective, index, current status
  snapshots/
    YYYY-MM-DD_<indexed-commit-or-unknown>/
      FULL_REPORT.md                 # unchanged original source
      export-response.json           # WebMCP response
      manifest.json                  # provenance and file verification
  sessions/
    YYYY-MM-DD_<session-id>/
      question.md                    # original question and session URL
      answer.md                      # complete exported conversation, if verified
      manifest.json                  # completion, method, count, source, hash
  analysis/
    architecture.md
    modules.md
    integration-plan.md              # only for an integration task
```

Keep the original bytes, links, code blocks, tables and Mermaid diagrams. Save transformations separately. Do not create redundant HTML, screenshots or per-chapter copies if one original Markdown file is sufficient. Keep changed source snapshots side by side; reuse identical hashes. If incomplete, use `PARTIAL_REPORT.md` or `PARTIAL_ANSWER.md` and state what is missing.

Record the following in the manifest using actual results (unknown values may be null): `repository`, `githubSource`, `deepwikiSource`, `indexedCommit`, `localCommit`, `capturedAt`, `captureMethod`, `file`, `bytes`, `sha256`, `verification`, `fileVerified`, and relevant limitations. For sessions also record the session URL, actual record ID, submitted question, capture method, message count and pending state. Record `fileVerified:true` only after locating and checking the file. The bundled verifier accepts the saved tool response and file; run it locally or on the authorized MacBook wherever both files reside. It checks bytes and reported outline coverage, not source truth.

## Questions that produce actionable evidence

Start with the existing report and identify gaps. Ask one focused question at a time; request specific source paths, symbols and tests, and distinguish implemented behavior from proposals. Useful prompts:

- `Describe the end-to-end architecture of OWNER/REPO. Map entrypoints, main packages, data flows and external dependencies. Cite source files and symbols at the indexed commit.`
- `Trace FEATURE from the UI through transport, handlers and persistence. Identify interfaces, dependencies, error handling and relevant tests.`
- `Identify independently reusable modules for FEATURE. For each, report its API, dependencies, license, initialization, limitations and the smallest practical integration example.`
- `Compare the extension mechanisms for FEATURE. Which are suitable for an MVP, which require deeper integration, and what are the trade-offs?`
- `Using the prior answers, identify remaining uncertainties and propose concrete source checks or tests. Do not invent interfaces.`

Submit the question through the correct semantic tool, verify the actual mode, and follow the session procedure in SKILL.md. Do not send a duplicate question while it is running. Preserve the full conversation and references, including follow-up turns in the same session. For ongoing work, save completed sessions and clearly label pending material. If the browser requests login, payment or indexing, do not bypass the prompt or assume permission to proceed.

## Technical analysis

Use the preserved report and saved sessions to guide source inspection. For an architecture report include the goal, source revision, component boundaries, data/control flows, entrypoints, interfaces, dependencies, licenses, and open questions. Verify critical claims against source files and tests. Use CodeGraph when available and useful, or local Git and code search otherwise; report which methods actually ran.

For a feature transfer, use this coverage matrix:

| Capability | Source path/symbol | Inputs/outputs | Dependencies | Target component | Required changes / risks | Acceptance test |
|---|---|---|---|---|---|---|

Inspect the target project before proposing concrete changes. Separate reusable modules from project-specific assumptions. Check versions and licenses, list missing features, and distinguish a minimal prototype from complete feature parity. Propose implementation order, test strategy, and measurable completion criteria. Keep all analysis separate from source evidence. Do not modify the source wiki or target code unless requested.

## Example: Television (historical acceptance)

Input: research `telepath-computer/television`, save the complete wiki, and inspect its architecture. On November 30, 2026, the root URL was `https://deepwiki.com/telepath-computer/television`, indexed at `a8e73fbf`; the local clone HEAD was `30afbe8a`. The one-call raw Markdown export returned 34/34 sections, 196363 UTF-8 bytes and 76 Mermaid blocks. The actual file matched the original reference SHA-256 `68cd90f6359cee410a4c70a794bfd06f9e664be31ddc9b6ceeb601c853065ac6`. Full export, saved-record reuse and refresh were verified. These values apply only to that snapshot; measure them anew for other runs. Actual end-to-end question submission and completed API-session capture still require verification on a live research request.
