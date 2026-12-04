<picture>
  <source media="(prefers-color-scheme: dark)" srcset="docs/brand/on-dark.svg">
  <img src="docs/brand/on-light.svg" width="540" alt="Medical SDK for AIVERSE ENGINE">
</picture>

[English](README.md) · [Русский](README.ru.md) · [Deutsch](README.de.md) · [Español](README.es.md) · [Français](README.fr.md) · [Português](README.pt-BR.md) · **日本語** · [한국어](README.ko.md) · [简体中文](README.zh-CN.md)

AIVERSE Studio で臓器を 3D 表示し、合成ボリュームデータの領域分割、動作の比較、患者との対話練習ができます。教育とシミュレーション専用です。臨床判断には使用しないでください。

**[↓ ダウンロード · v1.5.3 · macOS arm64](https://github.com/chromealex/AIVERSE-SDK-Medical/releases/download/v1.5.3/MedicalSDK-macOS-arm64.zip)** · [GitHub Releases](https://github.com/chromealex/AIVERSE-SDK-Medical/releases/tag/v1.5.3) · [カタログ](https://github.com/chromealex/AIVERSE-PACKAGES/tree/main/plugins)

## インストール

対応する Studio で **Window → Plugin Manager** を開き、**Medical SDK** を選んで **Download and install** をクリックします。Studio と MCP を再起動します。手動で導入する場合は両方を終了し、ZIP を展開して `python3 package.py install` を実行します。

Apple Silicon 搭載 Mac 専用。アドホック署名済み、Apple の公証なし。Python 3.9 以上が必要です。

## スクリーンショット

| Anatomy Atlas | Medical Viewer |
| --- | --- |
| [![内臓](docs/screenshots/anatomy-atlas.png)](docs/screenshots/anatomy-atlas.png) | [![ボリュームの領域分割](docs/screenshots/medical-viewer.png)](docs/screenshots/medical-viewer.png) |
| 内臓 | ボリュームの領域分割 |

| Rehab Lab | Soft Body Lab |
| --- | --- |
| [![動作の比較](docs/screenshots/rehab-lab.png)](docs/screenshots/rehab-lab.png) | [![組織の変形](docs/screenshots/soft-body-lab.png)](docs/screenshots/soft-body-lab.png) |
| 動作の比較 | 組織の変形 |

| Virtual Patient | Hospital Lab |
| --- | --- |
| [![対話の分岐](docs/screenshots/virtual-patient.png)](docs/screenshots/virtual-patient.png) | [![患者の流れ](docs/screenshots/hospital-lab.png)](docs/screenshots/hospital-lab.png) |
| 対話の分岐 | 患者の流れ |

[BodyParts3D © The Database Center for Life Science · CC BY 4.0](tools/modeling/assets/NOTICE.md)

## ドキュメント

[ソースからビルド · EN](BUILD.md) · [Medical SDK · RU](docs/medical-sdk-plugin.md) · [Hospital SDK](https://github.com/chromealex/AIVERSE-SDK-Hospital) · [AIVERSE](https://github.com/chromealex/AIVERSE) · [MIT](LICENSE)
