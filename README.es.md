<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/on-dark.svg">
  <img src="docs/brand/on-light.svg" width="540" alt="Medical SDK for AIVERSE ENGINE">
</picture>

[English](README.md) · [Русский](README.ru.md) · [Deutsch](README.de.md) · **Español** · [Français](README.fr.md) · [Português](README.pt-BR.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [简体中文](README.zh-CN.md)

Explora órganos en 3D, segmenta volúmenes sintéticos, compara movimientos y practica entrevistas con pacientes en AIVERSE Studio. Solo para formación y simulación. No debe usarse para tomar decisiones clínicas.

**[↓ Descargar · v1.5.3 · macOS arm64](https://github.com/chromealex/AIVERSE-SDK-Medical/releases/download/v1.5.3/MedicalSDK-macOS-arm64.zip)** · [GitHub Releases](https://github.com/chromealex/AIVERSE-SDK-Medical/releases/tag/v1.5.3) · [Catálogo](https://github.com/chromealex/AIVERSE-PACKAGES/tree/main/plugins)

## Instalación

En una versión compatible de Studio abre **Window → Plugin Manager**, elige **Medical SDK** y pulsa **Download and install**. Reinicia Studio y MCP. Para instalarlo manualmente, cierra ambos, descomprime el ZIP y ejecuta `python3 package.py install`.

Solo para Mac con Apple Silicon. Firma ad hoc, sin notarización de Apple. Requiere Python 3.9 o posterior.

## Capturas de pantalla

| Anatomy Atlas | Medical Viewer |
| --- | --- |
| [![Órganos internos](docs/screenshots/anatomy-atlas.png)](docs/screenshots/anatomy-atlas.png) | [![Segmentación de volúmenes](docs/screenshots/medical-viewer.png)](docs/screenshots/medical-viewer.png) |
| Órganos internos | Segmentación de volúmenes |

| Rehab Lab | Soft Body Lab |
| --- | --- |
| [![Comparación de movimientos](docs/screenshots/rehab-lab.png)](docs/screenshots/rehab-lab.png) | [![Deformación de tejidos](docs/screenshots/soft-body-lab.png)](docs/screenshots/soft-body-lab.png) |
| Comparación de movimientos | Deformación de tejidos |

| Virtual Patient | Hospital Lab |
| --- | --- |
| [![Ramas de la entrevista](docs/screenshots/virtual-patient.png)](docs/screenshots/virtual-patient.png) | [![Flujo de pacientes](docs/screenshots/hospital-lab.png)](docs/screenshots/hospital-lab.png) |
| Ramas de la entrevista | Flujo de pacientes |

[BodyParts3D © The Database Center for Life Science · CC BY 4.0](tools/modeling/assets/NOTICE.md)

## Documentación

[Compilación desde el código fuente · EN](BUILD.md) · [Medical SDK · RU](docs/medical-sdk-plugin.md) · [Hospital SDK](https://github.com/chromealex/AIVERSE-SDK-Hospital) · [AIVERSE](https://github.com/chromealex/AIVERSE) · [MIT](LICENSE)
