# Contribute to the Wivre plugin catalog

**English** · [简体中文](../docs/zh/contributing.md) · [日本語](../docs/ja/contributing.md) · [한국어](../docs/ko/contributing.md) · [Русский](../docs/ru/contributing.md) · [Español](../docs/es/contributing.md) · [Français](../docs/fr/contributing.md)

[Catalog](../README.md) · [Development guide](../docs/en/develop.md) · [Publishing guide](../docs/en/registry.md) · [Open an issue](https://github.com/tinelese/wivre-plugins/issues/new?template=01-en.yml)

## Choose a contribution

- **Report a problem** with the plugin ID, version, gateway version, installation source, minimal steps and expected outcome. Use synthetic examples. Keep credentials and private traffic out of screenshots and logs. Follow [Wivre’s private reporting process](https://github.com/tinelese/wivre/blob/main/.github/SECURITY.md) for security issues.
- **Improve a guide or translation** by editing the matching language file. Keep commands, JSON field names and plugin IDs identical across languages. If you change a technical step, update the other editions or flag the gap in the pull request.
- **Propose a plugin** with a concrete use case, the smallest necessary set of grants and an explanation of any data leaving the gateway. Link an existing issue when relevant.

## Submit source for review

1. Add a new directory at `plugins/<id>/<version>/`. Use a stable lowercase dotted ID and a new semantic version. Keep every previously released version intact. Include `manifest.json`, the optional `plugin.js`, its imported modules and any `ui/` assets. Keep author notes in a root `README.md`.
2. Credit the author, upstream source, revision, license and modifications. Document compatibility, permissions, network destinations, data retention and how to disable the behavior. Include required attribution. See [LICENSE](../LICENSE) and [NOTICE](../NOTICE).
3. Describe installation on an isolated gateway, a successful operation, permission denial, expected error handling and rollback. For upgrades, use a workspace installed from the same source. Note irreversible migrations or external effects. Attach redacted evidence where useful.
4. Open a pull request with the source and documentation. Leave `packages/` unchanged. Exclude keys, private configuration, dependency caches, backups and temporary archives.

## How a release reaches users

[Catalog CI](workflows/catalog.yml) checks candidate metadata and compares signed packages with source without executing plugins. Passing these checks does not establish runtime behavior. Reviewers check code, permissions and upgrade evidence. Maintainers package reviewed versions, sign the complete [release](../docs/en/registry.md) outside the review job, and publish the exact output to `packages/`. The offline copy in [Wivre](https://github.com/tinelese/wivre) is updated separately with its matching revision and digests.
