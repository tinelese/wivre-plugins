# 发布签名插件目录

[English](registry.md) · **简体中文** · [日本語](registry.ja-JP.md) · [한국어](registry.ko-KR.md) · [Русский](registry.ru-RU.md) · [Español](registry.es-ES.md) · [Français](registry.fr-FR.md)

[市场目录](../README.zh-CN.md) · [制作示例插件](develop.zh-CN.md) · [评审流程](../CONTRIBUTING.zh-CN.md)

Wivre 通过 HTTPS 读取静态索引、分离签名和选中的插件包。你可以用自己的域名提供这些文件。本仓库的发布目录为 [packages/](../packages/)。下面用独立的测试站点和你自己的密钥演练。

## 1. 签发首版

先完成[预设练习](develop.zh-CN.md)。将 `https://plugins.example.org/catalog` 换成实际分发文件的 HTTPS 目录。在源码树和网站根目录之外存放密钥。首次发布时生成一次，限制 `registry.key` 的读取权限，并为后续续签保留安全备份。

```sh
wivre-plugin keygen ../catalog-keys
wivre-plugin publish ./release-1 https://plugins.example.org/catalog \
  ../catalog-keys/registry.key ./example.provider-1.0.0.wivplug
```

`publish` 只创建一个**本地新目录**，每次都需要指定尚不存在的输出路径。对外分发普通 `.wivplug` 文件。加密副本用于私下传输，发布或安装前需先解封。

| 文件 | 部署内容 |
| --- | --- |
| `*.wivplug` | 每个 ID 和版本对应的不可变插件包 |
| `registry.json` | 原始索引，含包地址、SHA-256、兼容范围和 `expires` |
| `registry.json.sig` | 索引原始字节的 Ed25519 签名 |
| `registry.pub` | 无填充 Base64 公钥，同时通过独立可信渠道提供 |

先上传版本包，再同时切换索引和签名。文件放在同一 HTTPS 主机，提供可直达的路径，避免用户名、密码、查询参数、片段和跳转。关闭会重写 JSON 或换行符的转换。确认网关所在网络能访问这些地址。已分发的包地址应持续可用。

## 2. 添加来源

所有者打开 **插件 → 插件市场 → 管理来源 → 添加来源**。填写固定的小写 ID（如 `team`）、显示名称、完整的 `registry.json` 地址和独立核对过的公钥，点击 **验证并保存**。可同时保留随应用提供的离线目录。由服务器管理来源时，该页面只读。

集中部署时，将以下数组作为 `WIVRE_PLUGIN_MARKETS` 的值，换成自己的地址，并用 `registry.pub` 内容替换 `PUBLIC_KEY`。显式列表会替换离线目录，最多支持 16 个来源。`[]` 关闭市场。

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

修改环境变量后重启网关。使用 Wivre Compose 时，将 JSON 压成一行，外层用单引号包住变量值，写入项目的 `.env` 后重建服务。

```sh
docker compose up -d --wait wivre
```

## 3. 演练回退

1. 在另一个从未手动上传过这个 ID 的网关，从市场安装并启用 `1.0.0`。新增渠道，选择 **My provider**，确认只有一个模型后取消。[备份网关](https://github.com/tinelese/wivre/blob/main/RECOVERY.md)，包含数据库和插件数据。
2. 将 `sample/manifest.json` 中的版本改为 `1.1.0`，在 `models` 末尾添加 `example-model-2`。保留原 ID、第一个模型和原始包。用原密钥同时签发两个版本。

```sh
wivre-plugin pack ./sample ./example.provider-1.1.0.wivplug
wivre-plugin publish ./release-2 https://plugins.example.org/catalog \
  ../catalog-keys/registry.key \
  ./example.provider-1.0.0.wivplug ./example.provider-1.1.0.wivplug
```

3. 部署新目录后刷新。成功获取的索引可缓存五分钟。核对来源、摘要和权限再升级。重新检查渠道表单，再选回 `1.0.0`。模型数应为 **1 → 2 → 1**，全程无需发送请求。
4. 在 `expires` 前用同一把密钥重新发布完整的包集合。包内容变化时必须递增版本。降级无法撤销数据迁移或已发出的 Webhook。卸载会删除插件的键值数据。

## 故障排查

- **签名被拒绝**时，核对索引与签名是否配套、公钥是否一致，逐字节比对站点和发布目录里的文件。
- **找不到某个版本**时，检查网关时钟、有效期、兼容范围、地址和包摘要。
- **来源冲突**时，保持原安装，检查来源 ID、地址、公钥及最初安装方式。[历史快照](../legacy/)保留了旧版包的身份记录，其中的签名地址使用旧目录结构。
