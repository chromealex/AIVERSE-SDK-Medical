<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/on-dark.svg">
  <img src="docs/brand/on-light.svg" width="540" alt="Medical SDK for AIVERSE ENGINE">
</picture>

[English](README.md) · [Русский](README.ru.md) · [Deutsch](README.de.md) · [Español](README.es.md) · **Français** · [Português](README.pt-BR.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [简体中文](README.zh-CN.md)

Explorez les organes en 3D, segmentez des volumes synthétiques, comparez des mouvements et simulez des entretiens avec un patient dans AIVERSE Studio. Réservé à la formation et à la simulation. Ne pas utiliser pour des décisions cliniques.

**[↓ Télécharger · v1.5.2 · macOS arm64](https://github.com/chromealex/AIVERSE-SDK-Medical/releases/download/v1.5.2/MedicalSDK-macOS-arm64.zip)** · [GitHub Releases](https://github.com/chromealex/AIVERSE-SDK-Medical/releases/tag/v1.5.2) · [Catalogue](https://github.com/chromealex/AIVERSE-PACKAGES/tree/main/plugins)

## Installation

Dans une version compatible de Studio, ouvrez **Window → Plugin Manager**, choisissez **Medical SDK** et cliquez sur **Download and install**. Redémarrez Studio et MCP. Pour une installation manuelle, fermez les deux, décompressez le ZIP et lancez `python3 package.py install`.

Mac avec Apple Silicon uniquement. Signature ad hoc, sans notarisation Apple. Python 3.9 ou version ultérieure requis.

## Captures d’écran

| Anatomy Atlas | Medical Viewer |
| --- | --- |
| [![Organes internes](docs/screenshots/anatomy-atlas.png)](docs/screenshots/anatomy-atlas.png) | [![Segmentation de volumes](docs/screenshots/medical-viewer.png)](docs/screenshots/medical-viewer.png) |
| Organes internes | Segmentation de volumes |

| Rehab Lab | Soft Body Lab |
| --- | --- |
| [![Comparaison de mouvements](docs/screenshots/rehab-lab.png)](docs/screenshots/rehab-lab.png) | [![Déformation des tissus](docs/screenshots/soft-body-lab.png)](docs/screenshots/soft-body-lab.png) |
| Comparaison de mouvements | Déformation des tissus |

| Virtual Patient | Hospital Lab |
| --- | --- |
| [![Branches de l’entretien](docs/screenshots/virtual-patient.png)](docs/screenshots/virtual-patient.png) | [![Flux de patients](docs/screenshots/hospital-lab.png)](docs/screenshots/hospital-lab.png) |
| Branches de l’entretien | Flux de patients |

[BodyParts3D © The Database Center for Life Science · CC BY 4.0](tools/modeling/assets/NOTICE.md)

## Documentation

[Compilation des sources · EN](BUILD.md) · [Medical SDK · RU](docs/medical-sdk-plugin.md) · [Hospital SDK](https://github.com/chromealex/AIVERSE-SDK-Hospital) · [AIVERSE](https://github.com/chromealex/AIVERSE) · [MIT](LICENSE)
