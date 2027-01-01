# Publish a signed catalog

**English** · [简体中文](registry.zh-CN.md) · [日本語](registry.ja-JP.md) · [한국어](registry.ko-KR.md) · [Русский](registry.ru-RU.md) · [Español](registry.es-ES.md) · [Français](registry.fr-FR.md)

[Catalog](../README.md) · [Build the sample](develop.md) · [Review process](../CONTRIBUTING.md)

Wivre fetches a static HTTPS index, its detached signature and the selected package. You can serve these from your own domain. For the public catalog in this repository the release directory is [packages/](../packages/). The instructions below use a separate test site and your own key.

## 1. Sign the first release

Finish the [provider exercise](develop.md) first. Replace `https://plugins.example.org/catalog` with the final HTTPS directory. Keep the signing directory outside the source tree and web root. Generate the key once. Restrict access to `registry.key` and keep a protected backup for renewals.

```sh
wivre-plugin keygen ../catalog-keys
wivre-plugin publish ./release-1 https://plugins.example.org/catalog \
  ../catalog-keys/registry.key ./example.provider-1.0.0.wivplug
```

`publish` creates a **new local directory** without uploading anything. It expects a fresh output path for each run. Use ordinary `.wivplug` files for distribution. A sealed copy is for private transport and must be unsealed before publishing or installing.

| File | What to deploy |
| --- | --- |
| `*.wivplug` | Immutable package for each ID and version |
| `registry.json` | Exact index bytes, including package URLs, SHA-256, compatibility and `expires` |
| `registry.json.sig` | Ed25519 signature of those bytes |
| `registry.pub` | Public key in unpadded Base64, also shared through a trusted independent channel |

Upload packages first, then switch the index and signature together. Keep the files on the same HTTPS host and use direct paths without credentials, queries, fragments or redirects. Disable transformations that rewrite JSON or line endings. Check access from the gateway’s network. Keep all previously published package URLs available.

## 2. Add the source

As owner, open **Plugins → Plugin market → Manage sources → Add source**. Enter a stable lowercase ID such as `team`, a display name, the full `registry.json` URL and the independently confirmed public key. Choose **Verify and save**. You can keep the bundled catalog alongside your own. A server-managed list makes this screen read-only.

For a managed deployment, set `WIVRE_PLUGIN_MARKETS` to the following array after substituting your URL and the contents of `registry.pub` for `PUBLIC_KEY`. An explicit list replaces the bundled catalog. Up to 16 sources are supported. `[]` disables the market.

```json
[
  {
    "id": "team",
    "name": "Team",
    "indexURL": "https://plugins.example.org/catalog/registry.json",
    "verificationKey": "PUBLIC_KEY"
  }
]
```

Restart the gateway after changing its environment. With Wivre Compose, put the JSON on one line in the project’s `.env` file, surround the value with single quotes and recreate the service.

```sh
docker compose up -d --wait wivre
```

## 3. Rehearse a rollback

1. On a separate gateway where this ID has never been uploaded manually, install and enable `1.0.0` from your catalog. Start a new channel and select **My provider**. Check for one model and cancel. [Back up the gateway](https://github.com/tinelese/wivre/blob/main/RECOVERY.md), including its database and plugin data.
2. In `sample/manifest.json` change the version to `1.1.0` and append `example-model-2` to `models`. Keep the ID, first model and first archive. Sign both versions with the original key.

```sh
wivre-plugin pack ./sample ./example.provider-1.1.0.wivplug
wivre-plugin publish ./release-2 https://plugins.example.org/catalog \
  ../catalog-keys/registry.key \
  ./example.provider-1.0.0.wivplug ./example.provider-1.1.0.wivplug
```

3. Deploy the new directory and refresh. A successful index response can be cached for five minutes. Check the source, digest and permissions before upgrading. Repeat the channel check, then select `1.0.0` again. You should see **one → two → one** models without sending a request.
4. Republish the full package set with the same key before `expires`. Give any changed package bytes a new version. Downgrading cannot reverse migrations or sent webhooks. Uninstalling deletes the plugin’s key-value data.

## Troubleshooting

- **Signature rejected.** Check that the index and signature belong together and the public key matches. Compare the served bytes with your release files.
- **Missing version.** Check the gateway clock, expiration, compatibility range, URL and package digest.
- **Source conflict.** Keep the installation intact. Compare the source ID, URL, key and original installation method. The [archived snapshot](../legacy/) records earlier package identities. Its signed URLs point to the former layout.
