<h1 align="center"><img src="https://raw.githubusercontent.com/tinelese/wivre/main/frontend/public/wivre-mark.png" width="46" align="center" alt=""> Wivre Plugins</h1>

<p align="center">Wivre のプラグイン 4 種とソースコード、署名付きカタログ。</p>
<p align="center"><a href="../../README.md">English</a> · <a href="../zh/README.md">简体中文</a> · <strong>日本語</strong> · <a href="../ko/README.md">한국어</a> · <a href="../ru/README.md">Русский</a> · <a href="../es/README.md">Español</a> · <a href="../fr/README.md">Français</a></p>
<p align="center"><a href="develop.md">開発ガイド</a> &nbsp;·&nbsp; <a href="registry.md">カタログの公開</a> &nbsp;·&nbsp; <a href="contributing.md">貢献する</a> &nbsp;·&nbsp; <a href="https://github.com/tinelese/wivre-plugins/issues/new?template=03-ja-JP.yml">問題を報告</a></p>

---

「プラグイン → プラグインマーケット」で権限を確認し、インストールします。「インストール済み」で設定して有効にしてください。

> 以下の `.wivplug` パッケージは **Beta 31** 以降に対応しています。**Beta 30** では内蔵マーケットからインストールしてください。

| プラグイン | 機能と権限 | パッケージ |
| --- | --- | --- |
| [DeepSeek](../../plugins/wivre.deepseek/2.1.0/) | 接続先とモデル一覧を入力します。API キーはチャネルで追加してください。 | [2.1.0](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.deepseek-2.1.0.wivplug) |
| [クォータ](../../plugins/wivre.quota/2.0.0/) | 最新の報告を `read_channels` で取得します。未報告の残高は不明と表示します。 | [2.0.0](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.quota-2.0.0.wivplug) |
| [障害通知](../../plugins/wivre.alerts/2.0.0/) | フェイルオーバーを設定済みの `webhook` に通知します。 | [2.0.0](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.alerts-2.0.0.wivplug) |
| [リクエスト診断](../../plugins/wivre.diagnostics/2.0.0/) | 所要時間、トークン数、マスク済みのキーラベルを既定で直近 20 件保存します。 | [2.0.0](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.diagnostics-2.0.0.wivplug) |

<details>
<summary><strong>署名付きカタログを確認</strong></summary>

発行元を確認し、更新も同じ配信元から行ってください。予期しない鍵や URL の変更があれば、削除せず発行元にご確認ください。

[インデックス](../../packages/registry.json) · [署名](../../packages/registry.json.sig) · [公開鍵](../../packages/registry.pub) · [検証コード](../../scripts/verify.py)

```text
https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/registry.json
Ed25519   eso5rn4JYggiG7O9cxfJvG/rLU8LIlpOjjMFEq5DaCc
SHA-256   cabc95ed1df3b3d60fc384da8f814fa208024ef1b7649c88cff577408183f7ad
```

</details>

---

[Wivre](https://github.com/tinelese/wivre) · [セキュリティ報告](https://github.com/tinelese/wivre/security/policy) · [LICENSE](../../LICENSE) · [NOTICE](../../NOTICE) · 謝辞 [AxonHub](https://github.com/looplj/axonhub)
