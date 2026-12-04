<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/on-dark.svg">
  <img src="docs/brand/on-light.svg" width="540" alt="Medical SDK for AIVERSE ENGINE">
</picture>

[English](README.md) · [Русский](README.ru.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Français](README.fr.md) · [Português](README.pt-BR.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · **简体中文**

在 AIVERSE Studio 中查看三维器官、分割合成体数据、比较动作并练习患者访谈。仅供教学与模拟使用，请勿用于临床决策。

**[↓ 下载 · v1.5.3 · macOS arm64](https://github.com/chromealex/AIVERSE-SDK-Medical/releases/download/v1.5.3/MedicalSDK-macOS-arm64.zip)** · [GitHub Releases](https://github.com/chromealex/AIVERSE-SDK-Medical/releases/tag/v1.5.3) · [目录](https://github.com/chromealex/AIVERSE-PACKAGES/tree/main/plugins)

## 安装

在兼容的 Studio 中打开 **Window → Plugin Manager**，选择 **Medical SDK** 并点击 **Download and install**。重启 Studio 和 MCP。手动安装时请关闭两者，解压 ZIP 后运行 `python3 package.py install`。

仅支持搭载 Apple Silicon 的 Mac。使用临时签名，未经 Apple 公证。需要 Python 3.9 或更高版本。

## 截图

| Anatomy Atlas | Medical Viewer |
| --- | --- |
| [![内部器官](docs/screenshots/anatomy-atlas.png)](docs/screenshots/anatomy-atlas.png) | [![体数据分割](docs/screenshots/medical-viewer.png)](docs/screenshots/medical-viewer.png) |
| 内部器官 | 体数据分割 |

| Rehab Lab | Soft Body Lab |
| --- | --- |
| [![动作对比](docs/screenshots/rehab-lab.png)](docs/screenshots/rehab-lab.png) | [![组织形变](docs/screenshots/soft-body-lab.png)](docs/screenshots/soft-body-lab.png) |
| 动作对比 | 组织形变 |

| Virtual Patient | Hospital Lab |
| --- | --- |
| [![访谈分支](docs/screenshots/virtual-patient.png)](docs/screenshots/virtual-patient.png) | [![患者流量](docs/screenshots/hospital-lab.png)](docs/screenshots/hospital-lab.png) |
| 访谈分支 | 患者流量 |

[BodyParts3D © The Database Center for Life Science · CC BY 4.0](tools/modeling/assets/NOTICE.md)

## 文档

[从源码构建 · EN](BUILD.md) · [Medical SDK · RU](docs/medical-sdk-plugin.md) · [Hospital SDK](https://github.com/chromealex/AIVERSE-SDK-Hospital) · [AIVERSE](https://github.com/chromealex/AIVERSE) · [MIT](LICENSE)
