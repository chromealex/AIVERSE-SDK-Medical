<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/on-dark.svg">
  <img src="docs/brand/on-light.svg" width="540" alt="Medical SDK for AIVERSE ENGINE">
</picture>

[English](README.md) · [Русский](README.ru.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Français](README.fr.md) · **Português** · [日本語](README.ja.md) · [한국어](README.ko.md) · [简体中文](README.zh-CN.md)

Explore órgãos em 3D, segmente volumes sintéticos, compare movimentos e pratique entrevistas com pacientes no AIVERSE Studio. Apenas para ensino e simulação. Não use para decisões clínicas.

**[↓ Baixar · v1.5.2 · macOS arm64](https://github.com/chromealex/AIVERSE-SDK-Medical/releases/download/v1.5.2/MedicalSDK-macOS-arm64.zip)** · [GitHub Releases](https://github.com/chromealex/AIVERSE-SDK-Medical/releases/tag/v1.5.2) · [Catálogo](https://github.com/chromealex/AIVERSE-PACKAGES/tree/main/plugins)

## Instalação

Em uma versão compatível do Studio, abra **Window → Plugin Manager**, escolha **Medical SDK** e clique em **Download and install**. Reinicie o Studio e o MCP. Para instalar manualmente, feche ambos, extraia o ZIP e execute `python3 package.py install`.

Somente Mac com Apple Silicon. Assinatura ad hoc, sem notarização da Apple. Requer Python 3.9 ou mais recente.

## Capturas de tela

| Anatomy Atlas | Medical Viewer |
| --- | --- |
| [![Órgãos internos](docs/screenshots/anatomy-atlas.png)](docs/screenshots/anatomy-atlas.png) | [![Segmentação de volumes](docs/screenshots/medical-viewer.png)](docs/screenshots/medical-viewer.png) |
| Órgãos internos | Segmentação de volumes |

| Rehab Lab | Soft Body Lab |
| --- | --- |
| [![Comparação de movimentos](docs/screenshots/rehab-lab.png)](docs/screenshots/rehab-lab.png) | [![Deformação de tecidos](docs/screenshots/soft-body-lab.png)](docs/screenshots/soft-body-lab.png) |
| Comparação de movimentos | Deformação de tecidos |

| Virtual Patient | Hospital Lab |
| --- | --- |
| [![Ramificações da entrevista](docs/screenshots/virtual-patient.png)](docs/screenshots/virtual-patient.png) | [![Fluxo de pacientes](docs/screenshots/hospital-lab.png)](docs/screenshots/hospital-lab.png) |
| Ramificações da entrevista | Fluxo de pacientes |

[BodyParts3D © The Database Center for Life Science · CC BY 4.0](tools/modeling/assets/NOTICE.md)

## Documentação

[Compilação do código-fonte · EN](BUILD.md) · [Medical SDK · RU](docs/medical-sdk-plugin.md) · [Hospital SDK](https://github.com/chromealex/AIVERSE-SDK-Hospital) · [AIVERSE](https://github.com/chromealex/AIVERSE) · [MIT](LICENSE)
