<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/on-dark.svg">
  <img src="docs/brand/on-light.svg" width="540" alt="Medical SDK for AIVERSE ENGINE">
</picture>

[English](README.md) · [Русский](README.ru.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Français](README.fr.md) · [Português](README.pt-BR.md) · [日本語](README.ja.md) · **한국어** · [简体中文](README.zh-CN.md)

AIVERSE Studio에서 장기를 3D로 살펴보고 합성 볼륨 데이터를 분할하며 동작을 비교하고 환자 면담을 연습할 수 있습니다. 교육 및 시뮬레이션 전용입니다. 임상 결정에 사용하지 마세요.

**[↓ 다운로드 · v1.5.3 · macOS arm64](https://github.com/chromealex/AIVERSE-SDK-Medical/releases/download/v1.5.3/MedicalSDK-macOS-arm64.zip)** · [GitHub Releases](https://github.com/chromealex/AIVERSE-SDK-Medical/releases/tag/v1.5.3) · [카탈로그](https://github.com/chromealex/AIVERSE-PACKAGES/tree/main/plugins)

## 설치

호환되는 Studio에서 **Window → Plugin Manager**를 열고 **Medical SDK**를 선택한 후 **Download and install**을 클릭합니다. Studio와 MCP를 다시 시작합니다. 수동 설치 시 두 프로그램을 닫고 ZIP을 압축 해제한 뒤 `python3 package.py install`을 실행합니다.

Apple Silicon Mac 전용입니다. 임시 서명이 적용되었으며 Apple 공증을 받지 않았습니다. Python 3.9 이상이 필요합니다.

## 스크린샷

| Anatomy Atlas | Medical Viewer |
| --- | --- |
| [![내부 장기](docs/screenshots/anatomy-atlas.png)](docs/screenshots/anatomy-atlas.png) | [![볼륨 분할](docs/screenshots/medical-viewer.png)](docs/screenshots/medical-viewer.png) |
| 내부 장기 | 볼륨 분할 |

| Rehab Lab | Soft Body Lab |
| --- | --- |
| [![동작 비교](docs/screenshots/rehab-lab.png)](docs/screenshots/rehab-lab.png) | [![조직 변형](docs/screenshots/soft-body-lab.png)](docs/screenshots/soft-body-lab.png) |
| 동작 비교 | 조직 변형 |

| Virtual Patient | Hospital Lab |
| --- | --- |
| [![면담 분기](docs/screenshots/virtual-patient.png)](docs/screenshots/virtual-patient.png) | [![환자 흐름](docs/screenshots/hospital-lab.png)](docs/screenshots/hospital-lab.png) |
| 면담 분기 | 환자 흐름 |

[BodyParts3D © The Database Center for Life Science · CC BY 4.0](tools/modeling/assets/NOTICE.md)

## 문서

[소스에서 빌드 · EN](BUILD.md) · [Medical SDK · RU](docs/medical-sdk-plugin.md) · [Hospital SDK](https://github.com/chromealex/AIVERSE-SDK-Hospital) · [AIVERSE](https://github.com/chromealex/AIVERSE) · [MIT](LICENSE)
