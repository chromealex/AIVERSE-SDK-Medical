<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/on-dark.svg">
  <img src="docs/brand/on-light.svg" width="540" alt="Medical SDK for AIVERSE ENGINE">
</picture>

[English](README.md) · [Русский](README.ru.md) · **Deutsch** · [Español](README.es.md) · [Français](README.fr.md) · [Português](README.pt-BR.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [简体中文](README.zh-CN.md)

Erkunden Sie Organe in 3D, segmentieren Sie synthetische Volumendaten, vergleichen Sie Bewegungen und üben Sie Patientengespräche in AIVERSE Studio. Nur für Schulung und Simulation. Nicht für klinische Entscheidungen verwenden.

**[↓ Herunterladen · v1.5.2 · macOS arm64](https://github.com/chromealex/AIVERSE-SDK-Medical/releases/download/v1.5.2/MedicalSDK-macOS-arm64.zip)** · [GitHub Releases](https://github.com/chromealex/AIVERSE-SDK-Medical/releases/tag/v1.5.2) · [Katalog](https://github.com/chromealex/AIVERSE-PACKAGES/tree/main/plugins)

## Installation

Öffnen Sie in einer kompatiblen Studio-Version **Window → Plugin Manager**, wählen Sie **Medical SDK** und klicken Sie auf **Download and install**. Starten Sie Studio und MCP neu. Für die manuelle Installation schließen Sie beide, entpacken Sie die ZIP-Datei und führen Sie `python3 package.py install` aus.

Nur für Macs mit Apple Silicon. Ad-hoc-signiert, ohne Apple-Notarisierung. Python ab 3.9.

## Bildschirmfotos

| Anatomy Atlas | Medical Viewer |
| --- | --- |
| [![Innere Organe](docs/screenshots/anatomy-atlas.png)](docs/screenshots/anatomy-atlas.png) | [![Volumensegmentierung](docs/screenshots/medical-viewer.png)](docs/screenshots/medical-viewer.png) |
| Innere Organe | Volumensegmentierung |

| Rehab Lab | Soft Body Lab |
| --- | --- |
| [![Bewegungsvergleich](docs/screenshots/rehab-lab.png)](docs/screenshots/rehab-lab.png) | [![Gewebeverformung](docs/screenshots/soft-body-lab.png)](docs/screenshots/soft-body-lab.png) |
| Bewegungsvergleich | Gewebeverformung |

| Virtual Patient | Hospital Lab |
| --- | --- |
| [![Gesprächsverläufe](docs/screenshots/virtual-patient.png)](docs/screenshots/virtual-patient.png) | [![Patientenströme](docs/screenshots/hospital-lab.png)](docs/screenshots/hospital-lab.png) |
| Gesprächsverläufe | Patientenströme |

[BodyParts3D © The Database Center for Life Science · CC BY 4.0](tools/modeling/assets/NOTICE.md)

## Dokumentation

[Aus Quellcode bauen · EN](BUILD.md) · [Medical SDK · RU](docs/medical-sdk-plugin.md) · [Hospital SDK](https://github.com/chromealex/AIVERSE-SDK-Hospital) · [AIVERSE](https://github.com/chromealex/AIVERSE) · [MIT](LICENSE)
