<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/on-dark.svg">
  <img src="docs/brand/on-light.svg" width="540" alt="Medical SDK for AIVERSE ENGINE">
</picture>

[English](README.md) · **Русский** · [Deutsch](README.de.md) · [Español](README.es.md) · [Français](README.fr.md) · [Português](README.pt-BR.md) · [日本語](README.ja.md) · [한국어](README.ko.md) · [简体中文](README.zh-CN.md)

В AIVERSE Studio можно изучать органы в 3D, выделять области в синтетических объёмных данных, сравнивать движения и тренироваться вести беседу с пациентом. Плагин предназначен для обучения и симуляции. Не используйте его для клинических решений.

**[↓ Скачать · v1.5.3 · macOS arm64](https://github.com/chromealex/AIVERSE-SDK-Medical/releases/download/v1.5.3/MedicalSDK-macOS-arm64.zip)** · [GitHub Releases](https://github.com/chromealex/AIVERSE-SDK-Medical/releases/tag/v1.5.3) · [Каталог](https://github.com/chromealex/AIVERSE-PACKAGES/tree/main/plugins)

## Установка

В совместимой версии Studio откройте **Window → Plugin Manager**, выберите **Medical SDK** и нажмите **Download and install**. Перезапустите Studio и MCP. Для ручной установки закройте Studio и MCP, распакуйте ZIP и выполните `python3 package.py install`.

Только Mac с Apple Silicon. Локальная подпись ad hoc без нотариализации. Требуется Python 3.9 или новее.

## Скриншоты

| Anatomy Atlas | Medical Viewer |
| --- | --- |
| [![Внутренние органы](docs/screenshots/anatomy-atlas.png)](docs/screenshots/anatomy-atlas.png) | [![Сегментация объёмных данных](docs/screenshots/medical-viewer.png)](docs/screenshots/medical-viewer.png) |
| Внутренние органы | Сегментация объёмных данных |

| Rehab Lab | Soft Body Lab |
| --- | --- |
| [![Сравнение движений](docs/screenshots/rehab-lab.png)](docs/screenshots/rehab-lab.png) | [![Деформация тканей](docs/screenshots/soft-body-lab.png)](docs/screenshots/soft-body-lab.png) |
| Сравнение движений | Деформация тканей |

| Virtual Patient | Hospital Lab |
| --- | --- |
| [![Сценарии беседы](docs/screenshots/virtual-patient.png)](docs/screenshots/virtual-patient.png) | [![Потоки пациентов](docs/screenshots/hospital-lab.png)](docs/screenshots/hospital-lab.png) |
| Сценарии беседы | Потоки пациентов |

[BodyParts3D © The Database Center for Life Science · CC BY 4.0](tools/modeling/assets/NOTICE.md)

## Документация

[Сборка из исходников · EN](BUILD.md) · [Medical SDK · RU](docs/medical-sdk-plugin.md) · [Hospital SDK](https://github.com/chromealex/AIVERSE-SDK-Hospital) · [AIVERSE](https://github.com/chromealex/AIVERSE) · [MIT](LICENSE)
