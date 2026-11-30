---
name: domain-access
# TODO(domain): rename to `<domain>-access` and rewrite the description so the
# agent can tell when to load it.
description: Use this skill when a task needs remote data access setup, authentication, or selecting between access modes for <DOMAIN> data.
---

# <DOMAIN> Access

<!-- Delete this skill if your data is local-only and has no remote API. -->

## Use this skill when
- You need to connect to the remote data service.
- You need to choose between access modes (e.g. public vs private, cached vs live).
- You need to query for replicates (subjects, sessions, recordings) by metadata.

## Local references (read before browsing)
<!-- TODO(domain): list reference files; keep each one short and task-shaped. -->
- `references/auth.md`: client construction, credentials, online/offline modes.
- `references/search.md`: metadata query patterns, paging, filters.

Default policy: use these local references first. Browse official docs only when behavior differs from references or an API call fails unexpectedly.

## Workflow
1. Check `AGENT_DATA_OFFLINE`; if it is `1`, follow Offline mode below.
2. Determine the access mode and record it in run metadata.
   <!-- TODO(domain): list endpoints / base URLs per mode. -->
3. Validate auth state (interactive and non-interactive paths).
   <!-- TODO(domain): name the env vars or credential files; never print secrets. -->
4. Build a query strategy with performance defaults:
   - narrow filters first;
   - page large result sets;
   - request detailed records only when needed.
5. Return connection status and the provenance fields reports need.

## Data-offline mode (`AGENT_DATA_OFFLINE=1`)
<!-- TODO(domain): state exactly which client calls are cache-only and which
reach the network. This is the most common way agents break offline mode. -->
- Use only cache-only client construction: `<cache-only constructor>`.
- Never use: `<calls that reach the network>`.
- If a dataset is absent, report it as missing and ask the user to provide it; do not trigger a download.
- Record offline mode and the cache root in the provenance block.

## Outputs
- Resolved endpoint.
- Auth mode used.
- Query constraints (release/version/filters).
- Provenance block for reports.
