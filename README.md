<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/on-dark.svg">
  <img src="docs/brand/on-light.svg" width="540" alt="Medical SDK for AIVERSE ENGINE">
</picture>

**English** · [Русский](README.ru.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Français](README.fr.md) · [Português](README.pt-BR.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [简体中文](README.zh-CN.md)

Explore organs in 3D, segment synthetic volumes, compare movements and rehearse a patient interview in AIVERSE Studio. For education and simulation only. Do not use for clinical decisions.

**[↓ Download · v1.5.3 · macOS arm64](https://github.com/chromealex/AIVERSE-SDK-Medical/releases/download/v1.5.3/MedicalSDK-macOS-arm64.zip)** · [GitHub Releases](https://github.com/chromealex/AIVERSE-SDK-Medical/releases/tag/v1.5.3) · [Catalog](https://github.com/chromealex/AIVERSE-PACKAGES/tree/main/plugins)

## Install

In a compatible build of Studio, open **Window → Plugin Manager**, select **Medical SDK** and click **Download and install**. Restart Studio and MCP. For a manual installation, unpack the ZIP and run `python3 package.py install` with Studio and MCP closed.

Apple Silicon only. Ad hoc signed, not notarized. Python 3.9 or later.

## Screenshots

| Anatomy Atlas | Medical Viewer |
| --- | --- |
| [![Internal organs](docs/screenshots/anatomy-atlas.png)](docs/screenshots/anatomy-atlas.png) | [![Volume segmentation](docs/screenshots/medical-viewer.png)](docs/screenshots/medical-viewer.png) |
| Internal organs | Volume segmentation |

| Rehab Lab | Soft Body Lab |
| --- | --- |
| [![Movement comparison](docs/screenshots/rehab-lab.png)](docs/screenshots/rehab-lab.png) | [![Tissue deformation](docs/screenshots/soft-body-lab.png)](docs/screenshots/soft-body-lab.png) |
| Movement comparison | Tissue deformation |

| Virtual Patient | Hospital Lab |
| --- | --- |
| [![Interview branches](docs/screenshots/virtual-patient.png)](docs/screenshots/virtual-patient.png) | [![Patient flow](docs/screenshots/hospital-lab.png)](docs/screenshots/hospital-lab.png) |
| Interview branches | Patient flow |

[BodyParts3D © The Database Center for Life Science · CC BY 4.0](tools/modeling/assets/NOTICE.md)

## Documentation

[Build from source · EN](BUILD.md) · [Medical SDK · RU](docs/medical-sdk-plugin.md) · [Hospital SDK](https://github.com/chromealex/AIVERSE-SDK-Hospital) · [AIVERSE](https://github.com/chromealex/AIVERSE) · [MIT](LICENSE)
