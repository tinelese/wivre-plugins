# プロバイダーのプリセットを作る

[English](develop.md) · [简体中文](develop.zh-CN.md) · **日本語** · [한국어](develop.ko-KR.md) · [Русский](develop.ru-RU.md) · [Español](develop.es-ES.md) · [Français](develop.fr-FR.md)

[カタログ](../README.ja-JP.md) · [公開と更新](registry.ja-JP.md) · [コントリビューション](../CONTRIBUTING.ja-JP.md)

プリセットを選ぶと、チャネル作成時にプロトコル、接続先、モデルが入力されます。ここで使うのは JSON ファイル 1 つだけです。JavaScript も認証情報も使わず、リクエストを送らずに動作を確認できます。

## 1. プロジェクトを作成する

[Wivre のリリース](https://github.com/tinelese/wivre/releases)から検証用ゲートウェイに対応する CLI を取得し、SHA-256 を照合します。`wivre-plugin` に PATH を通し、ヘルプに `.wivplug` が表示されることを確認してから、空の作業ディレクトリで実行します。

```sh
wivre-plugin init ./sample example.provider
```

生成された `sample/manifest.json` で次の内容を確認します。練習中はサンプルの URL をそのまま使ってください。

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

配布する際は、小文字の名前をドットで区切った一意の ID を選び、更新時も維持します。`axonhubVersion` はゲートウェイの基本バージョンの互換範囲、`pluginApiVersion` はプラグイン API のバージョンです。実際の接続先とモデル ID はプロバイダーの資料から正確に転記し、HTTPS と `openai` または `anthropic` を使います。認証情報は利用者がチャネルに設定します。

## 2. 検査してパッケージ化する

```sh
wivre-plugin validate ./sample
wivre-plugin test ./sample
wivre-plugin pack ./sample ./example.provider-1.0.0.wivplug
```

`validate` と `test` はどちらもゲートウェイのパーサーでプラグインを読み込みます。信頼できるコードでのみ実行してください。編集中は `wivre-plugin dev ./sample` で検査を繰り返せます。宣言、リソース、エクスポートの検査に加え、実際の動作を Wivre で確認します。

`pack` はファイルを新規作成し、ID、バージョン、SHA-256 を出力します。ダウンロードしたファイルを検証する場合は、`SHA256` を信頼できる別経路で確認した小文字 64 桁の 16 進数に置き換えます。

```sh
wivre-plugin verify ./example.provider-1.0.0.wivplug SHA256
```

## 3. 動作を確認する

1. 検証専用のゲートウェイに所有者としてログインし、**プラグイン → パッケージをアップロード** でファイルを選びます。権限を確認し、インストール済み一覧で有効にします。
2. チャネルの追加画面で **My provider** を選び、`openai`、`https://example.invalid/v1`、`example-model` を確認します。認証情報の入力やリクエストの送信はせず、キャンセルします。
3. プラグインを無効にして選択画面を開き直すと、プリセットが消えます。既存のチャネルは保存済みの設定を維持します。[カタログからの更新](registry.ja-JP.md)は手動インストールと競合しないよう別のゲートウェイで試します。

## 機能を追加する

[利用枠の画面](../plugins/wivre.quota/1.0.1/)は `read_channels` を使います。[診断ログ](../plugins/wivre.diagnostics/1.0.1/)は保存件数を制限し、[フェイルオーバー通知](../plugins/wivre.alerts/1.0.1/)は重複イベントをまとめて Webhook に送ります。入口は `plugin.js`、共通モジュールは `lib/`、画面のリソースは `ui/` に置き、必要な権限と接続先だけを申請します。

上限は 200 ファイルで、パッケージ全体と各ファイルはそれぞれ 5 MiB、展開後の合計は 20 MiB、ルートの `plugin.js` は 1 MiB です。旧形式が必要な場合は対応 CLI で `wivre-plugin pack-legacy ./sample ./example.provider-1.0.0.axplugin` を実行します。

## 必要に応じて個別に送る

プレビュー版をレビュアーに送る場合は、リポジトリの外に専用のパスフレーズファイルを作成します。所有者だけが読めるようにし、暗号化したパッケージと別経路で渡します。カタログの署名鍵をパスフレーズに使わないでください。

```sh
wivre-plugin passgen ../review.passphrase
wivre-plugin seal ./example.provider-1.0.0.wivplug ./review.sealed.wivplug ../review.passphrase
```

`SEALED_SHA256` を `seal` が出力し別経路で確認したダイジェストに置き換えます。受信者は暗号化したファイルを検証してから復号し、復元後のダイジェストを `pack` の出力と照合します。インストールや公開には復号済みのファイルを使います。同じ ID とバージョンで複数の形式を公開しないでください。

```sh
wivre-plugin verify ./review.sealed.wivplug SEALED_SHA256 ../review.passphrase
wivre-plugin unseal ./review.sealed.wivplug ./review.wivplug ../review.passphrase
```

[フック、画面、権限](https://github.com/tinelese/wivre/blob/main/docs/ja/sdk.md) · [プロバイダーの利用枠](https://github.com/tinelese/wivre/blob/main/docs/ja/quota.md) · [API リファレンス（英語）](https://github.com/tinelese/wivre/blob/main/docs/en/development/plugins.md)
