# Outreach: punkpeye/awesome-mcp-servers (PRIMARY)

> **Status**: not contacted · **Channel**: GitHub PR
> **Primary lang**: en
> **Before sending**: recheck the target repo, Tutorials section, and contribution rules
> **Primary repo**: https://github.com/punkpeye/awesome-mcp-servers (MIT, has a Tutorials section)
> **Secondary (skip for now)**: wong2/awesome-mcp-servers (MIT, **server-only policy** — no Tutorials section, off-policy for us)

**Why this target**: We already cite both in our README's "Related projects" section (mutual benefit baked in). punkpeye is the canonical large MCP catalog and **has an explicit `## Tutorials` section** that fits us. wong2 is a stricter server-only fork — we'll skip that one to respect their list shape.

**Pitch angle**: Their readers want to use MCP servers; we teach them to connect one read-only server first (station B4 of our roadmap). Our B4 exercise → their flat catalog is a natural funnel.

**Their counter-value**: Reciprocal cross-link and a clearer beginner route for readers using the server list.

---

## Variant 1 — Social post (X, ~280 chars)

```
Browsing the awesome-mcp-servers catalog and unsure where to start? Station B4
of awesome-agentic-ai-zh connects one read-only server, checks what it can't
see, and shows how to remove it. Then come back here for the actual catalog
browsing.

MIT
🔗 github.com/WenyuChiou/awesome-agentic-ai-zh
```

## Variant 2 — GitHub PR (200-300 words)

**Target file**: `README.md` — `## Tutorials` section
**PR title**: Add awesome-agentic-ai-zh to Tutorials — trilingual learning roadmap

**Diff** (insert in alphabetical or chronological position within `## Tutorials`):

```diff
+ - [awesome-agentic-ai-zh](https://github.com/WenyuChiou/awesome-agentic-ai-zh)
+   — Trilingual (zh-TW · zh-Hans · en) learning roadmap. Station B4 connects one
+   read-only MCP server, checks what it cannot see, and removes it again, with
+   five questions to ask before connecting anything. The catalog groups
+   official and community integrations by reader task, status, and permissions.
```

**PR description**:

```markdown
Hi @punkpeye,

awesome-mcp-servers is already in our `Related projects` section
([README.md](https://github.com/WenyuChiou/awesome-agentic-ai-zh/blob/main/README.md))
— we cite you as the primary catalog for MCP server discovery.

Our repo is the **structured learning complement**:

- Station B4 of our roadmap is a **hands-on first MCP connection**: connect a
  read-only server, check what it cannot see, remove it. Section 5.2 then
  explains how the protocol works
- After B4, readers are sent to your catalog to find specific servers
  for their stack
- Trilingual (zh-TW / zh-Hans / en), MIT

Targeting your `## Tutorials` section (line ~XX in README) since this is a
"how to learn MCP" resource, not a server. If a different section fits
better, just redirect — happy to update.

Popularity and traffic totals are intentionally omitted because they drift. CI runs banned-word audit + link-rot check on every PR.

— Wenyu (PhD candidate, individual maintainer)
```

## Variant 3 — DM / Twitter (150 words)

```
@punkpeye — your awesome-mcp-servers list is already in our README's
"Related projects". I run awesome-agentic-ai-zh: a trilingual
learning roadmap whose station B4 is a first, read-only MCP connection
(connect → check what it can't see → remove).

After B4 our readers are sent to your catalog. Reciprocal link in
your Tutorials section would be natural — opened a PR (<link>). Close it
if it doesn't fit.

— Wenyu
```

---

## Notes

- **Targeting punkpeye, not wong2** — punkpeye has a `## Tutorials` section;
  wong2 is server-only-policy by design and has no tutorials section, so it is off-policy for this pitch

- Confirm the line number / position of `## Tutorials` in punkpeye's README
  before opening PR — alphabetical sort within the section is the convention

- punkpeye is responsive — PRs typically reviewed within ~7 days
- If they accept, mirror cross-cite by ensuring our README still references
  them (already done as of 2026-05-09)

- If they redirect to a different section, follow their guidance — don't
  push back
