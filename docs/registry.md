# 搭建和维护自己的插件市场

[开发插件](develop.md) · [目录](../README.md)

市场是一个可通过 HTTPS 读取的签名目录。可以部署到团队域名、静态文件服务器或网关可访问的内部站点。无需把仓库设为公开。下文使用示例域名，部署前请换成自己的地址。

## 生成签名目录

先完成[开发示例](develop.md)。在源码树和站点目录之外生成密钥，首次执行一次即可。保管好私钥及其离线备份，后续续签使用同一把密钥。

```sh
wivre-plugin keygen ../catalog-keys
wivre-plugin publish ./release-1 https://plugins.example.org/catalog \
  ../catalog-keys/registry.key ./example.provider-1.0.0.axplugin
```

输出目录必须尚不存在。命令只生成本地文件。将版本包先上传到站点的 `/catalog/` 下，再原子切换其余文件。不要让服务器重排、转码或修改索引换行。

| 文件 | 用途 |
| --- | --- |
| `registry.json` | 插件 ID、版本、兼容范围、下载地址、SHA-256 和过期时间 |
| `registry.json.sig` | 索引原始字节的 Ed25519 签名 |
| `registry.pub` | 无填充标准 Base64 公钥，另经可信渠道分发 |
| `*.axplugin` | 不可变版本包 |

网关必须能直接获取索引、签名及版本包。使用有明确路径的 HTTPS URL，避免账号、查询参数、片段或跳转。版本包与索引放在同一主机。私有 GitHub 的登录页不能充当索引。

## 接入 Wivre

在支持来源管理的版本，所有者打开 **插件 → 市场 → 管理来源**。添加来源，填写稳定的 ID、名称、索引完整地址和经独立核对的公钥，保存后刷新。可保留或关闭随应用分发的目录。环境变量由部署者管理，优先于界面设置。

在 Beta 28 或无界面部署中，将以下数组作为 `WIVRE_PLUGIN_MARKETS` 的值，替换公钥占位符。Compose 可在项目的 `.env` 中将变量写成一行，使用单引号包住整个 JSON 值，随后执行 `docker compose up -d --wait wivre`。其他部署重启网关即可。

```json
[{"id":"team","name":"Team","indexURL":"https://plugins.example.org/catalog/registry.json","verificationKey":"PUBLIC_KEY"}]
```

最多配置 16 个来源。显式数组会替换随附目录，`[]` 关闭市场。来源身份由 ID、URL 和公钥共同决定。变更其中任何一项前先备份，避免把同名插件交给另一个发布者。

## 升级、回退和续签

1. 在全新工作区从市场安装并启用 1.0.0。确认只有一个模型。备份网关数据库及外部文件。
2. 改清单版本为 1.1.0，向模型列表追加 `example-chat-2`。保留原包和 ID。

```sh
wivre-plugin pack ./sample ./example.provider-1.1.0.axplugin
wivre-plugin publish ./release-2 https://plugins.example.org/catalog \
  ../catalog-keys/registry.key \
  ./example.provider-1.0.0.axplugin ./example.provider-1.1.0.axplugin
```

3. 部署新目录。成功获取的索引可缓存五分钟。核对来源、摘要和新增授权，再升级并重新打开渠道表单。应有两个模型。选回旧版本后再检查，应恢复为一个。
4. 在 `expires` 之前重新发布完整包集合。不要覆盖相同 ID 和版本的字节。回退插件代码无法撤销已经发出的通知或数据迁移。卸载可能删除插件存储。

签名失败时，检查是否同时上传了原始索引及对应的签名、公钥是否一致。列表为空时，检查到期时间、网关时钟、兼容范围和网络连通性。安装失败时，核对版本包摘要、清单版本、来源身份以及是否曾手动上传。
