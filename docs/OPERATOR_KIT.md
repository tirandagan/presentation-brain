# Presentation Brain Operator Kit

## Five-Minute Path

```bash
python3 -m pip install -e .
presentation-brain demo
presentation-brain lint --vault examples/sample-vault
presentation-brain report --vault examples/sample-vault --html-only
```

Open `examples/sample-vault/` in Obsidian and read:

1. `CODEX.md`
2. `wiki/hot.md`
3. `wiki/index.md`
4. `wiki/meta/dashboard.md`

## Client Vault

```bash
presentation-brain new acme --client-name "Acme Co" --owner "Tiran Dagan" --out-dir ~/presentation-brain-vaults
presentation-brain ingest --vault ~/presentation-brain-vaults/acme --file tests/fixtures/sample-source.md
presentation-brain synthesize --vault ~/presentation-brain-vaults/acme
presentation-brain report --vault ~/presentation-brain-vaults/acme --html-only
```

## Research Rule

Refresh current official or primary sources before turning this scaffold into a
domain-specific release. If the sources are not refreshed, keep the product in
generic scaffold status.

Research evidence must be written into `references/source-ledger.json` with
source URL, source type, retrieved date, refresh due date, confidence, and claim
coverage. Markdown research notes alone do not satisfy market-ready release.

## Adapter Rule

Domain-adapted status requires `references/adapter-manifest.json` to name real
schemas, importer paths, synthesis modules, report renderers, fixtures, and
tests. Generic scaffold scripts are intentionally capped below market-ready.
