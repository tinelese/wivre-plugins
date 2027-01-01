# Wivre 插件市场

[开发第一个插件](docs/develop.md) · [搭建自己的市场](docs/registry.md) · [提交与评审](CONTRIBUTING.md) · [Wivre 主仓库](https://github.com/tinelese/wivre)

Wivre 可以使用随应用分发的离线目录、团队自建的 HTTPS 目录，或同时使用多个来源。当前仓库仅供内部评审。默认离线目录无需访问 GitHub。私有仓库的原始文件地址不能用作匿名下载入口。

## 浏览源码

| 插件 | 用途 | 当前版本 | 可回退版本 |
| --- | --- | --- | --- |
| DeepSeek | 预填服务地址、协议和模型，密钥由使用者另行输入 | [1.1.0](plugins/wivre.deepseek/1.1.0/) | [1.0.0](plugins/wivre.deepseek/1.0.0/) |
| 额度概览 | 查看渠道已经上报的额度与重置时间 | [1.0.0](plugins/wivre.quota/1.0.0/) | — |
| 故障转移提醒 | 通过配置好的 Webhook 发出通知 | [1.0.0](plugins/wivre.alerts/1.0.0/) | — |
| 请求诊断 | 在插件存储中保留近期事件和用量摘要 | [1.0.0](plugins/wivre.diagnostics/1.0.0/) | — |

源码按 `plugins/<id>/<version>/` 分组。每个版本都能单独检查和打包。示例由 Wivre 和 AxonHub 项目提供，详见 [LICENSE](LICENSE) 和 [NOTICE](NOTICE)。

## 分发与校验

[索引](registry.json) · [分离签名](registry.json.sig) · [验证公钥](registry.pub) · [完整性检查](scripts/verify.py)

签名覆盖索引原始字节。根目录五个归档的地址已写入签名索引，保留这些路径以兼容旧版本。新市场请使用独立的发布目录，构建时将源码与可下载文件分开。

当前快照于 **2027-03-26 07:39:53 UTC** 到期。原始公钥的 SHA-256 为 `cabc95ed1df3b3d60fc384da8f814fa208024ef1b7649c88cff577408183f7ad`。首次配置时请从独立的可信渠道核对公钥。2026 年 12 月恢复的五个包与历史摘要一致，旧安装仍绑定原来源。更换来源前先阅读[恢复指南](https://github.com/tinelese/wivre/blob/main/RECOVERY.md)。
