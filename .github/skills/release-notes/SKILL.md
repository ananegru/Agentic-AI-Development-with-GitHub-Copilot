---
name: release-notes
description: Draft customer-facing release notes for ParcelPilot from merged pull requests. Use when asked for release notes, a changelog, or "what shipped".
---

# Release notes for ParcelPilot

1. Collect merged PRs since the last release by running:
   `bash .github/skills/release-notes/scripts/merged-prs.sh [since-date]`
   (defaults to the last 14 days; requires the GitHub CLI `gh`).
2. Group the PRs into **✨ New**, **🐛 Fixed**, **🔒 Security** and **🧰 Maintenance**
   (Dependabot and CI changes go under Maintenance).
3. Write one plain-language line per item for DutchFreight's customer-service team –
   explain the impact on parcel recipients, not the implementation. Link each PR number.
4. Call out anything that was authored by an AI agent (author `Copilot`) and reviewed by a human,
   so the audit trail is visible.
5. Output Markdown with a heading `## ParcelPilot release – <date>`.
