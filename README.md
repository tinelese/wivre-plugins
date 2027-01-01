<h1 align="center"><img src="https://raw.githubusercontent.com/tinelese/wivre/main/frontend/public/wivre-mark.png" width="46" align="center" alt=""> Wivre Plugins</h1>

<p align="center">Four plugins for Wivre, with source code and a signed catalog.</p>
<p align="center"><strong>English</strong> · <a href="docs/zh/README.md">简体中文</a> · <a href="docs/ja/README.md">日本語</a> · <a href="docs/ko/README.md">한국어</a> · <a href="docs/ru/README.md">Русский</a> · <a href="docs/es/README.md">Español</a> · <a href="docs/fr/README.md">Français</a></p>
<p align="center"><a href="docs/en/develop.md">Build a plugin</a> &nbsp;·&nbsp; <a href="docs/en/registry.md">Publish a catalog</a> &nbsp;·&nbsp; <a href=".github/CONTRIBUTING.md">Contribute</a> &nbsp;·&nbsp; <a href="https://github.com/tinelese/wivre-plugins/issues/new?template=01-en.yml">Report an issue</a></p>

---

In Wivre, open **Plugins → Plugin market**. Check the permissions, select **Install**, then configure and enable the plugin under **Installed**.

> **Beta 30** users should install from the built-in market. The files below require the **Beta 31 source preview**.

| Plugin | What it does | Package |
| --- | --- | --- |
| [DeepSeek](plugins/wivre.deepseek/2.1.0/) | Fills in the endpoint and model list. Add your own API key in Channels. | [2.1.0](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.deepseek-2.1.0.wivplug) |
| [Quota](plugins/wivre.quota/2.0.0/) | Reads the latest channel reports with `read_channels`. Missing balances stay unknown. | [2.0.0](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.quota-2.0.0.wivplug) |
| [Alerts](plugins/wivre.alerts/2.0.0/) | Sends failover notifications to your configured `webhook` target. | [2.0.0](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.alerts-2.0.0.wivplug) |
| [Diagnostics](plugins/wivre.diagnostics/2.0.0/) | Keeps the last 20 request timings, token counts and masked key labels by default. | [2.0.0](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.diagnostics-2.0.0.wivplug) |

<details>
<summary><strong>Verify the signed catalog</strong></summary>

Check the publisher before installing. Use the same source for future updates. If a key or URL changes unexpectedly, keep the installation and confirm the change with the publisher.

[Index](packages/registry.json) · [Signature](packages/registry.json.sig) · [Public key](packages/registry.pub) · [Verification code](scripts/verify.py)

```text
https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/registry.json
Ed25519   eso5rn4JYggiG7O9cxfJvG/rLU8LIlpOjjMFEq5DaCc
SHA-256   cabc95ed1df3b3d60fc384da8f814fa208024ef1b7649c88cff577408183f7ad
```

</details>

---

[Wivre](https://github.com/tinelese/wivre) · [Security](https://github.com/tinelese/wivre/security/policy) · [LICENSE](LICENSE) · [NOTICE](NOTICE) · Acknowledgments [AxonHub](https://github.com/looplj/axonhub)
