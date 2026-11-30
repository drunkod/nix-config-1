---
name: deepwiki-repository-research
description: "Research GitHub repositories with DeepWiki.com using the user's MacBook, Helium Profile 4, and the installed webmcp-browser skill. Use for repository exploration, architecture and codebase research, one-call full Markdown export, Ask or Deep Research questions, saving answers, comparing documentation snapshots, identifying reusable modules, and planning integration into an existing project. Accept a GitHub or DeepWiki URL, owner/repo, an open browser tab, or a local repository. Preserve verified source documents separately from translations, summaries, technical analysis, and integration plans. Reuse earlier research rather than repeating completed work. Fork or clone only when requested."
---

# DeepWiki Repository Research

Turn a repository or research question into verified local source materials and actionable technical findings. Use the existing browser and research tools; their development and administration are outside this workflow.

## 1. Establish the research target

- Identify the source `OWNER/REPO`, the research objective, and the destination project or folder. Resolve an open tab or existing local checkout when supplied.
- Normalize the upstream GitHub repository URL to `https://deepwiki.com/OWNER/REPO`. Remove GitHub `/tree/`, `/blob/`, query, and fragment suffixes when deriving the root wiki. Preserve exact chapter or session URLs separately. Research the upstream rather than an unindexed fork unless the user specifically requests the fork.
- Locate existing reports and sessions before requesting new ones. Use the current project's agreed research directory when available; otherwise use `~/work/research/deepwiki/OWNER/REPO/` on the MacBook and report the path.
- Fork or clone only if requested. Follow the optional Git workflow in [research-and-files.md](references/research-and-files.md). Do not publish, index, or modify repositories merely to read them.

## 2. Connect to Helium and discover WebMCP

Use the authorized Remote Desktop Commander connection to the user's MacBook and read the installed `~/.agents/skills/webmcp-browser/SKILL.md`. Use the existing Helium **Profile 4**, with CDP on port `9222`; the profile is not the fourth tab or window. Follow [helium-webmcp.md](references/helium-webmcp.md) for user actions and executable commands.

Discover current pages, select the correct tab, and list its WebMCP tools before interacting. Prefer WebMCP, then structured Chrome DevTools navigation/input, then DOM inspection or visual input only when needed. Repeat discovery after navigation or reload, including on GitHub and session pages. Do not substitute cloud browsing for the requested MacBook workflow. If the required browser or export capability is unavailable, report the specific blocker and preserve any verified partial result; do not install or modify browser components.

## 3. Capture the source wiki

1. Open the correct root DeepWiki URL, preferably using `deepwiki_open_repository` from a compatible page. Confirm the repository using `deepwiki_get_context` and the visible page. Record its source URL and indexed commit, separately from any local Git HEAD.
2. If the task requires the complete report, call `deepwiki_export_markdown` **once** with `{"raw":true}`. This downloads original Markdown, including code, links, tables and Mermaid source when present, and saves a research-library record. Do not crawl individual chapters when the full export works. For a chapter-only request, open that chapter and use `{"scope":"page","raw":true}`. For metadata only, use `deepwiki_get_full_wiki {"includeMarkdown":false}`. Consult [deepwiki-tools.md](references/deepwiki-tools.md) for exact arguments and output semantics.
3. For a full report require successful tool execution, `verification.complete:true`, `expected > 0`, `matched == expected`, and `missing:[]`. Find the actual new download on the MacBook; inspect filename, timestamp and byte size, allowing for browser-added suffixes such as `(1)`. A `Completed` response or `downloadRequested:true` alone is not proof of a file. Verify UTF-8, non-empty content, byte count and SHA-256 using `scripts/verify_export.py FILE RESPONSE.json --raw-full` (run on the machine with both files). For a chapter, session or metadata-wrapped export omit `--raw-full`.
4. Copy the verified file into a dated snapshot directory as `FULL_REPORT.md`; preserve it unchanged. Save the tool response and a manifest with repository, URL, indexed commit, capture time, hash and verification status. Keep distinct hashes as separate snapshots, and reuse identical verified files. Label incomplete exports `PARTIAL_REPORT.md`, not complete.

## 4. Ask targeted research questions and save the answers

Read the existing report first. Formulate questions about gaps in the research, using concrete features, files, symbols, dependencies and source citations. Do not send secrets or private target code to an external service without authorization.

- Use `deepwiki_ask {"question":"..."}` for a focused question or `deepwiki_deep_research {"question":"..."}` for requested deeper investigation. Confirm the actual mode and submission. A submitted query is not a finished answer.
- Find the resulting session, usually `/search/ID`, verify the repository and question, and rediscover tools. Poll the visible answer and completion state within the current task; do not resubmit a running question. Report the URL and partial status if it cannot finish.
- Use `deepwiki_read_answer` for a visible-text check, not as the authoritative complete export. After completion call `deepwiki_save_session {}`, inspect the returned ID, `pending`, `method` and message count, then call `deepwiki_export_saved {"id":"RETURNED_ID"}`. Verify the downloaded Markdown and store it with the original question, session URL, citations, date and status. Treat pending or lossy DOM captures as provisional, and save the same session again once complete. The real question-to-session API workflow has not yet been accepted end-to-end; verify each actual run.
- For follow-up research, read prior snapshots and saved sessions first. Ask only unresolved questions. Use `deepwiki_list_saved` and `deepwiki_get_saved` to find records; use `deepwiki_refresh_saved` only when fresh source material is needed, preserving previous local snapshots.

## 5. Produce a useful research result

Keep source Markdown and transcripts unchanged. Write translations, condensed reports, architecture maps, module inventories, comparisons and integration plans as separate files. Use DeepWiki to locate relevant code, and verify important claims against the actual source revision with Git or CodeGraph when available and appropriate. Identify discrepancies between the wiki's indexed commit and the local checkout. Label wiki claims, source-verified findings and hypotheses separately.

For integration, map each requested capability to source files/symbols, dependencies, target components, required changes and acceptance tests. Check licensing, version compatibility and missing functionality; distinguish MVP scope from full parity. Do not implement changes unless requested. Follow the artifact layout, question examples and analysis templates in [research-and-files.md](references/research-and-files.md).

## 6. Deliver and continue

Report the actual source URL, verified profile, completed actions, saved file paths, indexed and local commits when relevant, outline coverage, session status, findings and next steps. Include any blockers or unverified assumptions. Report MacBook paths as local paths, not sandbox links. Use the user's language for research deliverables unless they request another language.

For a subsequent task, read the research index and manifests, reuse valid source snapshots and sessions, and append only new evidence or analysis.
