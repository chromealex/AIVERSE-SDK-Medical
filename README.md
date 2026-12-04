# AIVERSE Medical SDK

Optional Studio plugin for synthetic training, anatomy, volumetric data, motion, rehabilitation, virtual patients and Hospital Lab. For simulation and education only. No clinical use.

[Medical SDK 1.5.2](https://github.com/chromealex/AIVERSE-SDK-Medical/releases/tag/v1.5.2) · [Installation](docs/medical-sdk-plugin.md) · [Catalog](https://github.com/chromealex/AIVERSE-PACKAGES) · [Hospital SDK](https://github.com/chromealex/AIVERSE-SDK-Hospital)

The binary targets macOS on Apple Silicon. It is ad hoc signed and not notarized. Use a compatible Studio build. Older managers use the original AIVERSE release. The separate character libraries are optional.

## Build with AIVERSE

This repository owns the module, Studio panel, packaging, anatomical assets and SDK tests. The engine owns Studio, the loader, plugin manager, ECS, rendering and shared APIs. [Ownership rules](AGENTS.md). The initial split uses the host revision in [engine.lock.json](engine.lock.json) because the public main branch at extraction lacks the plugin host. The preparation step exports that exact revision to a new folder, replaces SDK sources and injects the SDK CMake targets. It leaves both checkouts unchanged.

Run from the repository root with Python 3.12, CMake, Xcode command line tools, Node 22 and Homebrew LZ4. Set ENGINE to an AIVERSE clone containing the locked commit. On the development Mac use a fresh directory on KINGSTON.

```sh
export ENGINE=/Volumes/KINGSTON/aiverse-worktrees/feature/medical_sdk
export OUT=/Volumes/KINGSTON/AIVERSE-builds/medical-standalone
mkdir -p "$OUT/tmp"
export TMPDIR="$OUT/tmp/" npm_config_cache="$OUT/npm" CLANG_MODULE_CACHE_PATH="$OUT/modules"
python3 prepare.py "$ENGINE" "$OUT/src"
(cd "$OUT/src/apps/studio-web" && npm install && npm run build:medical && npm run test:human)
cmake -S "$OUT/src" -B "$OUT/build" -DCMAKE_OSX_ARCHITECTURES=arm64 -DCMAKE_BUILD_TYPE=Debug -DAIVERSE_BUILD_MEDICAL_SDK=ON -DAIVERSE_BUILD_TESTS=ON
cmake --build "$OUT/build" --target medical_sdk_package aiverse_hospital_test --parallel 6
ctest --test-dir "$OUT/build" -R '^medical_hospital$' --output-on-failure
```

The build produces MedicalSDK.zip. The published 1.5.2 archive preserves the original signed module. A fresh build can differ. Keep [BodyParts3D attribution](tools/modeling/assets/NOTICE.md), [LZ4 terms](tools/medical-sdk/LZ4-LICENSE) and bundled third-party notices with redistributions. Source code is MIT licensed.
