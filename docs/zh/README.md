<h1 align="center"><img src="https://raw.githubusercontent.com/tinelese/wivre/main/frontend/public/wivre-mark.png" width="46" align="center" alt=""> Wivre Plugins</h1>

<p align="center">四款 Wivre 插件，提供完整源码与签名目录。</p>
<p align="center"><a href="../../README.md">English</a> · <strong>简体中文</strong> · <a href="../ja/README.md">日本語</a> · <a href="../ko/README.md">한국어</a> · <a href="../ru/README.md">Русский</a> · <a href="../es/README.md">Español</a> · <a href="../fr/README.md">Français</a></p>
<p align="center"><a href="develop.md">开发插件</a> &nbsp;·&nbsp; <a href="registry.md">发布目录</a> &nbsp;·&nbsp; <a href="contributing.md">参与贡献</a> &nbsp;·&nbsp; <a href="https://github.com/tinelese/wivre-plugins/issues/new?template=02-zh-CN.yml">反馈问题</a></p>

---

打开「插件 → 插件市场」，核对权限后点击「安装」。在「已安装」中完成配置并启用。

> 以下 `.wivplug` 插件包适用于 **Beta 31** 及以上版本。**Beta 30** 请使用内置市场安装。

| 插件 | 功能与权限 | 安装包 |
| --- | --- | --- |
| [DeepSeek](../../plugins/wivre.deepseek/2.1.0/) | 自动填入服务地址和模型列表，API 密钥由你在渠道中添加。 | [2.1.0](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.deepseek-2.1.0.wivplug) |
| [配额总览](../../plugins/wivre.quota/2.0.0/) | 使用 `read_channels` 读取最近的配额报告，未上报的余额显示为未知。 | [2.0.0](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.quota-2.0.0.wivplug) |
| [故障提醒](../../plugins/wivre.alerts/2.0.0/) | 渠道故障转移时，向指定的 `webhook` 发送通知。 | [2.0.0](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.alerts-2.0.0.wivplug) |
| [请求诊断](../../plugins/wivre.diagnostics/2.0.0/) | 默认保留最近 20 条请求的耗时、令牌用量和脱敏密钥标签。 | [2.0.0](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.diagnostics-2.0.0.wivplug) |

<details>
<summary><strong>核对签名目录</strong></summary>

安装前请确认发布者，后续从同一来源更新。若公钥或地址意外变化，请保留原安装并联系发布者确认。

[目录索引](../../packages/registry.json) · [签名](../../packages/registry.json.sig) · [公钥](../../packages/registry.pub) · [校验代码](../../scripts/verify.py)

```text
https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/registry.json
Ed25519   eso5rn4JYggiG7O9cxfJvG/rLU8LIlpOjjMFEq5DaCc
SHA-256   cabc95ed1df3b3d60fc384da8f814fa208024ef1b7649c88cff577408183f7ad
```

</details>

---

[Wivre](https://github.com/tinelese/wivre) · [安全报告](https://github.com/tinelese/wivre/security/policy) · [LICENSE](../../LICENSE) · [NOTICE](../../NOTICE) · 致谢 [AxonHub](https://github.com/looplj/axonhub)
