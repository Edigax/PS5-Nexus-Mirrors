# Mirrors maintenance update

No UI, icons, catalog selection, payload binaries, or default autoload order changed.

- Starter packs require all five configured core payloads and matching catalog SHA-256 hashes.
- Unchanged files missing from a clean runner are fetched from the existing mirror.
- Full and single-payload syncs both rebuild a complete pack.
- Failed pack generation stops before catalog saving and release upload.
- Temporary pack files protect an existing local ZIP if writing fails.
- Direct downloads use temporary files, a timeout, and a 512 MiB limit.
- Automatic deletion of old releases, tags, and stale assets is removed.
- Publishing jobs are serialized; manual payload input is passed through an environment variable.
- Added read-only pull-request verification and ten regression tests.

Validation: 19 Python tests passed locally with fixture files and mocked downloads.
No live GitHub sync, real payload download, or PS5 testing was performed.
Hashes check agreement with the catalog, not author authenticity or console safety.
The existing rolling release and starter-pack URL are retained for compatibility.
The current starter-pack asset is still replaced on successful sync; save its previous
copy manually if you need pack rollback. Older individual payload assets are retained.
Publication of assets and Git metadata is not one atomic transaction; check the final
metadata commit step in Actions. Protected branches may require a separate PR workflow.
