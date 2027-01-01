# 参与 Wivre 插件市场

[English](CONTRIBUTING.md) · **简体中文** · [日本語](CONTRIBUTING.ja-JP.md) · [한국어](CONTRIBUTING.ko-KR.md) · [Русский](CONTRIBUTING.ru-RU.md) · [Español](CONTRIBUTING.es-ES.md) · [Français](CONTRIBUTING.fr-FR.md)

[市场目录](README.zh-CN.md) · [开发指南](docs/develop.zh-CN.md) · [发布指南](docs/registry.zh-CN.md) · [提交问题](https://github.com/tinelese/wivre-plugins/issues/new?template=02-zh-CN.yml)

## 选择参与方式

- **反馈问题**时，请注明插件 ID、版本、网关版本、安装来源、最小复现步骤和预期结果。使用模拟数据，截图和日志中移除密钥及私密请求。安全问题请走 [Wivre 私密报告流程](https://github.com/tinelese/wivre/blob/main/SECURITY.md)。
- **改进指南或翻译**时，编辑对应的语言文件。命令、JSON 字段名和插件 ID 在各语言中保持一致。技术步骤有变动时，请同步其他版本，或在合并请求中标明尚未同步的内容。
- **建议新插件**时，说明实际场景、最少需要的权限，以及哪些数据会离开网关。如已有相关问题，请附上链接。

## 提交源码

1. 新建 `plugins/<id>/<version>/` 目录，采用固定的小写点分 ID 和新的语义化版本号。保留已发布版本原样。目录包含 `manifest.json`、可选的 `plugin.js`、它导入的模块及 `ui/` 资源。作者说明可放在版本目录根部的 `README.md`。
2. 注明作者、上游来源、修订、许可及修改内容。说明兼容范围、权限、联网目标、数据保留方式和停用方法，保留必要的署名。参见 [LICENSE](LICENSE) 和 [NOTICE](NOTICE)。
3. 说明如何在隔离网关安装、验证成功路径、拒绝授权、检查异常处理并回退。升级演练使用从相同来源安装的工作区。标明不可逆的数据迁移或外部影响。必要时附脱敏记录。
4. 提交只包含源码和文档的合并请求，保留 `packages/` 与 `legacy/` 原样。请勿提交密钥、私有配置、依赖缓存、备份或临时归档。

## 发布流程

[目录 CI](.github/workflows/catalog.yml) 检查候选版本元数据，按文件比对已签名版本包和源码，全程不执行插件。运行行为还要单独验证。评审者检查代码、权限和升级记录。维护者对通过评审的版本打包，在评审任务之外[签发完整目录](docs/registry.zh-CN.md)，将原始输出发布到 `packages/`。[Wivre 主仓库](https://github.com/tinelese/wivre)的离线副本会另行更新，并记录对应修订和摘要。
