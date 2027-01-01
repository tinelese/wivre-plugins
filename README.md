# Wivre Plugin Market

**English** · [简体中文](README.zh-CN.md) · [日本語](README.ja-JP.md) · [한국어](README.ko-KR.md) · [Русский](README.ru-RU.md) · [Español](README.es-ES.md) · [Français](README.fr-FR.md)

[Build a plugin](docs/develop.md) · [Publish a catalog](docs/registry.md) · [Contribute](CONTRIBUTING.md) · [Report a problem](https://github.com/tinelese/wivre-plugins/issues/new?template=01-en.yml) · [Wivre](https://github.com/tinelese/wivre)

Browse the source behind each release, install a plugin in Wivre or use the examples to publish your own signed catalog. **For an offline install, start in Wivre.** The bundled catalog works without a GitHub connection. Its contents depend on your gateway release.

## Choose a plugin

| Plugin | What it does and what it can access | Source | Package |
| --- | --- | --- | --- |
| DeepSeek | Prefills the endpoint and models. Add your own API key in Channels. | [wivre.deepseek 1.1.1](plugins/wivre.deepseek/1.1.1/) | [`.wivplug`](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.deepseek-1.1.1.wivplug) |
| Quota overview | Uses `read_channels` to display reported availability and reset times. A missing report stays unknown. | [wivre.quota 1.0.1](plugins/wivre.quota/1.0.1/) | [`.wivplug`](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.quota-1.0.1.wivplug) |
| Failover alerts | Uses `webhook` to send a channel ID to a configured target. Leave `target` empty to silence notifications. | [wivre.alerts 1.0.1](plugins/wivre.alerts/1.0.1/) | [`.wivplug`](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.alerts-1.0.1.wivplug) |
| Request diagnostics | Stores timing, token counts and masked credential labels in plugin storage. The retention target is 20 records by default, adjustable from 1 to 50. | [wivre.diagnostics 1.0.1](plugins/wivre.diagnostics/1.0.1/) | [`.wivplug`](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.diagnostics-1.0.1.wivplug) |

Select a version in **Plugins → Plugin market**. Check the publisher, digest and requested permissions, then choose **Install**. Review configuration and enable it under **Installed**. For the DeepSeek preset, start a new channel, choose **DeepSeek** and confirm the model IDs with your provider before saving.

## Connect the online catalog

Use a gateway that supports `.wivplug`. Before your first install, decide which source you want to use for updates. As owner, open **Manage sources → Add source** in the plugin market. Enter a unique ID such as `wivre-online` and a display name, then use the values below. Verify the public key through an independent trusted channel before choosing **Verify and save**.

| Setting | Value |
| --- | --- |
| Index URL | `https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/registry.json` |
| Ed25519 public key | `eso5rn4JYggiG7O9cxfJvG/rLU8LIlpOjjMFEq5DaCc` |
| SHA-256 of the decoded key | `cabc95ed1df3b3d60fc384da8f814fa208024ef1b7649c88cff577408183f7ad` |

[Signed index](packages/registry.json) · [Signature](packages/registry.json.sig) · [Public key](packages/registry.pub) · [Verification code](scripts/verify.py)

Wivre checks the index signature and expiration, then the selected package’s SHA-256. For a [manual upload](docs/develop.md), first check the file against a trusted digest. A manual install and a catalog install have different origins. A change of source ID, URL or key can prevent an in-place update. Keep the existing installation and [back up the gateway](https://github.com/tinelese/wivre/blob/main/RECOVERY.md) before changing sources.

## For authors and maintainers

- [Build a preset](docs/develop.md) with one manifest and preview it without sending a request.
- [Host a catalog](docs/registry.md) and rehearse an upgrade and rollback using your own test gateway.
- [Submit source](CONTRIBUTING.md) under `plugins/<id>/<version>/`. The [release directory](packages/) contains the signed catalog and immutable packages.
- [Historical releases](legacy/) preserve five `.axplugin` archives and the original signed index. The old URLs refer to the former layout. Use the archive for provenance and recovery.

The examples include work from Wivre and AxonHub. See [LICENSE](LICENSE) and [NOTICE](NOTICE). Follow the [private reporting instructions](https://github.com/tinelese/wivre/blob/main/SECURITY.md) for security concerns.
