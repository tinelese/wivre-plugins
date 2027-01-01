# Wivre プラグインマーケット

[English](README.md) · [简体中文](README.zh-CN.md) · **日本語** · [한국어](README.ko-KR.md) · [Русский](README.ru-RU.md) · [Español](README.es-ES.md) · [Français](README.fr-FR.md)

[プラグインを作る](docs/develop.ja-JP.md) · [カタログを公開する](docs/registry.ja-JP.md) · [貢献する](CONTRIBUTING.ja-JP.md) · [問題を報告](https://github.com/tinelese/wivre-plugins/issues/new?template=03-ja-JP.yml) · [Wivre](https://github.com/tinelese/wivre)

各リリースのソースを確認し、プラグインを Wivre に導入できます。サンプルをもとに独自の署名付きカタログも作れます。**オフラインで導入する場合は Wivre を開いてください。** 同梱カタログは GitHub への接続が不要です。収録内容はゲートウェイのバージョンによって異なります。

## プラグインを選ぶ

| プラグイン | 機能とアクセス範囲 | ソース | パッケージ |
| --- | --- | --- | --- |
| DeepSeek | 接続先とモデルを入力します。API キーは利用者がチャネルで設定します。 | [wivre.deepseek 1.1.1](plugins/wivre.deepseek/1.1.1/) | [`.wivplug`](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.deepseek-1.1.1.wivplug) |
| 利用枠の概要 | `read_channels` で報告済みの利用状況とリセット日時を表示します。未報告の情報は不明のままです。 | [wivre.quota 1.0.1](plugins/wivre.quota/1.0.1/) | [`.wivplug`](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.quota-1.0.1.wivplug) |
| フェイルオーバー通知 | `webhook` で設定済みの宛先にチャネル ID を送ります。`target` が空なら通知しません。 | [wivre.alerts 1.0.1](plugins/wivre.alerts/1.0.1/) | [`.wivplug`](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.alerts-1.0.1.wivplug) |
| リクエスト診断 | 所要時間、トークン数、マスク済み認証情報の識別子をプラグイン内に保存します。保持件数の目安は初期値 20 件で、1～50 件に設定できます。 | [wivre.diagnostics 1.0.1](plugins/wivre.diagnostics/1.0.1/) | [`.wivplug`](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.diagnostics-1.0.1.wivplug) |

**プラグイン → プラグインマーケット** でバージョンを選び、配信者、ダイジェスト、要求された権限を確認して **インストール** を押します。**インストール済み** で設定を確認して有効にします。DeepSeek はチャネルの追加画面で **DeepSeek** を選び、保存前にプロバイダーの資料とモデル ID を照合してください。

## オンラインカタログを追加する

`.wivplug` に対応するゲートウェイを用意し、初回インストール前に今後の更新に使う配信元を決めます。所有者としてマーケットの **配信元を管理 → 配信元を追加** を開きます。`wivre-online` などの一意な ID、表示名、下記の URL と公開鍵を入力します。信頼できる別経路で公開鍵を確認し、**検証して保存** を選びます。

| 設定 | 値 |
| --- | --- |
| インデックス URL | `https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/registry.json` |
| Ed25519 公開鍵 | `eso5rn4JYggiG7O9cxfJvG/rLU8LIlpOjjMFEq5DaCc` |
| デコードした公開鍵の SHA-256 | `cabc95ed1df3b3d60fc384da8f814fa208024ef1b7649c88cff577408183f7ad` |

[署名付きインデックス](packages/registry.json) · [分離署名](packages/registry.json.sig) · [公開鍵](packages/registry.pub) · [検証コード](scripts/verify.py)

Wivre はインデックスの署名と有効期限、次にパッケージの SHA-256 を確認します。[手動アップロード](docs/develop.ja-JP.md)では、事前に信頼できるダイジェストと照合してください。手動導入とカタログからの導入は異なる配信元として扱われます。配信元 ID、URL、鍵を変えると更新できなくなる場合があります。切り替える前に既存のインストールを維持したまま[ゲートウェイをバックアップ](https://github.com/tinelese/wivre/blob/main/RECOVERY.md)してください。

## 開発と運用

- [プリセットの作成](docs/develop.ja-JP.md)では、マニフェスト 1 つでリクエストを送らずに動作を確認できます。
- [カタログの公開](docs/registry.ja-JP.md)では、検証専用のゲートウェイで更新とロールバックを試せます。
- `plugins/<id>/<version>/` に[ソースを提出](CONTRIBUTING.ja-JP.md)します。[公開用ディレクトリ](packages/)には署名付きカタログと変更しないバージョン別パッケージを置きます。
- [過去のリリース](legacy/)には 5 個の `.axplugin` と元の署名付きインデックスを保管しています。署名済み URL は旧構成を指しており、来歴の確認と復旧に使えます。

サンプルには Wivre と AxonHub の成果が含まれます。[LICENSE](LICENSE) と [NOTICE](NOTICE) をご覧ください。セキュリティの問題は[非公開の報告手順](https://github.com/tinelese/wivre/blob/main/SECURITY.md)に従ってください。
