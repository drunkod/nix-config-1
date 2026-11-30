# DeepWiki WebMCP research tools

Discover the live schemas before using these tools. The following 18 commands are the research-relevant subset of the existing interface observed on the MacBook; availability and schemas may change. The list is not a requirement to execute every tool.

| Tool | Example JSON input | Research purpose |
|---|---|---|
| `deepwiki_get_context` | `{}` | Confirm URL, title, repository, mode and headings. |
| `deepwiki_open_repository` | `{"owner":"OWNER","repository":"REPO"}` | Navigate to the repository wiki root. Both arguments required. |
| `deepwiki_list_links` | `{}` or `{"contains":"github.com"}` | Locate wiki sections and source links. May cap results. |
| `deepwiki_read_page` | `{"maxChars":20000}` | Visible current-page text only, not the full wiki; range 1000–50000. |
| `deepwiki_find_text` | `{"query":"MCP","contextChars":160}` | Search the visible page; query required, context 40–500. |
| `deepwiki_get_full_wiki` | `{"includeMarkdown":false}` | Full-wiki coverage and metadata; default includes Markdown. Optional `repository:"OWNER/REPO"`. |
| `deepwiki_export_markdown` | `{"raw":true}` | One-call full Markdown download and saved record. Optional `repository`; default scope is `full`. |
| `deepwiki_save_full_wiki` | `{}` | Store full wiki without downloading. Optional `repository`. |
| `deepwiki_save_wiki_page` | `{}` | Store current section; prefer original Markdown. |
| `deepwiki_ask` | `{"question":"Explain the architecture with source references."}` | Submit one ordinary research question. |
| `deepwiki_deep_research` | `{"question":"Trace the MCP transport through the codebase."}` | Submit a deeper question; verify actual mode. |
| `deepwiki_read_answer` | `{"maxChars":30000}` | Visible answer text, range 1000–50000; can truncate. |
| `deepwiki_save_session` | `{}` | Save current research session, check pending/method/message count. |
| `deepwiki_list_saved` | `{"query":"OWNER/REPO","type":"wiki","limit":50}` | Search saved records; type `all`, `wiki` or `session`; limit 1–200. |
| `deepwiki_get_saved` | `{"id":"RETURNED_ID","includeContent":false}` | Inspect saved metadata or content; ID required. |
| `deepwiki_export_saved` | `{"id":"RETURNED_ID","raw":true}` | Download saved wiki or conversation. For sessions, `raw` does not alter the exporter. |
| `deepwiki_refresh_saved` | `{"id":"RETURNED_ID"}` | Refresh a saved source. For a session, open its actual source URL first. |
| `deepwiki_get_export_status` | `{}` | Last requested Markdown download metadata, not disk completion. |

## Export semantics

On the correct repository page, call `deepwiki_export_markdown {"raw":true}` for original complete Markdown. For just one section, open that section and pass `{"scope":"page","raw":true}` (do not also pass `repository`). Default `raw:false` adds metadata. A complete raw export should contain structured evidence like:

```json
{
  "status": "Completed",
  "output": {
    "filename": "report.md",
    "bytes": 196363,
    "downloadRequested": true,
    "downloadVerified": false,
    "id": "wiki:OWNER/REPO/__full-wiki",
    "verification": {
      "expected": 34,
      "matched": 34,
      "missing": [],
      "complete": true,
      "characters": 196277,
      "bytes": 196363,
      "mermaidBlocks": 76
    },
    "indexedCommit": "a8e73fbf"
  }
}
```

The figures are illustrative historical values, not constants. Require nonzero expected sections, complete coverage and an empty missing list. Coverage is measured against the outline; it does not prove that the wiki's factual claims are correct. Verify the actual downloaded file and hash independently; a browser may rename the requested file or use a different download directory. Use UTF-8 bytes rather than JavaScript character count for byte-level comparison. Do not treat metadata-wrapped export bytes as the size of raw Markdown.

## Question and continuation sequences

- Ask: discover → submit one question → confirm session URL and mode → observe completion → save session → inspect returned ID and status → export saved → verify file.
- Continue: list saved records → inspect relevant ID → read local snapshot and session → ask only missing questions.
- Refresh: preserve previous local snapshot → refresh saved ID or export fresh wiki → verify coverage and hash → create a new snapshot only if changed.

A successful submission is not a completed answer. A pending session or DOM-only capture can be provisional; do not describe it as a complete authoritative transcript until verified. Never invent record IDs or section counts.
