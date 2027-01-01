# 开发一个供应商预设

[English](develop.md) · **简体中文** · [日本語](develop.ja-JP.md) · [한국어](develop.ko-KR.md) · [Русский](develop.ru-RU.md) · [Español](develop.es-ES.md) · [Français](develop.fr-FR.md)

[市场目录](../README.zh-CN.md) · [发布与升级](registry.zh-CN.md) · [参与贡献](../CONTRIBUTING.zh-CN.md)

用户新建渠道时，预设会填好协议、服务地址和模型。这个示例只用一个 JSON 文件，无需 JavaScript 或密钥。检查结果时也无需发送请求。

## 1. 创建项目

从 [Wivre 发布页](https://github.com/tinelese/wivre/releases)下载与测试网关配套的命令行工具包，核对 SHA-256，将 `wivre-plugin` 加入 PATH。确认帮助中列出了 `.wivplug`，然后在空目录执行以下命令。

```sh
wivre-plugin init ./sample example.provider
```

生成的 `sample/manifest.json` 应包含下列预设。练习时保留示例地址。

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

正式分发前，用自己的命名空间选一个小写、以点分段的唯一 ID，后续版本沿用它。`axonhubVersion` 是清单中约定的网关基础版本兼容范围，`pluginApiVersion` 标识插件接口版本。接入真实服务时，按供应商文档填写 HTTPS 地址和准确的模型 ID，选择 `openai` 或 `anthropic` 协议。用户在渠道中自行填写密钥。

## 2. 检查与打包

```sh
wivre-plugin validate ./sample
wivre-plugin test ./sample
wivre-plugin pack ./sample ./example.provider-1.0.0.wivplug
```

`validate` 和 `test` 都会通过网关解析器加载插件，请只对可信代码运行。编辑时可用 `wivre-plugin dev ./sample` 持续检查。解析器会检查声明、资源和导出函数，实际行为还需在 Wivre 中确认。

`pack` 新建归档，输出 ID、版本和 SHA-256。核对下载包时，将 `SHA256` 替换为从可信渠道独立取得的 64 位小写十六进制摘要。

```sh
wivre-plugin verify ./example.provider-1.0.0.wivplug SHA256
```

## 3. 验证效果

1. 用一次性网关的所有者账号打开 **插件 → 上传插件包**，选择文件并核对权限，再到 **已安装** 启用插件。
2. 新增渠道，选择 **My provider**。确认协议为 `openai`，地址为 `https://example.invalid/v1`，模型为 `example-model`。直接取消，避免填写凭据或发送请求。
3. 停用插件后重新打开选择器，预设应消失。已有渠道保留已保存的值。请换一个网关做[市场升级练习](registry.zh-CN.md)，避免手动安装记录与市场来源冲突。

## 继续开发

[额度页](../plugins/wivre.quota/1.0.1/)用 `read_channels` 读取渠道信息，[诊断插件](../plugins/wivre.diagnostics/1.0.1/)限制历史记录条数，[故障转移提醒](../plugins/wivre.alerts/1.0.1/)合并重复事件后发送 Webhook。把入口放在 `plugin.js`，复用模块放在 `lib/`，页面资源放在 `ui/`。只申请实际需要的权限和联网目标。

网关最多接受 200 个文件。包和单文件各不超过 5 MiB，解压总量不超过 20 MiB，根目录 `plugin.js` 不超过 1 MiB。旧网关如需原格式，可用支持兼容导出的 CLI 执行 `wivre-plugin pack-legacy ./sample ./example.provider-1.0.0.axplugin`。

## 可选的私下传输

与一位评审者分享预览版时，请在仓库外单独生成口令文件，限制为仅所有者可读，和加密包分开传递。不要拿目录签名密钥充当口令。

```sh
wivre-plugin passgen ../review.passphrase
wivre-plugin seal ./example.provider-1.0.0.wivplug ./review.sealed.wivplug ../review.passphrase
```

把 `SEALED_SHA256` 替换成 `seal` 输出且经独立确认的摘要。接收方先校验加密副本，再解封，并将恢复后的摘要与 `pack` 输出比对。只有解封后的包可以安装或发布。同一个 ID 和版本只发布一种格式。

```sh
wivre-plugin verify ./review.sealed.wivplug SEALED_SHA256 ../review.passphrase
wivre-plugin unseal ./review.sealed.wivplug ./review.wivplug ../review.passphrase
```

[钩子、页面和权限](https://github.com/tinelese/wivre/blob/main/docs/zh/sdk.md) · [供应商额度](https://github.com/tinelese/wivre/blob/main/docs/zh/quota.md) · [接口参考](https://github.com/tinelese/wivre/blob/main/docs/zh/development/plugins.md)
