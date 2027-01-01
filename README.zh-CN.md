# Wivre 插件市场

[English](README.md) · **简体中文** · [日本語](README.ja-JP.md) · [한국어](README.ko-KR.md) · [Русский](README.ru-RU.md) · [Español](README.es-ES.md) · [Français](README.fr-FR.md)

[开发插件](docs/develop.zh-CN.md) · [发布市场](docs/registry.zh-CN.md) · [参与贡献](CONTRIBUTING.zh-CN.md) · [反馈问题](https://github.com/tinelese/wivre-plugins/issues/new?template=02-zh-CN.yml) · [Wivre 主仓库](https://github.com/tinelese/wivre)

这里可以查阅每个版本的源码，选择插件安装到 Wivre，也可以用示例搭建自己的签名市场。**离线安装请直接打开 Wivre。** 随应用提供的目录无需连接 GitHub，收录的版本取决于所用网关版本。

## 选择插件

| 插件 | 用途和访问范围 | 源码 | 安装包 |
| --- | --- | --- | --- |
| DeepSeek | 预填服务地址和模型。用户在渠道中自行添加密钥。 | [wivre.deepseek 1.1.1](plugins/wivre.deepseek/1.1.1/) | [`.wivplug`](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.deepseek-1.1.1.wivplug) |
| 额度概览 | 用 `read_channels` 展示已上报的可用状态和重置时间。未上报时保持未知。 | [wivre.quota 1.0.1](plugins/wivre.quota/1.0.1/) | [`.wivplug`](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.quota-1.0.1.wivplug) |
| 故障转移提醒 | 用 `webhook` 把渠道 ID 发给指定目标。留空 `target` 可停止通知。 | [wivre.alerts 1.0.1](plugins/wivre.alerts/1.0.1/) | [`.wivplug`](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.alerts-1.0.1.wivplug) |
| 请求诊断 | 在插件存储中记录耗时、用量和脱敏凭证标识。默认保留目标为 20 条，可设为 1–50 条。 | [wivre.diagnostics 1.0.1](plugins/wivre.diagnostics/1.0.1/) | [`.wivplug`](https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/wivre.diagnostics-1.0.1.wivplug) |

进入 **插件 → 插件市场**，选择版本，核对发布者、摘要和所需权限，点击 **安装**。在 **已安装** 中检查配置并启用。试用 DeepSeek 预设时，新增渠道并选择 **DeepSeek**，保存前按供应商文档核对模型 ID。

## 接入在线目录

请使用支持 `.wivplug` 的网关，并在首次安装前确定后续更新使用的来源。所有者在插件市场打开 **管理来源 → 添加来源**，填写唯一 ID（如 `wivre-online`）、显示名称以及下表中的地址和公钥。通过独立可信的渠道核对公钥后，点击 **验证并保存**。

| 配置项 | 值 |
| --- | --- |
| 索引地址 | `https://raw.githubusercontent.com/tinelese/wivre-plugins/main/packages/registry.json` |
| Ed25519 公钥 | `eso5rn4JYggiG7O9cxfJvG/rLU8LIlpOjjMFEq5DaCc` |
| 公钥解码后原始字节的 SHA-256 | `cabc95ed1df3b3d60fc384da8f814fa208024ef1b7649c88cff577408183f7ad` |

[签名索引](packages/registry.json) · [分离签名](packages/registry.json.sig) · [验证公钥](packages/registry.pub) · [校验代码](scripts/verify.py)

Wivre 先检查索引签名和有效期，再核对选中包的 SHA-256。[手动上传](docs/develop.zh-CN.md)前，请先用可信摘要核对文件。手动安装与市场安装的来源身份不同。变更来源 ID、地址或公钥可能导致无法原地升级。切换前保留现有安装并[完整备份网关](https://github.com/tinelese/wivre/blob/main/RECOVERY.md)。

## 开发与维护

- [制作供应商预设](docs/develop.zh-CN.md)只需一份清单，无需发送请求即可预览效果。
- [自建市场](docs/registry.zh-CN.md)，用独立测试网关演练升级与回退。
- 按 `plugins/<id>/<version>/` [提交源码](CONTRIBUTING.zh-CN.md)。[发布目录](packages/)存放签名索引和不可变版本包。
- [历史归档](legacy/)保留五个 `.axplugin` 包及原签名索引。旧地址对应原目录结构，供追溯与恢复使用。

示例包含 Wivre 与 AxonHub 的工作。详见 [LICENSE](LICENSE) 和 [NOTICE](NOTICE)。安全问题请按[私密报告指引](https://github.com/tinelese/wivre/blob/main/SECURITY.md)提交。
