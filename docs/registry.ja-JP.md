# 署名付きカタログを公開する

[English](registry.md) · [简体中文](registry.zh-CN.md) · **日本語** · [한국어](registry.ko-KR.md) · [Русский](registry.ru-RU.md) · [Español](registry.es-ES.md) · [Français](registry.fr-FR.md)

[カタログ](../README.ja-JP.md) · [サンプルを作る](develop.ja-JP.md) · [レビューの流れ](../CONTRIBUTING.ja-JP.md)

Wivre は静的なインデックス、分離署名、選択したパッケージを HTTPS で取得します。独自ドメインでも配信できます。このリポジトリの公開用ディレクトリは [packages/](../packages/) です。以下では専用の検証サイトと自分の鍵を使います。

## 1. 最初のリリースに署名する

先に[プリセットの作成](develop.ja-JP.md)を済ませます。`https://plugins.example.org/catalog` を実際の配信先に置き換えます。鍵はソースツリーと Web 公開領域の外に置き、初回だけ生成します。`registry.key` の読み取り権限を制限し、再署名に備えて安全な場所にバックアップを保管します。

```sh
wivre-plugin keygen ../catalog-keys
wivre-plugin publish ./release-1 https://plugins.example.org/catalog \
  ../catalog-keys/registry.key ./example.provider-1.0.0.wivplug
```

`publish` は**ローカルに新しいディレクトリ**を作成します。アップロードは行いません。毎回、未作成の出力先を指定します。公開には通常の `.wivplug` を使います。個別に送るために暗号化したファイルは、公開やインストールの前に復号してください。

| ファイル | 配信する内容 |
| --- | --- |
| `*.wivplug` | ID とバージョンの組み合わせごとに固定したパッケージ |
| `registry.json` | URL、SHA-256、互換範囲、`expires` を含む元のインデックス |
| `registry.json.sig` | インデックスの生のバイト列に対する Ed25519 署名 |
| `registry.pub` | パディングなしの Base64 公開鍵。信頼できる別経路でも共有します |

パッケージを先に配置し、インデックスと署名を同時に切り替えます。同じ HTTPS ホスト上で、認証情報、クエリ、フラグメント、リダイレクトのない直接の URL を使います。JSON や改行の自動変換を無効にし、ゲートウェイのネットワークからアクセスを確認します。配信済みパッケージの URL は維持します。

## 2. 配信元を追加する

所有者として **プラグイン → プラグインマーケット → 配信元を管理 → 配信元を追加** を開きます。`team` などの固定の小文字 ID、表示名、`registry.json` の完全な URL、別経路で確認した公開鍵を入力し、**検証して保存** を選びます。同梱のオフラインカタログと併用できます。サーバーが配信元を管理している場合は閲覧専用です。

サーバーで管理する場合、次の配列の URL を変更し、`PUBLIC_KEY` を `registry.pub` の内容に置き換えて `WIVRE_PLUGIN_MARKETS` に設定します。明示した一覧は同梱カタログを置き換えます。上限は 16 件で、`[]` にするとマーケットが無効になります。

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

環境変数の変更後にゲートウェイを再起動します。Wivre Compose ではプロジェクトの `.env` に JSON を 1 行で書き、値全体を一重引用符で囲み、サービスを再作成します。

```sh
docker compose up -d --wait wivre
```

## 3. ロールバックを試す

1. この ID を手動でアップロードしたことがない別のゲートウェイで、カタログから `1.0.0` をインストールして有効にします。チャネル追加画面で **My provider** を選び、モデルが 1 件であることを確認してキャンセルします。データベースとプラグインデータを含めて[バックアップを取ります](https://github.com/tinelese/wivre/blob/main/RECOVERY.md)。
2. `sample/manifest.json` のバージョンを `1.1.0` に変更し、`models` に `example-model-2` を追加します。ID、最初のモデル、元のパッケージを残し、同じ鍵を使って両方のバージョンを公開用に準備します。

```sh
wivre-plugin pack ./sample ./example.provider-1.1.0.wivplug
wivre-plugin publish ./release-2 https://plugins.example.org/catalog \
  ../catalog-keys/registry.key \
  ./example.provider-1.0.0.wivplug ./example.provider-1.1.0.wivplug
```

3. 新しいディレクトリを配信して更新します。取得に成功したインデックスは最長 5 分間キャッシュされます。配信元、ダイジェスト、権限を確認して更新し、チャネル画面を再確認してから `1.0.0` に戻します。リクエストを送らずに、モデル数が **1 → 2 → 1** と変わることを確認します。
4. `expires` の前に、同じ鍵ですべての配信対象を再公開します。内容を変更したパッケージには新しいバージョンを付けます。旧版に戻してもデータ移行や送信済みの Webhook は取り消せません。アンインストールするとプラグインの KV データが削除されます。

## 問題が起きたら

- **署名が拒否される場合**はインデックスと署名の組み合わせ、公開鍵、配信されたバイト列を確認します。
- **バージョンが見つからない場合**はゲートウェイの時計、有効期限、互換範囲、URL、パッケージのダイジェストを確認します。
- **配信元が競合する場合**はインストールを維持したまま ID、URL、公開鍵、最初の導入方法を照合します。[過去のスナップショット](../legacy/)には以前の配信情報が残っています。署名済みの URL は旧構成を指しています。
