# Legacy Wivre packages

[Current catalog](../README.md) · [Signed index](registry.json) · [Detached signature](registry.json.sig) · [Public key](registry.pub) · [Original tree](https://github.com/tinelese/wivre-plugins/tree/1cd6deba8f04374760498c3580bf30e41aa3269d)

This is the recovery copy of the five Beta 9 archives restored on [26 December 2026](https://github.com/tinelese/wivre-plugins/commit/2ac6d8436b48dd09a0a6dd1482d6e6bd1e49842e). The original index was signed at `2026-12-26T07:39:53Z` and expires at `2027-03-26T07:39:53Z`. Its absolute URLs refer to the former layout on `main`. **Do not add this folder as a live market.** Moving or rewriting the URLs inside the JSON would invalidate the original signature.

| Archive | Source at recovery | SHA-256 |
| --- | --- | --- |
| [wivre.alerts 1.0.0](wivre.alerts-1.0.0.axplugin) | [Source](../plugins/wivre.alerts/1.0.0/) | `10872e1470a621d4addf8034bcc2e618f0e9c9177a6cad7aaf9adaaa8fb4f11d` |
| [wivre.deepseek 1.0.0](wivre.deepseek-1.0.0.axplugin) | [Source](../plugins/wivre.deepseek/1.0.0/) | `abd3e2070ba6d1907a08583a89d6d321b0c2653b53186d42f7df58df334f8f1d` |
| [wivre.deepseek 1.1.0](wivre.deepseek-1.1.0.axplugin) | [Source](../plugins/wivre.deepseek/1.1.0/) | `76e46eb3eae71118c9e68eb8abf0aeb076091b9edbd925ab661fcfe902178b34` |
| [wivre.diagnostics 1.0.0](wivre.diagnostics-1.0.0.axplugin) | [Source](../plugins/wivre.diagnostics/1.0.0/) | `848a97ca7617b8236cc4d049e7431ce64f5633260b86582d29ab0e76c705d18d` |
| [wivre.quota 1.0.0](wivre.quota-1.0.0.axplugin) | [Source](../plugins/wivre.quota/1.0.0/) | `23a3567a196807a34c5df942c086d6abc0f9cfc141cb382e7c75ccef21224be0` |

The SHA-256 of the **decoded** Ed25519 public key is `cabc95ed1df3b3d60fc384da8f814fa208024ef1b7649c88cff577408183f7ad`. The digest of the original JSON bytes is `3cd388383b6aac15d6e297141914301261e31a0d3f5e36573bd6e1159859edc0`. CI verifies the historical signature, the fixed file digests and the extracted contents without running a plugin. Expiry still applies to live gateway installs.

For recovery, preserve the gateway, database, plugin data, source ID, original URL and public key together. Use a matching gateway on an isolated copy and the exact archive referenced by the original installation. A manual upload has different provenance. Read the [Wivre recovery guide](https://github.com/tinelese/wivre/blob/main/RECOVERY.md) before changing sources or uninstalling a plugin.
