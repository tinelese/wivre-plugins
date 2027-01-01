# 开发第一个 Wivre 插件

[目录](../README.md) · [发布到自建市场](registry.md) · [接口参考](https://github.com/tinelese/wivre/blob/main/docs/zh/development/plugins.md)

以一个供应商预设为例。用户选择它后，新增渠道的表单会自动填好服务地址、协议和模型。预设只需要清单，无需 JavaScript、网络权限或密钥。

## 1. 创建项目

从 [Wivre 发布页](https://github.com/tinelese/wivre/releases)下载与测试网关匹配的 CLI 包并校验 SHA-256。把 `wivre-plugin` 加入 PATH。在空目录执行以下命令。

```sh
wivre-plugin init ./sample example.provider
```

把 `sample/manifest.json` 改成下面的内容。使用自己控制的命名空间，发布后保持 ID 稳定。这里保留了无效域名，方便在没有真实账号的情况下检查表单。

```json
{
  "schemaVersion": 1,
  "id": "example.provider",
  "name": "Example",
  "version": "1.0.0",
  "axonhubVersion": "^1.0.0",
  "pluginApiVersion": 1,
  "providers": [{
    "id": "chat",
    "name": "Example Chat",
    "protocol": "openai",
    "baseURL": "https://example.invalid/v1",
    "models": ["example-chat"]
  }]
}
```

`axonhubVersion` 是兼容范围字段名，`pluginApiVersion` 标识插件接口版本。沿用原字段名。服务地址和模型 ID 应与供应商文档逐字一致。真实凭据只在创建渠道时填写。

## 2. 检查、打包和试装

```sh
wivre-plugin validate ./sample
wivre-plugin test ./sample
wivre-plugin pack ./sample ./example.provider-1.0.0.axplugin
```

在可信源码上运行检查，工具会加载脚本。开发时可在另一终端运行 `wivre-plugin dev ./sample` 观察文件变化。打包后记录输出摘要，交付时用 `wivre-plugin verify ./example.provider-1.0.0.axplugin SHA256` 核对，将最后一个参数换成独立获取的摘要。

在一次性网关用所有者账号打开插件页，上传包，核对权限后启用。新增渠道，在左上角搜索 **Example Chat**，确认地址和模型与清单一致，然后取消。停用插件后重新打开新增渠道，预设应消失。要演练市场升级，请另用一个未手动安装此 ID 的工作区。

## 3. 添加行为

| 需求 | 参考实现 | 审查重点 |
| --- | --- | --- |
| 获取额度 | [供应商额度映射](https://github.com/tinelese/wivre/blob/main/docs/zh/quota.md) | 账户匹配、计量单位、过期时间 |
| 展示页面 | [额度页](../plugins/wivre.quota/1.0.0/) | 最少读取权限、空数据和加载失败 |
| 订阅事件 | [诊断](../plugins/wivre.diagnostics/1.0.0/) | 限制保留条数，避免写入请求正文和凭据 |
| 发送通知 | [提醒](../plugins/wivre.alerts/1.0.0/) | 明确目标、去重和失败处理 |

主入口使用 `plugin.js`，复用模块放在 `lib/`，页面资源放在 `ui/`。只声明实际需要的权限和网络目标。增加权限时，要在隔离网关演练拒绝授权和重新授权。更多示例见 [SDK](https://github.com/tinelese/wivre/blob/main/docs/zh/sdk.md)。
