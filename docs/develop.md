# Build a provider preset

**English** · [简体中文](develop.zh-CN.md) · [日本語](develop.ja-JP.md) · [한국어](develop.ko-KR.md) · [Русский](develop.ru-RU.md) · [Español](develop.es-ES.md) · [Français](develop.fr-FR.md)

[Catalog](../README.md) · [Publish an update](registry.md) · [Contribute](../CONTRIBUTING.md)

A provider preset fills in the protocol, endpoint and models when someone creates a channel. This example uses one JSON file, no JavaScript and no credentials. You can check the result without making a request.

## 1. Create the project

Get the CLI archive for your test gateway from [Wivre releases](https://github.com/tinelese/wivre/releases), check its SHA-256 and put `wivre-plugin` on your PATH. Use a version whose help lists `.wivplug`. Run this command in an empty working directory.

```sh
wivre-plugin init ./sample example.provider
```

The generated `sample/manifest.json` should describe this preset. Keep the example URL for the exercise.

```json
{
  "schemaVersion": 1,
  "id": "example.provider",
  "name": "My provider",
  "version": "1.0.0",
  "axonhubVersion": "^1.0.0",
  "pluginApiVersion": 1,
  "providers": [
    {
      "id": "default",
      "name": "My provider",
      "protocol": "openai",
      "baseURL": "https://example.invalid/v1",
      "models": ["example-model"]
    }
  ]
}
```

Choose a unique lowercase dotted ID before distributing your own preset. Keep it stable across versions. `axonhubVersion` is the format’s compatibility field for the gateway’s base version. `pluginApiVersion` identifies the plugin API. For a real provider, copy the HTTPS endpoint and exact model IDs from its documentation. Choose `openai` or `anthropic` as appropriate. Users add credentials in Channels.

## 2. Check and package

```sh
wivre-plugin validate ./sample
wivre-plugin test ./sample
wivre-plugin pack ./sample ./example.provider-1.0.0.wivplug
```

`validate` and `test` both load the package through the gateway parser. Run them only on trusted code. `wivre-plugin dev ./sample` repeats the check as you edit. The parser checks declarations, resources and exports. You still need to exercise the behavior in Wivre.

`pack` creates a new file and prints the ID, version and SHA-256. To check a downloaded package, replace `SHA256` with its independently verified 64-character lowercase digest.

```sh
wivre-plugin verify ./example.provider-1.0.0.wivplug SHA256
```

## 3. Confirm the result

1. As owner of a disposable gateway, open **Plugins → Upload package**, choose the file and review the permissions. Enable it in **Installed**.
2. Start adding a channel. Select **My provider** and check for `openai`, `https://example.invalid/v1` and `example-model`. Cancel before entering credentials or sending a request.
3. Disable the plugin and reopen the picker. The preset should disappear. Existing channels keep their saved values. Use a second gateway for the [catalog upgrade exercise](registry.md) so a manual upload cannot conflict with the source.

## Extend the example

The [quota view](../plugins/wivre.quota/1.0.1/) uses `read_channels`. The [event log](../plugins/wivre.diagnostics/1.0.1/) keeps a bounded history. [Failover alerts](../plugins/wivre.alerts/1.0.1/) coalesce repeated events before sending a webhook. Put the entry point in `plugin.js`, shared modules in `lib/` and page assets in `ui/`. Request only the permissions and network destinations you use.

The gateway accepts up to 200 files, 5 MiB per package and per file, 20 MiB unpacked and 1 MiB for the root `plugin.js`. For a gateway requiring an older archive, use `wivre-plugin pack-legacy ./sample ./example.provider-1.0.0.axplugin` with a compatible CLI.

## Optional private transfer

To share a preview with one reviewer, generate a separate passphrase file outside the repository. Keep it readable only by the owner. Deliver it separately from the sealed package. Never use the catalog signing key as a passphrase.

```sh
wivre-plugin passgen ../review.passphrase
wivre-plugin seal ./example.provider-1.0.0.wivplug ./review.sealed.wivplug ../review.passphrase
```

Replace `SEALED_SHA256` with the digest printed by `seal` and confirmed independently. The recipient can check the encrypted copy, unseal it, then compare the restored digest to the one from `pack`. Only the unsealed file can be installed or published. Never publish two formats under the same ID and version.

```sh
wivre-plugin verify ./review.sealed.wivplug SEALED_SHA256 ../review.passphrase
wivre-plugin unseal ./review.sealed.wivplug ./review.wivplug ../review.passphrase
```

[Hooks, pages and permissions](https://github.com/tinelese/wivre/blob/main/docs/en/sdk.md) · [Provider quotas](https://github.com/tinelese/wivre/blob/main/docs/en/quota.md) · [API reference](https://github.com/tinelese/wivre/blob/main/docs/en/development/plugins.md)
