# Vervotech docs (Markdown mirror)

The Vervotech documentation as Markdown, structured like https://docs.vervotech.com, for AI agents
working on our integration. Kept up to date by a weekly GitHub Action that opens a PR when the docs change.

Keep this repo **private**: it is the vendor's documentation.

## First run (local)

```bash
python -m venv .venv && source .venv/bin/activate      # Windows: .venv\Scripts\activate
pip install -r requirements.txt
python -m playwright install chromium
python scripts/sync.py
```

Takes a few minutes (each page is opened in a headless browser). Then check a couple of pages,
e.g. `hotel-mapping/endpoints/mappings/get-mappings.md` and one Room Mapping endpoint.

Debug one page without writing anything:

```bash
python scripts/sync.py --only map-rooms-16946068e0
```

## Then write `overview.md` (once)

Ask your AI tool, inside this repo:

> Read index.md and all guides. Write overview.md: what Vervotech Hotel Mapping and Room Mapping do,
> the core concepts (VervotechId, providers, mappings, curated vs provider content, locations,
> dual/dynamic mapping, room and board-basis mapping), authentication, the recommended integration
> flow (initial load, incremental sync, webhooks), and service limits. Link to the source pages.
> Only use facts from this repo.

Review it yourself before committing. The sync never overwrites it.

## Automatic updates

`.github/workflows/sync-docs.yml` runs every Monday (or on demand from the Actions tab) and opens a
PR with the changes. One-time setting: **Settings → Actions → General → Workflow permissions →
"Allow GitHub Actions to create and approve pull requests"**.

The PR description lists new pages on the site (saved to `_unsorted/`: add them to
`structure.yaml` in the right group), failed pages, and endpoints that did not match the OpenAPI spec.
If over 10% of pages fail (e.g. a site redesign), nothing is written and the run fails.

## Use it from the integration project

```bash
git submodule add <this-repo-url> docs/vervotech
```

And in that project's AI rules file (CLAUDE.md / AGENTS.md / .cursorrules):

> For anything about Vervotech, read docs/vervotech/AGENTS.md and follow it.

## Files

| Path | What | Edited by |
|---|---|---|
| `structure.yaml` | The site's sidebar: sections, groups, pages, order | you, when the site adds pages |
| `scripts/sync.py` | Fetches pages + OpenAPI spec, writes Markdown | — |
| `hotel-mapping/`, `room-mapping/`, `index.md`, `openapi/` | Generated docs | the sync |
| `overview.md` | The big picture | you / your AI tool |
| `AGENTS.md` | Rules for AI agents reading this repo | you |
